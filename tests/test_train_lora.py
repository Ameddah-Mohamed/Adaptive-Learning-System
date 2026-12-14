import json
import os
import re
from collections import Counter
from copy import deepcopy
from types import SimpleNamespace

import pytest

from src.models.train_lora import EOS, ROOT, TARGETS, check_trainable_parameters, prepare_dataset


def read_subset(name):
    path = ROOT / "data/sft" / f"pilot_{name}.jsonl"
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def test_pilot_split_integrity():
    train, val = read_subset("train"), read_subset("val")
    assert (len(train), len(val)) == (32, 8)
    rows = train + val
    assert len({x["id"] for x in rows}) == 40
    assert len({x["messages"][1]["content"] for x in rows}) == 40
    assert len({json.dumps(x["messages"], sort_keys=True) for x in rows}) == 40
    for split in (train, val):
        answers = Counter()
        for row in split:
            assert [m["role"] for m in row["messages"]] == ["system", "user", "assistant"]
            question, answer = (m["content"] for m in row["messages"][1:])
            correct = re.match(r"\*\*Correct Answer:\*\* ([A-D])", answer)
            if correct:
                options = dict(re.findall(r"^([A-D])\. (.+)$", question, re.MULTILINE))
                assert len(set(options.values())) == 4
                assert correct[1] in options
                answers[correct[1]] += 1
        assert len(answers) == 4 and max(answers.values()) - min(answers.values()) <= 1


def test_trainable_guard_rejects_base_weights():
    parameter = SimpleNamespace(requires_grad=True, numel=lambda: 2)
    names = [f"layers.0.{target}.lora_{factor}.default.weight"
             for target in TARGETS for factor in ("A", "B")]
    model = SimpleNamespace(named_parameters=lambda: [(name, parameter) for name in names])
    assert check_trainable_parameters(model) == 16
    names.append("layers.0.q_proj.base_layer.weight")
    with pytest.raises(RuntimeError, match="Unexpected trainable"):
        check_trainable_parameters(model)


@pytest.fixture(scope="module")
def qwen_tokenizer():
    location = os.environ.get("QWEN_TEST_TOKENIZER")
    if not location:
        pytest.skip("Set QWEN_TEST_TOKENIZER to a local Qwen2.5-3B-Instruct tokenizer snapshot")
    return pytest.importorskip("transformers").AutoTokenizer.from_pretrained(location, use_fast=True)


def test_real_qwen_mask_boundaries_and_length_guard(qwen_tokenizer):
    rows = read_subset("train") + read_subset("val")
    encoded, stats = prepare_dataset(rows, qwen_tokenizer, 1024, "test")
    for row, tokens in zip(rows, encoded, strict=True):
        labels = tokens["labels"]
        offset = next(i for i, label in enumerate(labels) if label != -100)
        assert qwen_tokenizer.decode(tokens["input_ids"][:offset]).endswith("<|im_start|>assistant\n")
        assert qwen_tokenizer.decode([x for x in labels if x != -100]) == row["messages"][-1]["content"] + EOS
        assert labels[-1] == -100
    with pytest.raises(ValueError, match="no truncation"):
        prepare_dataset(rows, qwen_tokenizer, stats["max_tokens"] - 1, "test")


def test_sft_trainer_preserves_labels_in_cpu_step(qwen_tokenizer, tmp_path):
    torch = pytest.importorskip("torch")
    from datasets import Dataset
    from peft import LoraConfig, PeftModel, get_peft_model
    from transformers import Qwen2Config, Qwen2ForCausalLM
    from trl import SFTConfig, SFTTrainer

    rows = read_subset("train")[:2]
    encoded, _ = prepare_dataset(rows, qwen_tokenizer, 1024, "test")
    dataset = Dataset.from_list(encoded)
    model = Qwen2ForCausalLM(Qwen2Config(
        vocab_size=len(qwen_tokenizer), hidden_size=8, intermediate_size=16,
        num_hidden_layers=1, num_attention_heads=2, num_key_value_heads=1,
    ))
    base = deepcopy(model)
    model = get_peft_model(model, LoraConfig(task_type="CAUSAL_LM", target_modules=list(TARGETS), r=2))
    assert check_trainable_parameters(model) > 0
    trainer = SFTTrainer(
        model=model, processing_class=qwen_tokenizer, train_dataset=dataset, eval_dataset=dataset,
        args=SFTConfig(output_dir=str(tmp_path), dataset_kwargs={"skip_prepare_dataset": True},
                       use_cpu=True, bf16=False, report_to="none", save_strategy="no",
                       max_steps=1, per_device_train_batch_size=2, completion_only_loss=False),
    )
    batch = trainer.data_collator(encoded)
    for i, sample in enumerate(encoded):
        length = len(sample["labels"])
        assert batch["labels"][i, :length].tolist() == sample["labels"]
        assert (batch["labels"][i, length:] == -100).all()
    result = trainer.train()
    assert result.global_step == 1 and result.training_loss > 0
    assert torch.isfinite(torch.tensor(trainer.evaluate()["eval_loss"]))
    adapter_dir = tmp_path / "adapter"
    trainer.save_model(str(adapter_dir))
    restored = PeftModel.from_pretrained(base, adapter_dir, is_trainable=False)
    assert restored.active_adapter in restored.peft_config
    assert not any(parameter.requires_grad for parameter in restored.parameters())
    trained_adapters = {name: parameter for name, parameter in model.named_parameters()
                        if parameter.requires_grad}
    for name, parameter in restored.named_parameters():
        if name in trained_adapters:
            torch.testing.assert_close(parameter, trained_adapters.pop(name))
    assert not trained_adapters

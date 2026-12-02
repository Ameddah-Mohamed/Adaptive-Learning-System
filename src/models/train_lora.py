"""Train and evaluate the course tutor adapter on one CUDA GPU."""

import argparse
import hashlib
import json
import math
from importlib.metadata import version
from pathlib import Path
from time import perf_counter

MODEL = "Qwen/Qwen2.5-3B-Instruct"
REVISION = "aa8e72537993ba99e69dfaafa59ed015b17504d1"
EOS = "<|im_end|>"
ASSISTANT_HEADER = "<|im_start|>assistant\n"
TARGETS = ("q_proj", "k_proj", "v_proj", "o_proj")
ROOT = Path(__file__).resolve().parents[2]


def encode_example(example, tokenizer):
    """Render once and supervise the assistant content and its end token."""
    messages = example["messages"]
    if [m["role"] for m in messages] != ["system", "user", "assistant"]:
        raise ValueError(f"{example['id']}: expected system, user, assistant")
    for message in messages:
        content = message["content"]
        if not content.strip() or any(t in content for t in ("<|im_start|>", EOS, "<|endoftext|>")):
            raise ValueError(f"{example['id']}: empty content or embedded chat delimiter")

    rendered = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=False)
    expected_target = messages[-1]["content"] + EOS
    expected_suffix = ASSISTANT_HEADER + expected_target + "\n"
    if not rendered.endswith(expected_suffix):
        raise ValueError(f"{example['id']}: unexpected Qwen chat template output")
    end = len(rendered) - 1
    start = end - len(expected_target)
    encoded = tokenizer(rendered, add_special_tokens=False, return_offsets_mapping=True)
    ids = encoded["input_ids"]
    labels = []
    for token, (left, right) in zip(ids, encoded["offset_mapping"], strict=True):
        if left < start < right or left < end < right:
            raise ValueError(f"{example['id']}: token crosses an assistant boundary")
        labels.append(token if start <= left < right <= end else -100)
    supervised = [label for label in labels if label != -100]
    if (
        len(supervised) < 2
        or supervised[-1] != tokenizer.eos_token_id
        or tokenizer.decode(supervised, clean_up_tokenization_spaces=False) != expected_target
    ):
        raise ValueError(f"{example['id']}: assistant labels failed round-trip verification")
    return {"input_ids": ids, "labels": labels}


def prepare_dataset(rows, tokenizer, max_length, split):
    encoded = [encode_example(row, tokenizer) for row in rows]
    if not encoded:
        raise ValueError(f"{split}: empty dataset")
    longest = max(range(len(encoded)), key=lambda i: len(encoded[i]["input_ids"]))
    lengths = [len(row["input_ids"]) for row in encoded]
    stats = {
        "examples": len(rows),
        "min_tokens": min(lengths),
        "max_tokens": lengths[longest],
        "longest_id": rows[longest]["id"],
        "supervised_tokens": sum(label != -100 for row in encoded for label in row["labels"]),
    }
    print(f"{split}: {json.dumps(stats)}", flush=True)
    if lengths[longest] > max_length:
        raise ValueError(f"{split}: increase --max-length to at least {lengths[longest]}; no truncation applied")
    return encoded, stats


def require_single_cuda(torch):
    if torch.cuda.device_count() != 1:
        raise RuntimeError("Expose one CUDA GPU with CUDA_VISIBLE_DEVICES=0 before launching this script.")
    return torch.cuda.get_device_name(0)


def load_base_model(model_id, revision):
    import torch
    from transformers import AutoModelForCausalLM, BitsAndBytesConfig

    require_single_cuda(torch)
    quantization = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.float16,
        bnb_4bit_use_double_quant=True,
    )
    model = AutoModelForCausalLM.from_pretrained(
        model_id, revision=revision, quantization_config=quantization,
        torch_dtype=torch.float16, device_map={"": 0},
    )
    if not model.is_loaded_in_4bit:
        raise RuntimeError("Expected a 4-bit base model")
    return model


def check_trainable_parameters(model):
    trainable = {name: p.numel() for name, p in model.named_parameters() if p.requires_grad}
    expected = {(target, factor) for target in TARGETS for factor in ("lora_A", "lora_B")}
    observed = set()
    for name in trainable:
        parts = name.split(".")
        pair = tuple(parts[-4:-2])
        if pair not in expected or parts[-2:] != ["default", "weight"]:
            raise RuntimeError(f"Unexpected trainable parameter: {name}")
        observed.add(pair)
    if observed != expected:
        raise RuntimeError(f"Missing trainable LoRA parameters: {expected - observed}")
    return sum(trainable.values())


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--train-file", type=Path, default=ROOT / "data/sft/pilot_train.jsonl")
    parser.add_argument("--validation-file", type=Path, default=ROOT / "data/sft/pilot_val.jsonl")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "outputs/qlora_pilot")
    parser.add_argument("--model", default=MODEL, help="Qwen model using the Qwen2.5 chat format")
    parser.add_argument("--revision", help="Hugging Face revision (defaults to the pinned 3B revision)")
    parser.add_argument("--max-length", type=int, default=1024)
    parser.add_argument("--rank", type=int, default=8)
    parser.add_argument("--alpha", type=int, default=16)
    parser.add_argument("--dropout", type=float, default=0.05)
    parser.add_argument("--learning-rate", type=float, default=2e-4)
    parser.add_argument("--batch-size", type=int, default=1)
    parser.add_argument("--gradient-accumulation", type=int, default=4)
    parser.add_argument("--epochs", type=float, default=1)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--check-data-only", action="store_true")
    args = parser.parse_args()
    if args.revision is None and args.model == MODEL:
        args.revision = REVISION
    return args


def main():
    args = arguments()
    from transformers import AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(args.model, revision=args.revision, use_fast=True)
    if tokenizer.eos_token != EOS or not tokenizer.is_fast:
        raise ValueError("Expected a fast Qwen tokenizer with <|im_end|> as its EOS token")
    datasets, data_stats = {}, {}
    for split, path in (("train", args.train_file), ("validation", args.validation_file)):
        raw = path.read_bytes()
        rows = [json.loads(line) for line in raw.splitlines() if line.strip()]
        datasets[split], stats = prepare_dataset(rows, tokenizer, args.max_length, split)
        data_stats[split] = {**stats, "sha256": hashlib.sha256(raw).hexdigest()}
    if args.check_data_only:
        return

    import torch
    from datasets import Dataset
    from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
    from transformers import TrainerCallback, set_seed
    from trl import SFTConfig, SFTTrainer

    gpu = require_single_cuda(torch)
    if args.output_dir.exists() and any(args.output_dir.iterdir()):
        raise ValueError(f"Choose an empty --output-dir: {args.output_dir}")
    set_seed(args.seed)
    torch.cuda.reset_peak_memory_stats(0)
    started = perf_counter()
    model = load_base_model(args.model, args.revision)
    model.config.use_cache = False
    checkpointing = {"use_reentrant": False}
    model = prepare_model_for_kbit_training(model, gradient_checkpointing_kwargs=checkpointing)
    model = get_peft_model(model, LoraConfig(
        task_type="CAUSAL_LM", target_modules=list(TARGETS), bias="none",
        r=args.rank, lora_alpha=args.alpha, lora_dropout=args.dropout,
        revision=args.revision,
    ))
    trainable = check_trainable_parameters(model)
    model.print_trainable_parameters()

    class CountUpdates(TrainerCallback):
        successful = 0

        def on_optimizer_step(self, args, state, control, optimizer=None, **kwargs):
            if not optimizer.step_was_skipped:
                self.successful += 1

    updates = CountUpdates()
    trainer = SFTTrainer(
        model=model, processing_class=tokenizer, callbacks=[updates],
        train_dataset=Dataset.from_list(datasets["train"]),
        eval_dataset=Dataset.from_list(datasets["validation"]),
        args=SFTConfig(
            output_dir=str(args.output_dir), dataset_kwargs={"skip_prepare_dataset": True},
            packing=False, completion_only_loss=False, max_length=args.max_length,
            per_device_train_batch_size=args.batch_size, per_device_eval_batch_size=args.batch_size,
            gradient_accumulation_steps=args.gradient_accumulation, num_train_epochs=args.epochs,
            learning_rate=args.learning_rate, fp16=True, bf16=False, optim="adamw_torch",
            gradient_checkpointing=True, gradient_checkpointing_kwargs=checkpointing,
            eos_token=EOS, seed=args.seed, data_seed=args.seed, logging_steps=1,
            logging_nan_inf_filter=False,
            save_strategy="no", report_to="none", eval_strategy="no",
        ),
    )
    train_started = perf_counter()
    trained = trainer.train()
    torch.cuda.synchronize()
    train_seconds = perf_counter() - train_started
    evaluated = trainer.evaluate()
    torch.cuda.synchronize()
    if not updates.successful or not all(math.isfinite(loss) for loss in
                                         (trained.training_loss, evaluated["eval_loss"])):
        raise RuntimeError("Training did not produce successful optimizer updates and finite losses")
    adapter = args.output_dir / "adapter"
    trainer.save_model(str(adapter))
    tokenizer.save_pretrained(adapter)
    metrics = {
        "model": args.model, "revision": args.revision, "gpu": gpu,
        "config": vars(args), "data": data_stats,
        "versions": {name: version(name) for name in
                     ("torch", "transformers", "trl", "peft", "accelerate", "bitsandbytes", "datasets")},
        "trainable_parameters": trainable,
        "training_loss": trained.training_loss, "validation_loss": evaluated["eval_loss"],
        "optimizer_steps": updates.successful, "attempted_optimizer_steps": trained.global_step,
        "training_seconds": train_seconds, "elapsed_seconds": perf_counter() - started,
        "peak_allocated_mib": torch.cuda.max_memory_allocated(0) / 2**20,
        "peak_reserved_mib": torch.cuda.max_memory_reserved(0) / 2**20,
    }
    result = json.dumps(metrics, indent=2, default=str, allow_nan=False)
    (args.output_dir / "metrics.json").write_text(result + "\n", encoding="utf-8")
    print(result)


if __name__ == "__main__":
    main()

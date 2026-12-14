"""Tests for the MLX bake-off helpers (no MLX needed)."""

import json

import pytest

from src.models import train_mlx as t


@pytest.mark.parametrize("text,letter", [
    ("**Correct Answer:** C (2/3)\n\nExplanation...", "C"),
    ("The correct answer is B because ...", "B"),
    ("Answer: (D)", "D"),
    ("C. 0.25\nBecause the count is ...", "C"),
    ("<think>maybe A</think>**Correct Answer:** B", "B"),
    ("The answer is a probability distribution.", None),
    ("A bigram model conditions on one word.", None),
    ("We compute P = 2/7, which is option-free.", None),
])
def test_predicted_letter(text, letter):
    assert t.predicted_letter(text) == letter


def test_gold_letter_from_builder_format():
    rec = {"messages": [{"role": "system", "content": "s"}, {"role": "user", "content": "u"},
                        {"role": "assistant", "content": "**Correct Answer:** A (0.5)\n\nbecause"}]}
    assert t.gold_letter(rec) == "A"


def test_every_validation_mcq_has_a_gold_letter():
    rows = t.load_jsonl(t.VAL_FILE)
    bank = [r for r in rows if r.get("category") == "exercise_bank"]
    assert bank and all(t.gold_letter(r) for r in bank)


def test_prepare_writes_messages_only(tmp_path):
    src = tmp_path / "in.jsonl"
    msgs = [{"role": "system", "content": "s"}, {"role": "user", "content": "u"},
            {"role": "assistant", "content": "a"}]
    src.write_text(json.dumps({"id": "x", "category": "c", "messages": msgs}) + "\n", encoding="utf-8")
    counts = t.prepare(tmp_path / "d", src, src)
    assert counts == {"train": 1, "valid": 1, "test": 1}
    assert json.loads((tmp_path / "d/train.jsonl").read_text(encoding="utf-8")) == {"messages": msgs}


def test_prepare_rejects_wrong_roles(tmp_path):
    src = tmp_path / "in.jsonl"
    src.write_text(json.dumps({"id": "x", "messages": [{"role": "user", "content": "u"}]}) + "\n", encoding="utf-8")
    with pytest.raises(ValueError):
        t.prepare(tmp_path / "d", src, src)


@pytest.mark.parametrize("key", sorted(t.MODELS))
def test_config_matches_housseme_settings(key):
    cfg = t.lora_config(key, n_train=249)
    assert cfg["iters"] == 249 and cfg["grad_accumulation_steps"] == 4 and cfg["batch_size"] == 1
    assert cfg["lr_schedule"]["arguments"] == [2e-4, 0.0, 63]           # one value per weight update
    assert cfg["lora_parameters"]["rank"] == 8 and cfg["lora_parameters"]["scale"] == 2.0
    assert cfg["lora_parameters"]["dropout"] == 0.05 and cfg["mask_prompt"] and cfg["num_layers"] == -1
    assert cfg["optimizer_config"]["adamw"] == {"weight_decay": 0.0, "bias_correction": True}


def test_reason_first_moves_answer_line_last():
    text = "**Correct Answer:** B (0.25)\n\n**Step-by-Step Explanation:**\nP = 1/4 = 0.25."
    out = t.reason_first(text)
    assert out == "**Step-by-Step Explanation:**\nP = 1/4 = 0.25.\n\n**Correct Answer:** B (0.25)"
    assert t.predicted_letter(out) == "B"
    assert t.reason_first("A free-text answer.") == "A free-text answer."


def test_prepare_reason_first_keeps_every_example(tmp_path):
    counts = t.prepare(tmp_path, layout="reason-first")
    rows = t.load_jsonl(tmp_path / "train.jsonl")
    assert counts["train"] == len(t.load_jsonl(t.TRAIN_FILE))
    mcq = [r["messages"][-1]["content"] for r in rows if "**Correct Answer:**" in r["messages"][-1]["content"]]
    assert mcq and all(not t.startswith("**Correct Answer:**") for t in mcq)
    assert all(t.rstrip().splitlines()[-1].startswith("**Correct Answer:**") for t in mcq)

"""Fine-tuning bake-off on Apple Silicon with MLX (LoRA on 4-bit base models).

Trains every model with the same data and the same settings as Housseme's QLoRA run
(src/models/train_lora.py), so the base model is the only thing that changes:

    data        data/sft/nlp_sft_train.jsonl / nlp_sft_val.jsonl (cleaned, group-split)
    LoRA        rank 8, alpha 16 (scale 2.0), dropout 0.05, attention projections, all layers
    optimizer   AdamW (bias correction, no weight decay), lr 2e-4 linear decay to 0, no warmup
    batch       1 x 4 gradient-accumulation steps, 1 epoch, max length 1024, loss on answers only
    seed        42

Metrics per model, for the base model and for the fine-tuned adapter:
    val_loss / val_ppl   on the validation answers (assistant tokens only)
    mcq_accuracy         greedy answer letter vs the gold letter on the validation MCQs
    generations          every validation answer, saved for side-by-side reading

Usage (with the MLX venv, e.g. ~/.venvs/mlx/bin/python):
    python -m src.models.train_mlx prepare
    python -m src.models.train_mlx train phi4-mini
    python -m src.models.train_mlx eval phi4-mini            # base and adapter
    python -m src.models.train_mlx report                    # outputs/mlx/BAKEOFF.md

Layouts (--layout on prepare/train/eval):
    answer-first   the SFT data as written. Since Dec 17 the builder writes the explanation
                   first and "**Correct Answer:** X" last, so this is reason-first too; the
                   Dec 12 answer-first runs used the data from before that change.
    reason-first   moves an answer-first "**Correct Answer:**" line after the explanation, so the
                   model works the problem before it commits to a letter; data already in that
                   order is left unchanged (outputs/mlx/<model>-reason-first)
"""

from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT = Path(__file__).resolve().parents[2]
TRAIN_FILE = ROOT / "data/sft/nlp_sft_train.jsonl"
VAL_FILE = ROOT / "data/sft/nlp_sft_val.jsonl"
OUT = ROOT / "outputs/mlx"
DATA_DIR = OUT / "data"

MODELS: Dict[str, Dict[str, Any]] = {
    "qwen2.5-3b": {"repo": "mlx-community/Qwen2.5-3B-Instruct-4bit",
                   "keys": ["self_attn.q_proj", "self_attn.k_proj", "self_attn.v_proj", "self_attn.o_proj"],
                   "note": "Housseme's base model (baseline)"},
    "phi4-mini": {"repo": "mlx-community/Phi-4-mini-instruct-4bit",
                  "keys": ["self_attn.qkv_proj", "self_attn.o_proj"],     # q, k, v are fused in Phi-3/4
                  "note": "Microsoft Phi-4-mini 3.8B, different family"},
    "qwen3-4b": {"repo": "mlx-community/Qwen3-4B-Instruct-2507-4bit",
                 "keys": ["self_attn.q_proj", "self_attn.k_proj", "self_attn.v_proj", "self_attn.o_proj"],
                 "note": "newer Qwen generation, 4B"},
}

HP = {"rank": 8, "alpha": 16, "dropout": 0.05, "learning_rate": 2e-4, "batch_size": 1,
      "grad_accumulation_steps": 4, "epochs": 1, "max_seq_length": 1024, "seed": 42}

LAYOUTS = ("answer-first", "reason-first")
_ANSWER_FIRST_RE = re.compile(r"(\*\*Correct Answer:\*\*[^\n]*)\n+(\*\*Step-by-Step Explanation:\*\*.*)\Z", re.S)

GOLD_RE = re.compile(r"\*\*Correct Answer:\*\*\s*\(?([A-D])\b")
PRED_RES = [   # letters are upper case only, so "the answer is a probability" is not "A"
    re.compile(r"\*\*Correct Answer:\*\*\s*\(?([A-D])\b"),
    re.compile(r"(?i:(?:correct\s+)?(?:answer|option)(?:\s+is)?\s*[:=]?)\s*\**\s*\(?([A-D])\b"),
    re.compile(r"\A\s*\**\(?([A-D])\)?(?:[.):*]|\s*$)"),        # output starts with the letter
]


# ------------------------------------------------------------------ data

def load_jsonl(path: Path) -> List[Dict[str, Any]]:
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def data_dir_for(layout: str) -> Path:
    return DATA_DIR if layout == "answer-first" else OUT / f"data-{layout}"


def run_dir_for(key: str, layout: str) -> Path:
    return OUT / key if layout == "answer-first" else OUT / f"{key}-{layout}"


def reason_first(text: str) -> str:
    """Move the answer line after the explanation; any other answer is returned unchanged."""
    m = _ANSWER_FIRST_RE.match(text)
    return f"{m.group(2).rstrip()}\n\n{m.group(1).strip()}" if m else text


def apply_layout(messages: List[Dict[str, str]], layout: str) -> List[Dict[str, str]]:
    if layout == "answer-first":
        return messages
    return messages[:-1] + [{**messages[-1], "content": reason_first(messages[-1]["content"])}]


def prepare(data_dir: Optional[Path] = None, train_file: Path = TRAIN_FILE, val_file: Path = VAL_FILE,
            layout: str = "answer-first") -> Dict[str, int]:
    """MLX reads {train,valid,test}.jsonl with only a `messages` field; test = validation."""
    data_dir = data_dir or data_dir_for(layout)
    data_dir.mkdir(parents=True, exist_ok=True)
    counts = {}
    for name, src in (("train", train_file), ("valid", val_file), ("test", val_file)):
        rows = load_jsonl(src)
        for r in rows:
            roles = [m["role"] for m in r["messages"]]
            if roles != ["system", "user", "assistant"]:
                raise ValueError(f"{r.get('id')}: expected system, user, assistant, got {roles}")
        with (data_dir / f"{name}.jsonl").open("w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps({"messages": apply_layout(r["messages"], layout)}, ensure_ascii=False) + "\n")
        counts[name] = len(rows)
    return counts


def gold_letter(record: Dict[str, Any]) -> Optional[str]:
    m = GOLD_RE.search(record["messages"][-1]["content"])
    return m.group(1) if m else None


def predicted_letter(text: str) -> Optional[str]:
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    for pattern in PRED_RES:
        m = pattern.search(text)
        if m:
            return m.group(1)
    return None


# ------------------------------------------------------------------ training

def lora_config(key: str, n_train: int, layout: str = "answer-first") -> Dict[str, Any]:
    spec = MODELS[key]
    iters = math.ceil(n_train * HP["epochs"] / HP["batch_size"])
    updates = math.ceil(iters / HP["grad_accumulation_steps"])
    return {
        "model": spec["repo"], "train": True, "data": str(data_dir_for(layout)), "fine_tune_type": "lora",
        "mask_prompt": True, "num_layers": -1, "seed": HP["seed"],
        "batch_size": HP["batch_size"], "grad_accumulation_steps": HP["grad_accumulation_steps"],
        "iters": iters, "max_seq_length": HP["max_seq_length"],
        "learning_rate": HP["learning_rate"],
        "optimizer": "adamw",
        "optimizer_config": {"adamw": {"weight_decay": 0.0, "bias_correction": True}},
        "lr_schedule": {"name": "linear_schedule", "arguments": [HP["learning_rate"], 0.0, updates]},
        "lora_parameters": {"rank": HP["rank"], "scale": HP["alpha"] / HP["rank"],
                            "dropout": HP["dropout"], "keys": spec["keys"]},
        "adapter_path": str(run_dir_for(key, layout) / "adapter"),
        "steps_per_report": 10, "steps_per_eval": 1000, "val_batches": -1, "save_every": 1000,
    }


def train(key: str, layout: str = "answer-first") -> Path:
    import yaml  # installed with mlx-lm
    data_dir = data_dir_for(layout)
    if not (data_dir / "train.jsonl").exists():
        prepare(layout=layout)
    n_train = sum(1 for _ in (data_dir / "train.jsonl").open())
    run_dir = run_dir_for(key, layout)
    run_dir.mkdir(parents=True, exist_ok=True)
    cfg = lora_config(key, n_train, layout)
    cfg_path = run_dir / "lora_config.yaml"
    cfg_path.write_text(yaml.safe_dump(cfg, sort_keys=False))
    started = time.perf_counter()
    with (run_dir / "train.log").open("w") as log:
        subprocess.run([sys.executable, "-m", "mlx_lm", "lora", "--config", str(cfg_path)],
                       check=True, stdout=log, stderr=subprocess.STDOUT, cwd=ROOT)
    (run_dir / "train_info.json").write_text(json.dumps(
        {"model": MODELS[key]["repo"], "layout": layout, "train_seconds": round(time.perf_counter() - started, 1),
         "hyperparameters": HP, "iters": cfg["iters"]}, indent=2))
    return run_dir / "adapter"


# ------------------------------------------------------------------ evaluation

def val_loss(repo: str, adapter: Optional[Path], data_dir: Path = DATA_DIR) -> Dict[str, float]:
    cmd = [sys.executable, "-m", "mlx_lm", "lora", "--model", repo, "--data", str(data_dir), "--test",
           "--test-batches", "-1", "--batch-size", "1", "--mask-prompt",
           "--max-seq-length", str(HP["max_seq_length"]), "--adapter-path", str(adapter) if adapter else ""]
    out = subprocess.run(cmd, check=True, capture_output=True, text=True, cwd=ROOT).stdout
    m = re.search(r"Test loss (\d+(?:\.\d+)?), Test ppl (\d+(?:\.\d+)?)", out)
    if not m:
        raise RuntimeError(f"could not read test loss from mlx_lm output:\n{out[-2000:]}")
    return {"val_loss": float(m.group(1)), "val_ppl": float(m.group(2))}


def generate_all(repo: str, adapter: Optional[Path], rows: List[Dict[str, Any]],
                 max_tokens: int = 512) -> List[Dict[str, Any]]:
    from mlx_lm import generate, load
    model, tokenizer = load(repo, adapter_path=str(adapter) if adapter else None)
    out = []
    for r in rows:
        prompt = tokenizer.apply_chat_template(r["messages"][:-1], add_generation_prompt=True, tokenize=False)
        started = time.perf_counter()
        text = generate(model, tokenizer, prompt=prompt, max_tokens=max_tokens, verbose=False)  # greedy
        out.append({"id": r.get("id"), "category": r.get("category"), "gold": gold_letter(r),
                    "predicted": predicted_letter(text), "seconds": round(time.perf_counter() - started, 2),
                    "output": text, "reference": r["messages"][-1]["content"]})
    return out


def mcq_accuracy(gens: List[Dict[str, Any]]) -> Dict[str, Any]:
    scored = [g for g in gens if g["gold"]]
    correct = sum(g["predicted"] == g["gold"] for g in scored)
    return {"mcq_n": len(scored), "mcq_correct": correct,
            "mcq_accuracy": round(correct / len(scored), 4) if scored else None,
            "mcq_unparsed": sum(g["predicted"] is None for g in scored)}


def evaluate(key: str, which: str = "both", layout: str = "answer-first") -> Dict[str, Any]:
    repo = MODELS[key]["repo"]
    rows = load_jsonl(VAL_FILE)
    data_dir = data_dir_for(layout)
    if not (data_dir / "test.jsonl").exists():
        prepare(layout=layout)
    run_dir = run_dir_for(key, layout)
    run_dir.mkdir(parents=True, exist_ok=True)
    metrics_path = run_dir / "metrics.json"
    metrics = json.loads(metrics_path.read_text()) if metrics_path.exists() else {"model": repo}
    variants = {"base": None, "finetuned": run_dir / "adapter"}
    for name, adapter in variants.items():
        if which not in ("both", name):
            continue
        if adapter and not (adapter / "adapters.safetensors").exists():
            raise FileNotFoundError(f"No trained adapter in {adapter}; run `train {key}` first")
        gen_path = run_dir / f"generations_{name}.jsonl"
        if name == "base" and not gen_path.exists() and (OUT / key / gen_path.name).exists():
            gen_path = OUT / key / gen_path.name        # base answers do not depend on the layout
        cached = load_jsonl(gen_path) if gen_path.exists() else []
        if [g["id"] for g in cached] == [r.get("id") for r in rows]:     # same validation set: reuse
            gens = cached
        else:
            gens = generate_all(repo, adapter, rows)
            with gen_path.open("w", encoding="utf-8") as f:
                for g in gens:
                    f.write(json.dumps(g, ensure_ascii=False) + "\n")
        metrics[name] = {**val_loss(repo, adapter, data_dir), **mcq_accuracy(gens),
                         "seconds_per_answer": round(sum(g["seconds"] for g in gens) / len(gens), 2)}
        metrics_path.write_text(json.dumps(metrics, indent=2))
    return metrics


def report() -> Path:
    lines = ["# Fine-tuning bake-off (MLX, Apple Silicon)", "",
             f"Same data ({TRAIN_FILE.name} / {VAL_FILE.name}) and settings for every model: "
             + ", ".join(f"{k} {v}" for k, v in HP.items()) + ".", "",
             "| Model | Variant | Val loss | Val PPL | MCQ accuracy | Unparsed | s / answer | Train time |",
             "|---|---|---|---|---|---|---|---|"]
    runs = [(key, layout) for key in MODELS for layout in LAYOUTS]
    for key, layout in runs:
        run_dir = run_dir_for(key, layout)
        mpath = run_dir / "metrics.json"
        if not mpath.exists():
            continue
        m = json.loads(mpath.read_text())
        info_path = run_dir / "train_info.json"
        train_s = json.loads(info_path.read_text())["train_seconds"] if info_path.exists() else None
        for variant in ("base", "finetuned"):
            v = m.get(variant)
            if not v or (variant == "base" and layout != "answer-first"):
                continue                                   # base answers are the same for every layout
            acc = f"{v['mcq_correct']}/{v['mcq_n']} ({v['mcq_accuracy']:.0%})" if v.get("mcq_n") else "-"
            label = variant if variant == "base" else f"finetuned ({layout})"
            lines.append(f"| {key} | {label} | {v['val_loss']:.3f} | {v['val_ppl']:.2f} | {acc} | "
                         f"{v['mcq_unparsed']} | {v['seconds_per_answer']} | "
                         f"{f'{train_s / 60:.1f} min' if variant == 'finetuned' and train_s else '-'} |")
    lines += ["", "How to read this:",
              "- Val loss / PPL: on the validation answers only (prompt masked). Lower means closer to the "
              "reference wording; it does not show whether answers are right.",
              "- MCQ accuracy: greedy decoding, 512 new tokens, letter read from the output. An output "
              "that names no letter (often a base model cut off mid-explanation) counts as wrong.",
              "- answer-first trains on the data as written; reason-first moves an answer-first "
              "\"**Correct Answer:**\" line after the explanation. Data built since Dec 17 is already "
              "explanation-first, so both layouts then train on the same text.",
              "- 54 questions: a difference of a few answers can be chance (about +/-13 points at 95%)."]
    path = OUT / "BAKEOFF.md"
    path.write_text("\n".join(lines) + "\n")
    return path


def main(argv: Optional[List[str]] = None) -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("prepare")
    s.add_argument("--layout", choices=LAYOUTS, default="answer-first")
    for name in ("train", "eval"):
        s = sub.add_parser(name)
        s.add_argument("model", choices=sorted(MODELS))
        s.add_argument("--layout", choices=LAYOUTS, default="answer-first")
        if name == "eval":
            s.add_argument("--which", choices=("both", "base", "finetuned"), default="both")
    sub.add_parser("report")
    args = p.parse_args(argv)
    if args.cmd == "prepare":
        print(prepare(layout=args.layout))
    elif args.cmd == "train":
        print(train(args.model, args.layout))
    elif args.cmd == "eval":
        print(json.dumps(evaluate(args.model, args.which, args.layout), indent=2))
    else:
        print(report())


if __name__ == "__main__":
    main()

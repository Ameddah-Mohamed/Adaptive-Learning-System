"""
SFT Dataset Validator, Compiler & Schema Standardizer.
Converts raw domain-specific records from:
- math_derivations.jsonl
- code_debugging.jsonl
- exercise_bank.jsonl
- grading_rubrics.jsonl
into industry-standard Chat/Alpaca formats with train/val splits and strict validation.

Data-quality rules (December review):
- No invented content: a rubric without an exercise and a graded sample
  submission is skipped, never filled with a placeholder.
- Every graded sample submission of a rubric becomes its own example, except
  drafted samples marked "review": "pending", which wait for a person.
- Exercise-bank items flagged needs_review are skipped.
- Exercise answers give the letter and the option text ("C (2/3)"), so the
  model learns the value, not a letter.
- Exercise answers put the explanation first and "**Correct Answer:**" last.
  With the answer first, fine-tuned models committed to a letter before
  reasoning: in the December MLX bake-off (docs/MLX_BAKEOFF.md on
  amani/mlx-bakeoff), reason-first scored 29/54 vs 25/54 on Qwen2.5-3B.
- Exact duplicate prompts are removed.
- The train/val split is made per category (each category keeps ~80/20) and by
  group: variants of one question that differ only in numbers or quoted
  strings, and all samples of one rubric, always land on the same side, so
  validation never contains a reworded training item.
"""

import ast
import hashlib
import json
import random
import re
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SFT_DIR = PROJECT_ROOT / "data" / "sft"

CATEGORIES = ["math_derivations", "code_debugging", "exercise_bank", "grading_rubrics"]
VAL_FRACTION = 0.20
SPLIT_SEED = 42

SYSTEM_PROMPT = (
    "You are the Specialized AI Tutor for the ENSIA Natural Language Processing course. "
    "You provide rigorous mathematical derivations, explain code debugging with PyTorch "
    "tensor shapes, and grade submissions against marking rubrics."
)


def check_latex_balance(text: str) -> Tuple[bool, str]:
    """Checks whether single and double dollar sign math delimiters are balanced."""
    # Check double dollar $$ balance
    double_dollars = len(re.findall(r"\$\$", text))
    if double_dollars % 2 != 0:
        return False, f"Unbalanced display math delimiters '$$' (count: {double_dollars})"

    # Remove all balanced $$ blocks to isolate single $ delimiters
    cleaned = re.sub(r"\$\$.*?\$\$", "", text, flags=re.DOTALL)
    single_dollars = len(re.findall(r"(?<!\\)\$", cleaned))
    if single_dollars % 2 != 0:
        return False, f"Unbalanced inline math delimiters '$' (count: {single_dollars})"

    return True, "OK"


def check_code_syntax(code_str: str) -> Tuple[bool, str]:
    """Validates that a python code snippet parses without syntax errors."""
    try:
        ast.parse(code_str)
        return True, "OK"
    except SyntaxError as e:
        return False, f"SyntaxError in code: {e.msg} at line {e.lineno}"


# --------------------------------------------------------------------------- grouping

def template_key(text: str) -> str:
    """
    The question with numbers and short quoted strings masked. Two prompts
    with the same key are variants of one question ("distance between
    'saturday' and 'sunday'" vs "'speech' and 'speed'").
    """
    text = re.sub(r"(['\"“‘])[^'\"”’\n]{1,40}(['\"”’])", "Q", text)
    text = re.sub(r"\d+(\.\d+)?", "#", text)
    return re.sub(r"\s+", " ", text).strip().lower()


def _stable_id(category: str, *parts: str) -> str:
    digest = hashlib.sha256("|".join(parts).encode("utf-8")).hexdigest()[:8]
    return f"{category[:4].upper()}-{digest}"


# --------------------------------------------------------------------------- conversion

def _chat(item_id: str, category: str, topic: str, user: str, assistant: str,
          group: str) -> Dict[str, Any]:
    return {
        "id": item_id,
        "category": category,
        "topic": topic,
        "group": group,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user},
            {"role": "assistant", "content": assistant},
        ],
    }


def _rubric_grid(raw: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Marking criteria in either rubric format, as [{item, criteria, points}]."""
    if raw.get("marking_grid"):
        return raw["marking_grid"]
    return [{"item": c.get("name", "Criterion"), "criteria": c.get("description", ""),
             "points": c.get("points", 0)} for c in raw.get("criteria", [])]


def format_records(category: str, raw: Dict[str, Any]) -> Tuple[List[Dict[str, Any]], Optional[str]]:
    """
    Convert one raw record into chat examples. Returns (examples, skip_reason):
    a record can give several examples (one per graded sample submission) or
    none, with the reason it was skipped.
    """
    topic = raw.get("topic", "NLP Curriculum")
    item_id = raw.get("id") or _stable_id(category, topic, raw.get("instruction", ""))

    if category == "math_derivations":
        user = f"Problem Topic: {topic}\n\n{raw.get('instruction', raw.get('title', ''))}"
        assistant = raw.get("response", "")
        return [_chat(item_id, category, topic, user, assistant, template_key(user))], None

    if category == "code_debugging":
        user = (f"Topic: {topic}\n\nPlease diagnose and fix the following buggy implementation:\n\n"
                f"```python\n{raw.get('buggy_code', '')}\n```\n\nRuntime Traceback:\n"
                f"```\n{raw.get('error_type', '')}\n```")
        assistant = (f"### Diagnosis & Root Cause\n{raw.get('explanation', '')}\n\n"
                     f"### Corrected Implementation\n```python\n{raw.get('fixed_code', '')}\n```")
        return [_chat(item_id, category, topic, user, assistant, template_key(user))], None

    if category == "exercise_bank":
        if raw.get("needs_review"):
            return [], f"needs_review: {raw['needs_review']}"
        question = raw.get("question", "")
        options = raw.get("options") if isinstance(raw.get("options"), dict) else None
        opts_str = "\n" + "\n".join(f"{k}. {v}" for k, v in options.items()) if options else ""
        user = f"Topic: {topic} ({raw.get('difficulty', 'intermediate')})\n\n{question}{opts_str}"
        letter = raw.get("correct_answer", "")
        answer = f"{letter} ({options[letter]})" if options and letter in options else letter
        # Reason first, answer last: the model works the problem out before it
        # commits to a letter (see the "Exercise answers" rule above).
        assistant = (f"**Step-by-Step Explanation:**\n{raw.get('explanation', '')}\n\n"
                     f"**Correct Answer:** {answer}")
        return [_chat(item_id, category, topic, user, assistant, template_key(question))], None

    if category == "grading_rubrics":
        exercise = (raw.get("exercise") or "").strip()
        samples = [s for s in raw.get("sample_submissions", []) if (s.get("text") or "").strip()]
        # Drafted samples wait for a person: "review": "pending" until checked.
        pending = [s for s in samples if s.get("review") == "pending"]
        samples = [s for s in samples if s.get("review") != "pending"]
        if exercise and pending and not samples:
            return [], f"{len(pending)} graded samples awaiting human review"
        if not exercise or not samples:
            missing = " and ".join(m for m, ok in (("exercise", exercise), ("graded sample submission", samples)) if not ok)
            return [], f"no {missing}"
        total = raw.get("total_points", raw.get("max_score"))
        grid = "\n".join(f"- {g.get('item', 'Criterion')}: {g.get('criteria', '')} ({g.get('points', 0)} pts)"
                         for g in _rubric_grid(raw))
        examples = []
        for i, sample in enumerate(samples, start=1):
            user = (f"Exercise: {exercise}\nTotal Points: {total}\n\nMarking Grid:\n{grid}\n\n"
                    f"Student Submission:\n{sample['text']}")
            assistant = (f"**Awarded Score:** {sample.get('score', 0)} / {total}\n\n"
                         f"**Feedback:**\n{sample.get('feedback', '')}")
            # All samples of one rubric share a group: same exercise, same grid.
            examples.append(_chat(f"{item_id}-S{i}", category, topic, user, assistant, f"rubric:{item_id}"))
        return examples, None

    return [], f"unknown category {category}"


def format_to_chat(category: str, raw_item: Dict[str, Any]) -> Dict[str, Any]:
    """First chat example of a record (kept for callers of the old single-record API)."""
    examples, reason = format_records(category, raw_item)
    if not examples:
        raise ValueError(f"{raw_item.get('id')}: {reason}")
    return examples[0]


# --------------------------------------------------------------------------- split

def group_split(records: List[Dict[str, Any]], val_fraction: float = VAL_FRACTION,
                seed: int = SPLIT_SEED) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """
    Split per category, keeping each group whole. Groups are shuffled with a
    fixed seed and moved to validation while they fit within the category's
    target share; a category with at least two groups always gets at least
    its smallest group in validation.
    """
    train, val = [], []
    by_cat: Dict[str, Dict[str, List[Dict[str, Any]]]] = defaultdict(lambda: defaultdict(list))
    for r in records:
        by_cat[r["category"]][r["group"]].append(r)
    for cat in sorted(by_cat):
        groups = by_cat[cat]
        keys = sorted(groups)
        random.Random(f"{seed}:{cat}").shuffle(keys)
        total = sum(len(g) for g in groups.values())
        target = round(total * val_fraction)
        val_keys, n_val = set(), 0
        if len(keys) >= 2:
            for k in keys:
                if len(val_keys) == len(keys) - 1:
                    break
                if n_val + len(groups[k]) <= target:
                    val_keys.add(k)
                    n_val += len(groups[k])
            if not val_keys:
                smallest = min(keys, key=lambda k: len(groups[k]))
                val_keys.add(smallest)
        for k in sorted(groups):
            (val if k in val_keys else train).extend(groups[k])
    return train, val


# --------------------------------------------------------------------------- compile

def _write_jsonl(path: Path, rows: List[Dict[str, Any]]) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def compile_and_validate_all_datasets(sft_dir: Path = SFT_DIR) -> Dict[str, Any]:
    """
    Validates all files in data/sft and compiles standard chat & train/val splits.
    """
    records: List[Dict[str, Any]] = []
    report: Dict[str, Any] = {"valid_count": 0, "errors": [], "skipped": [], "duplicates_removed": [],
                              "by_category": {}}
    seen_prompts: Dict[str, str] = {}

    for cat in CATEGORIES:
        file_path = sft_dir / f"{cat}.jsonl"
        if not file_path.exists():
            continue
        cat_count = 0
        with open(file_path, "r", encoding="utf-8") as f:
            for line_no, line in enumerate(f, start=1):
                line = line.strip()
                if not line:
                    continue
                try:
                    data = json.loads(line)
                except Exception as e:
                    report["errors"].append(f"[{cat}:{line_no}] Invalid JSON: {e}")
                    continue

                if "fixed_code" in data:
                    ok, msg = check_code_syntax(data["fixed_code"])
                    if not ok:
                        report["errors"].append(f"[{cat}:{line_no}] Code error: {msg}")

                examples, skip_reason = format_records(cat, data)
                if skip_reason:
                    report["skipped"].append(f"{data.get('id', f'{cat}:{line_no}')}: {skip_reason}")
                for ex in examples:
                    prompt = re.sub(r"\s+", " ", ex["messages"][1]["content"]).strip()
                    if prompt in seen_prompts:
                        report["duplicates_removed"].append(f"{ex['id']} duplicates {seen_prompts[prompt]}")
                        continue
                    seen_prompts[prompt] = ex["id"]
                    ok_latex, msg_latex = check_latex_balance(ex["messages"][-1]["content"])
                    if not ok_latex:
                        report["errors"].append(f"[{cat}:{line_no}] LaTeX error: {msg_latex}")
                    records.append(ex)
                    cat_count += 1
        report["by_category"][cat] = cat_count

    report["valid_count"] = len(records)
    train_split, val_split = group_split(records)

    chat_file = sft_dir / "nlp_sft_all_chat.jsonl"
    alpaca_file = sft_dir / "nlp_sft_all_alpaca.jsonl"
    train_file = sft_dir / "nlp_sft_train.jsonl"
    val_file = sft_dir / "nlp_sft_val.jsonl"
    _write_jsonl(chat_file, records)
    _write_jsonl(alpaca_file, [{
        "instruction": r["messages"][1]["content"], "input": "", "output": r["messages"][2]["content"],
        "category": r["category"], "topic": r["topic"],
    } for r in records])
    _write_jsonl(train_file, train_split)
    _write_jsonl(val_file, val_split)

    report["train_count"] = len(train_split)
    report["val_count"] = len(val_split)
    report["split_by_category"] = {
        cat: {"train": sum(r["category"] == cat for r in train_split),
              "val": sum(r["category"] == cat for r in val_split)}
        for cat in report["by_category"]
    }
    report["train_val_group_overlap"] = len({r["group"] for r in train_split} & {r["group"] for r in val_split})
    report["output_files"] = [str(p.relative_to(PROJECT_ROOT)) if p.is_relative_to(PROJECT_ROOT) else str(p)
                              for p in (chat_file, alpaca_file, train_file, val_file)]
    return report


if __name__ == "__main__":
    print("Compiling and validating all SFT datasets...")
    report = compile_and_validate_all_datasets()
    print("\nValidation Summary:")
    print(f"Total Valid Records: {report['valid_count']}")
    print(f"Train Split: {report['train_count']} | Val Split: {report['val_count']}")
    print("Train/Val by Category:", report["split_by_category"])
    print(f"Question groups in both train and val: {report['train_val_group_overlap']}")
    for key, label in (("skipped", "Skipped"), ("duplicates_removed", "Duplicates removed")):
        if report[key]:
            print(f"{label} ({len(report[key])}):")
            for line in report[key]:
                print(f" - {line}")
    if report["errors"]:
        print(f"Warnings / Errors ({len(report['errors'])}):")
        for err in report["errors"]:
            print(f" - {err}")
    else:
        print("All records 100% validated (No JSON, LaTeX, or Code errors found).")

"""
Data-quality checks for the exercise bank and the SFT train/val splits.

Each check returns a list of problems (empty = pass), so the same code backs
the pytest suite (tests/test_data_quality.py) and a readable report:

    python -m src.data_processing.check_data_quality

Checks:
  rubrics         every rubric has an exercise and graded samples; each
                  sample's per-criterion scores add up to its score
  exercise bank   repeated option values, answer letter missing from the
                  options, one letter holding too large a share of answers,
                  extraction leftovers (stray trailing "s")
  SFT splits      placeholder or empty grading examples, duplicate prompts,
                  the same question (up to numbers / quoted strings) in both
                  train and val, categories missing from val or badly
                  unbalanced, answer-letter bias, needs_review items present
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List

from src.data_processing.validate_sft_dataset import template_key

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SFT_DIR = PROJECT_ROOT / "data" / "sft"

MAX_LETTER_SHARE = 0.40          # uniform over 4 options is 0.25
VAL_SHARE_RANGE = (0.10, 0.35)   # per category, for categories with >= 5 examples
_ANSWER_LETTER = re.compile(r"\*\*Correct Answer:\*\*\s*([A-D])\b")


def load_jsonl(path: Path) -> List[Dict[str, Any]]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def _user(r: Dict[str, Any]) -> str:
    return next(m["content"] for m in r["messages"] if m["role"] == "user")


def _assistant(r: Dict[str, Any]) -> str:
    return next(m["content"] for m in r["messages"] if m["role"] == "assistant")


def _letter_bias(letters: List[str], what: str) -> List[str]:
    if len(letters) < 20:
        return []
    letter, n = Counter(letters).most_common(1)[0]
    share = n / len(letters)
    return [f"{what}: '{letter}' is the answer {share:.0%} of the time "
            f"({n}/{len(letters)}, limit {MAX_LETTER_SHARE:.0%})"] if share > MAX_LETTER_SHARE else []


# --------------------------------------------------------------------- exercise bank

def check_exercise_bank(rows: List[Dict[str, Any]]) -> Dict[str, List[str]]:
    usable = [r for r in rows if not r.get("needs_review")]
    with_options = [r for r in usable if isinstance(r.get("options"), dict)]
    return {
        "repeated_option_values": [
            r["id"] for r in with_options
            if len(set(map(str, r["options"].values()))) < len(r["options"])],
        "answer_not_in_options": [
            r["id"] for r in with_options if r.get("correct_answer") not in r["options"]],
        "answer_letter_bias": _letter_bias(
            [r["correct_answer"] for r in with_options], "exercise bank"),
        "extraction_leftovers": [
            r["id"] for r in usable if re.search(r"\s+s\s*$", r.get("question", ""))],
        "empty_question_or_explanation": [
            r["id"] for r in usable
            if not r.get("question", "").strip() or not r.get("explanation", "").strip()],
    }


# --------------------------------------------------------------------- rubrics

def _criteria_points(r: Dict[str, Any]) -> Dict[str, float]:
    if r.get("marking_grid"):
        return {g.get("item", ""): g.get("points", 0) for g in r["marking_grid"]}
    return {c.get("name", ""): c.get("points", 0) for c in r.get("criteria", [])}


def check_grading_rubrics(rows: List[Dict[str, Any]]) -> Dict[str, List[str]]:
    inconsistent = []
    for r in rows:
        total = r.get("total_points", r.get("max_score"))
        points = _criteria_points(r)
        for s in r.get("sample_submissions", []):
            sid = f"{r['id']}/{s.get('student_id')}"
            if total is not None and not 0 <= s.get("score", 0) <= total:
                inconsistent.append(f"{sid}: score {s.get('score')} outside 0-{total}")
            scores = s.get("criterion_scores")
            if scores:
                if abs(sum(scores.values()) - s.get("score", 0)) > 1e-6:
                    inconsistent.append(f"{sid}: criterion scores add up to {sum(scores.values())}, not {s.get('score')}")
                for name, v in scores.items():
                    if name not in points or not 0 <= v <= points[name]:
                        inconsistent.append(f"{sid}: '{name}' = {v} is not a criterion within its points")
    return {
        "rubric_without_exercise": [r["id"] for r in rows if not (r.get("exercise") or "").strip()],
        "rubric_without_samples": [r["id"] for r in rows if not r.get("sample_submissions")],
        "sample_scores_inconsistent": inconsistent,
    }


# ------------------------------------------------------------------------ SFT splits

def check_sft_splits(train: List[Dict[str, Any]], val: List[Dict[str, Any]],
                     needs_review_ids: List[str] = ()) -> Dict[str, List[str]]:
    everything = train + val
    problems: Dict[str, List[str]] = {}

    problems["placeholder_grading"] = [
        r["id"] for r in everything if r["category"] == "grading_rubrics" and (
            re.search(r"^Exercise:\s*$", _user(r), re.M)
            or re.search(r"Student Submission:\s*Sample answer\s*$", _user(r))
            or "Marking Grid:\n\n" in _user(r))]

    prompts = Counter(re.sub(r"\s+", " ", _user(r)).strip() for r in everything)
    problems["duplicate_prompts"] = [p[:80] for p, n in prompts.items() if n > 1]

    train_keys = {template_key(_user(r)) for r in train}
    problems["val_questions_seen_in_train"] = [r["id"] for r in val if template_key(_user(r)) in train_keys]
    if all("group" in r for r in everything):
        shared = {r["group"] for r in train} & {r["group"] for r in val}
        problems["groups_in_both_splits"] = sorted(shared)[:20]

    split_issues = []
    for cat in sorted({r["category"] for r in everything}):
        n_train = sum(r["category"] == cat for r in train)
        n_val = sum(r["category"] == cat for r in val)
        total = n_train + n_val
        if total >= 5:
            share = n_val / total
            lo, hi = VAL_SHARE_RANGE
            if not lo <= share <= hi:
                split_issues.append(f"{cat}: {n_train} train / {n_val} val ({share:.0%} val, "
                                    f"expected {lo:.0%}-{hi:.0%})")
    problems["unbalanced_split"] = split_issues

    letters = [m.group(1) for r in everything if (m := _ANSWER_LETTER.search(_assistant(r)))]
    problems["answer_letter_bias"] = _letter_bias(letters, "SFT exercise answers")

    review = set(needs_review_ids)
    problems["needs_review_items_included"] = [r["id"] for r in everything if r["id"] in review]
    return problems


# ---------------------------------------------------------------------------- report

def run_all(sft_dir: Path = SFT_DIR) -> Dict[str, Dict[str, List[str]]]:
    bank = load_jsonl(sft_dir / "exercise_bank.jsonl")
    review_ids = [r["id"] for r in bank if r.get("needs_review")]
    return {
        "exercise_bank": check_exercise_bank(bank),
        "grading_rubrics": check_grading_rubrics(load_jsonl(sft_dir / "grading_rubrics.jsonl")),
        "sft_splits": check_sft_splits(load_jsonl(sft_dir / "nlp_sft_train.jsonl"),
                                       load_jsonl(sft_dir / "nlp_sft_val.jsonl"), review_ids),
    }


def summary_numbers(sft_dir: Path = SFT_DIR) -> Dict[str, Any]:
    """Headline numbers for the report."""
    bank = load_jsonl(sft_dir / "exercise_bank.jsonl")
    train = load_jsonl(sft_dir / "nlp_sft_train.jsonl")
    val = load_jsonl(sft_dir / "nlp_sft_val.jsonl")
    usable = [r for r in bank if not r.get("needs_review")]
    rubrics = load_jsonl(sft_dir / "grading_rubrics.jsonl")
    samples = [s for r in rubrics for s in r.get("sample_submissions", [])]
    return {
        "rubric_samples": len(samples),
        "rubric_samples_awaiting_review": sum(s.get("review") == "pending" for s in samples),
        "bank_items": len(bank),
        "bank_needs_review": len(bank) - len(usable),
        "bank_answer_letters": dict(sorted(Counter(r["correct_answer"] for r in usable).items())),
        "bank_distinct_questions": len({template_key(r["question"]) for r in usable}),
        "sft_train": len(train),
        "sft_val": len(val),
        "sft_distinct_questions": len({template_key(_user(r)) for r in train + val}),
        "sft_by_category": {c: {"train": sum(r["category"] == c for r in train),
                                "val": sum(r["category"] == c for r in val)}
                            for c in sorted({r["category"] for r in train + val})},
    }


def main() -> int:
    results = run_all()
    failed = 0
    for section, checks in results.items():
        print(f"\n[{section}]")
        for name, problems in checks.items():
            status = "PASS" if not problems else f"FAIL ({len(problems)})"
            print(f"  {status:<10} {name}")
            for p in problems[:5]:
                print(f"             - {p}")
            failed += bool(problems)
    print("\n[numbers]")
    for k, v in summary_numbers().items():
        print(f"  {k}: {v}")
    print(f"\n{'All checks passed.' if not failed else f'{failed} check(s) failed.'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

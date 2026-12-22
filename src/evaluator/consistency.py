"""
Grading-Consistency Experiment (Yacine's module).

Plan requirement: *"Evaluate the consistency of the grader with instructor
grades on 20+ exam answers"* — implemented as:

1. ``data/sft/grading_eval_set.jsonl`` holds 24 rubric-graded answers, each
   with the instructor's official score (``instructor_score``).
2. This module runs :class:`~src.evaluator.grader.SubmissionEvaluator` over the
   whole set and compares: MAE, Pearson correlation, within-0.5 agreement and
   per-rubric MAE.

Run standalone:  ``python -m src.evaluator.consistency``
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any, Dict, List, Optional

from src.evaluator.grader import PROJECT_ROOT as GRADER_ROOT, SubmissionEvaluator

EVAL_SET_PATH = GRADER_ROOT / "data" / "sft" / "grading_eval_set.jsonl"


def load_eval_set(path: Optional[Path] = None) -> List[Dict[str, Any]]:
    path = Path(path) if path else EVAL_SET_PATH
    entries = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                entries.append(json.loads(line))
    return entries


def _mean(values: List[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def pearson_correlation(xs: List[float], ys: List[float]) -> float:
    n = len(xs)
    if n < 2:
        return 0.0
    mean_x, mean_y = _mean(xs), _mean(ys)
    cov = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    var_x = sum((x - mean_x) ** 2 for x in xs)
    var_y = sum((y - mean_y) ** 2 for y in ys)
    if var_x <= 0 or var_y <= 0:
        return 0.0
    return cov / math.sqrt(var_x * var_y)


def evaluate_grading_consistency(evaluator: Optional[SubmissionEvaluator] = None,
                                 eval_set_path: Optional[Path] = None,
                                 max_entries: Optional[int] = None) -> Dict[str, Any]:
    """Grade every eval-set answer and compare with the instructor score."""
    entries = load_eval_set(eval_set_path)
    if max_entries:
        entries = entries[:max_entries]
    evaluator = evaluator or SubmissionEvaluator(use_llm=False)

    per_entry: List[Dict[str, Any]] = []
    for entry in entries:
        result = evaluator.grade(
            entry.get("problem_statement", ""),
            entry.get("marking_scheme", ""),
            entry.get("student_submission", ""),
            rubric_id=entry.get("rubric_id"),
        )
        ev = result["evaluation"]
        per_entry.append({
            "id": entry.get("id"),
            "rubric_id": entry.get("rubric_id"),
            "instructor_score": float(entry["instructor_score"]),
            "grader_score": float(ev["earned_score"]),
            "total_score": float(ev["total_score"]),
            "abs_error": round(abs(float(entry["instructor_score"]) - float(ev["earned_score"])), 2),
        })

    n = len(per_entry)
    mae = round(_mean([e["abs_error"] for e in per_entry]), 3)
    instructor_scores = [e["instructor_score"] for e in per_entry]
    grader_scores = [e["grader_score"] for e in per_entry]
    r = round(pearson_correlation(instructor_scores, grader_scores), 3)
    within_half = sum(1 for e in per_entry if e["abs_error"] <= 0.5)

    per_rubric: Dict[str, Dict[str, Any]] = {}
    for e in per_entry:
        bucket = per_rubric.setdefault(
            e["rubric_id"], {"n": 0, "mae": 0.0, "_sum": 0.0})
        bucket["n"] += 1
        bucket["_sum"] += e["abs_error"]
    for rubric_id, bucket in per_rubric.items():
        bucket["mae"] = round(bucket.pop("_sum") / bucket["n"], 3)

    return {
        "n": n,
        "mae": mae,
        "pearson_r": r,
        "within_0.5": within_half,
        "within_0.5_ratio": round(within_half / n, 3) if n else 0.0,
        "per_rubric": per_rubric,
        "per_entry": per_entry,
        "summary": (
            f"Grader vs instructor on {n} answers: MAE={mae} points, "
            f"Pearson r={r}, {within_half}/{n} within 0.5 points."
        ),
    }


if __name__ == "__main__":
    report = evaluate_grading_consistency()
    print(report["summary"])
    print("\nPer rubric:")
    for rubric_id, bucket in report["per_rubric"].items():
        print(f"  {rubric_id}: MAE={bucket['mae']} (n={bucket['n']})")
    print("\nPer entry:")
    for e in report["per_entry"]:
        print(f"  {e['id']:<28} instructor={e['instructor_score']:>4} "
              f"grader={e['grader_score']:>4} |err|={e['abs_error']}")

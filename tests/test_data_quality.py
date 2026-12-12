"""
Data-quality tests: the committed data must pass every check, and the
cleaning / splitting code must keep doing what fixed the December issues.
"""

import copy
import json
from pathlib import Path

import pytest

from src.data_processing.check_data_quality import (
    check_exercise_bank,
    check_sft_splits,
    load_jsonl,
    run_all,
)
from src.data_processing.clean_exercise_bank import (
    balance_calculation_options,
    clean_bank,
    clean_answer_text,
    flag_needs_review,
    load_bank,
    parse_mcq,
)
from src.data_processing.validate_sft_dataset import format_records, group_split, template_key

SFT_DIR = Path(__file__).resolve().parents[1] / "data" / "sft"


# ------------------------------------------------------------ committed data

@pytest.mark.parametrize("section,check", [
    (section, check) for section, checks in run_all(SFT_DIR).items() for check in checks
])
def test_committed_data_passes(section, check):
    problems = run_all(SFT_DIR)[section][check]
    assert problems == [], f"{section}.{check}: {problems[:5]}"


def test_cleaner_is_idempotent_on_committed_bank():
    rows = load_bank(SFT_DIR / "exercise_bank.jsonl")
    before = copy.deepcopy(rows)
    clean_bank(rows)
    assert rows == before, "exercise_bank.jsonl is not clean: run python -m src.data_processing.clean_exercise_bank"


def test_official_exam_answers_keep_their_letters():
    bank = {r["id"]: r for r in load_jsonl(SFT_DIR / "exercise_bank.jsonl")}
    assert bank["EX-QUIZ1-Q09"]["correct_answer"] == "B"
    fin = bank["EX-FIN24-Q01"]
    assert fin["options"] == {"A": "1/3", "B": "1/2", "C": "2/3", "D": "1"}
    assert fin["correct_answer"] == "C"
    assert "I liked the movie [LABEL=+]" in fin["question"]


# ------------------------------------------------------------------ cleaner

def test_parse_mcq_run_together_and_out_of_order_options():
    stem, opts = parse_mcq("(5) Which word? A. boy\n\nB. princessC. kingD. queen")
    assert stem == "Which word?"
    assert opts == {"A": "boy", "B": "princess", "C": "king", "D": "queen"}
    stem, opts = parse_mcq("(14) Main drawback?\n\nD. Only classification.\n\n- A. Long range.\n\nB. Costly.\n\nC. Overfits.")
    assert stem == "Main drawback?"
    assert opts["D"] == "Only classification." and opts["A"] == "Long range."


def test_parse_mcq_rejects_missing_letters():
    assert parse_mcq("Question? A. one C. three D. four") == (None, None)


def test_answer_text_keeps_power_operator():
    assert clean_answer_text("**Answer: D. 0.5 points**\n\nlength sqrt(1**2 + 3**2)") == "length sqrt(1**2 + 3**2)"
    assert clean_answer_text("**Answer: C, 2/3 (two positive / one negative) 0.25 points**") == \
        "2/3 (two positive / one negative)"


def _calc(item_id, values, answer="A"):
    return {"id": item_id, "type": "calculation", "question": "q", "explanation": "e",
            "options": dict(zip("ABCD", values)), "correct_answer": answer}


def test_calculation_shuffle_keeps_the_correct_value_and_is_stable():
    rows = [_calc(f"EX-T-{i:02d}", ["5.0", "2.5", "7.5", "10.0"]) for i in range(40)]
    balance_calculation_options(rows)
    assert all(r["options"][r["correct_answer"]] == "5.0" for r in rows)
    assert len({r["correct_answer"] for r in rows}) == 4
    again = copy.deepcopy(rows)
    balance_calculation_options(again)
    assert again == rows


def test_repeated_option_values_are_flagged():
    rows = [_calc("EX-DUP", ["2", "2", "4", "4"])]
    flag_needs_review(rows)
    assert "same value" in rows[0]["needs_review"]


# ------------------------------------------------------------------ builder

def test_rubric_without_exercise_is_skipped_not_invented():
    thin = {"id": "R1", "topic": "Perplexity", "max_score": 4.5,
            "criteria": [{"name": "c", "points": 1.0, "description": "d"}]}
    examples, reason = format_records("grading_rubrics", thin)
    assert examples == [] and "exercise" in reason


def test_rubric_uses_every_sample_and_either_format():
    rubric = {"id": "R2", "topic": "t", "exercise": "Compute X.", "max_score": 2,
              "criteria": [{"name": "Step", "points": 2, "description": "right formula"}],
              "sample_submissions": [{"text": "good", "score": 2, "feedback": "ok"},
                                     {"text": "bad", "score": 0, "feedback": "wrong"}]}
    examples, reason = format_records("grading_rubrics", rubric)
    assert reason is None and len(examples) == 2
    assert {e["group"] for e in examples} == {"rubric:R2"}
    assert "- Step: right formula (2 pts)" in examples[0]["messages"][1]["content"]


def test_exercise_answer_names_the_value():
    item = {"id": "E1", "topic": "t", "question": "P(+)?", "options": {"A": "1/3", "B": "2/3"},
            "correct_answer": "B", "explanation": "two of three"}
    (example,), _ = format_records("exercise_bank", item)
    assert "**Correct Answer:** B (2/3)" in example["messages"][2]["content"]


def test_needs_review_items_are_skipped():
    item = {"id": "E2", "question": "q", "options": {"A": "1"}, "correct_answer": "A",
            "explanation": "", "needs_review": "garbled"}
    assert format_records("exercise_bank", item) == ([], "needs_review: garbled")


def test_template_key_merges_number_and_quoted_variants():
    assert template_key("Distance between 'saturday' and 'sunday' with cost 2") == \
        template_key("Distance between 'speech' and 'speed' with cost 1")


def test_group_split_never_splits_a_group():
    records = [{"id": f"{g}-{i}", "category": "exercise_bank", "group": g}
               for g in "ABCDEFGHIJ" for i in range(3)]
    train, val = group_split(records)
    assert {r["group"] for r in train}.isdisjoint({r["group"] for r in val})
    assert 0 < len(val) < len(train)


def test_checks_catch_the_original_problems():
    """The issues found in December, rebuilt in miniature, must all be reported."""
    bank = [_calc(f"EX-{i}", ["1", "2", "3", "4"]) for i in range(30)]
    assert check_exercise_bank(bank)["answer_letter_bias"]

    def chat(i, cat, user, asst="x"):
        return {"id": i, "category": cat, "messages": [
            {"role": "system", "content": "s"}, {"role": "user", "content": user},
            {"role": "assistant", "content": asst}]}
    placeholder = "Exercise: \nTotal Points: 5.0\n\nMarking Grid:\n\n\nStudent Submission:\nSample answer"
    train = [chat("t1", "grading_rubrics", placeholder), chat("t2", "exercise_bank", "Compute 3 + 4")]
    val = [chat("v1", "exercise_bank", "Compute 5 + 6")]
    problems = check_sft_splits(train, val)
    assert problems["placeholder_grading"] == ["t1"]
    assert problems["val_questions_seen_in_train"] == ["v1"]

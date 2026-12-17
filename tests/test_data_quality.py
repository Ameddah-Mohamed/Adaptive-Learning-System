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
    check_grading_rubrics,
    check_sft_splits,
    load_jsonl,
    run_all,
)
from src.data_processing.clean_exercise_bank import (
    balance_calculation_options,
    clean_bank,
    clean_answer_text,
    fix_bpe_first_merge,
    fix_pp_attachment_catalan,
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


def test_phase2_bank_fixes():
    bank = {r["id"]: r for r in load_jsonl(SFT_DIR / "exercise_bank.jsonl")}
    q7 = bank["EX-FIN24-Q07"]
    assert q7["options"]["A"] == r"\w+|\'\w+" and q7["correct_answer"] == "A"
    assert not any(r.get("needs_review") for r in bank.values())
    # n PPs after "V NP" give C_(n+1) parse trees: 2, 5, 14, 42, 132, 429.
    for n, trees in enumerate([2, 5, 14, 42, 132, 429], start=1):
        item = bank[f"EX-AMB-CAT-{n:02d}"]
        assert item["options"][item["correct_answer"]] == str(trees)
    for item_id in ("EX-MET-03", "EX-MET-05", "EX-CKY-CELLS-02", "EX-PPMI-06", "EX-PE-01"):
        options = bank[item_id]["options"]
        assert len(set(options.values())) == 4, item_id


def test_rubrics_have_exercises_and_consistent_scores():
    rubrics = load_jsonl(SFT_DIR / "grading_rubrics.jsonl")
    assert all(r.get("exercise") and r.get("sample_submissions") for r in rubrics)
    drafted = [s for r in rubrics for s in r["sample_submissions"] if "criterion_scores" in s]
    assert drafted
    for s in drafted:
        assert sum(s["criterion_scores"].values()) == pytest.approx(s["score"])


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


def test_repeated_option_values_are_flagged_and_cleared_once_fixed():
    rows = [_calc("EX-DUP", ["2", "2", "4", "4"])]
    flag_needs_review(rows)
    assert "same value" in rows[0]["needs_review"]
    rows[0]["options"] = dict(zip("ABCD", ["2", "3", "4", "5"]))
    flag_needs_review(rows)
    assert "needs_review" not in rows[0]


def test_catalan_fix_is_correct_and_stable():
    rows = [_calc(f"EX-AMB-CAT-{n:02d}", [str(n), "x", "y", "z"]) for n in (1, 3)]
    fix_pp_attachment_catalan(rows)
    balance_calculation_options(rows)
    assert [r["options"][r["correct_answer"]] for r in rows] == ["2", "14"]
    assert all(len(set(r["options"].values())) == 4 for r in rows)
    again = copy.deepcopy(rows)
    fix_pp_attachment_catalan(again)
    balance_calculation_options(again)
    assert again == rows


def _bpe(item_id, corpus):
    return {"id": item_id, "type": "calculation", "correct_answer": "D", "explanation": "old",
            "question": f"Given the initial segmented corpus with word frequencies: {corpus}. Which pair?",
            "options": {"A": "('a', '</w>')", "B": "x", "C": "y", "D": "z"}}


def test_bpe_fix_counts_character_pairs_and_handles_ties():
    rows = [_bpe("EX-BPE-01", "{'low </w>': 5, 'lowest </w>': 2, 'newer </w>': 6, 'wider </w>': 3, 'new </w>': 2}"),
            _bpe("EX-BPE-08", "{'test </w>': 9, 'testing </w>': 7, 'tester </w>': 3, 'text </w>': 5}")]
    fix_bpe_first_merge(rows)
    balance_calculation_options(rows)
    answers = [r["options"][r["correct_answer"]] for r in rows]
    # 01: tie at 9 (newer 6 + wider 3); 08: 'tester' holds ('t','e') twice, 9 + 7 + 2*3 + 5 = 27.
    assert answers == ["('e', 'r') and ('r', '</w>')", "('t', 'e')"]
    assert "= 27" in rows[1]["explanation"]
    assert "('newer', '</w>')" in rows[0]["options"].values()  # the old whole-word answer is a distractor
    assert all(len(set(r["options"].values())) == 4 for r in rows)
    again = copy.deepcopy(rows)
    fix_bpe_first_merge(again)
    balance_calculation_options(again)
    assert again == rows


def test_committed_bpe_items_use_characters():
    bpe = [r for r in load_bank() if r["id"].startswith("EX-BPE-")]
    assert len(bpe) == 8
    for r in bpe:
        assert "'l o w </w>'" in r["question"] or "single characters" in r["question"]
        assert r["options"][r["correct_answer"]].startswith("('") and len(r["options"][r["correct_answer"]].split("'")[1]) == 1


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


def test_pending_samples_wait_for_review():
    rubric = {"id": "R3", "topic": "t", "exercise": "Compute X.", "max_score": 2,
              "criteria": [{"name": "Step", "points": 2, "description": "d"}],
              "sample_submissions": [{"text": "a", "score": 2, "feedback": "ok", "review": "pending"},
                                     {"text": "b", "score": 0, "feedback": "no", "review": "approved"}]}
    examples, _ = format_records("grading_rubrics", rubric)
    assert [e["messages"][1]["content"].endswith("b") for e in examples] == [True]
    rubric["sample_submissions"][1]["review"] = "pending"
    assert format_records("grading_rubrics", rubric) == ([], "2 graded samples awaiting human review")


def test_rubric_check_catches_scores_that_do_not_add_up():
    rubric = {"id": "R4", "max_score": 3, "exercise": "e",
              "criteria": [{"name": "A", "points": 1}, {"name": "B", "points": 2}],
              "sample_submissions": [{"student_id": "s", "score": 3, "criterion_scores": {"A": 1, "B": 1}}]}
    problems = check_grading_rubrics([rubric])["sample_scores_inconsistent"]
    assert problems and "add up to 2" in problems[0]


def test_exercise_answer_names_the_value():
    item = {"id": "E1", "topic": "t", "question": "P(+)?", "options": {"A": "1/3", "B": "2/3"},
            "correct_answer": "B", "explanation": "two of three"}
    (example,), _ = format_records("exercise_bank", item)
    assert "**Correct Answer:** B (2/3)" in example["messages"][2]["content"]


def test_exercise_answer_comes_after_the_explanation():
    item = {"id": "E1", "topic": "t", "question": "P(+)?", "options": {"A": "1/3", "B": "2/3"},
            "correct_answer": "B", "explanation": "two of three"}
    (example,), _ = format_records("exercise_bank", item)
    answer = example["messages"][2]["content"]
    assert answer.startswith("**Step-by-Step Explanation:**\ntwo of three")
    assert answer.endswith("**Correct Answer:** B (2/3)")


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

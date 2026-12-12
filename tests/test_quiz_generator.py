"""Tests for the adaptive quiz generator (src/models/quiz_generator.py)."""

import json
import re
from pathlib import Path

import pytest

from src.models.quiz_generator import QuizGenerator, reset_history

ROOT = Path(__file__).resolve().parents[1]
OPTS = {"A": "one", "B": "two", "C": "three", "D": "four"}


def _item(i, topic="Perplexity", difficulty="intermediate", type_="calculation", **extra):
    return {"id": f"EX-T-{i:02d}", "topic": topic, "difficulty": difficulty, "type": type_,
            "question": f"Question number {i} about {topic}?", "options": dict(OPTS),
            "correct_answer": "B", "points": 1.0, "explanation": "because", **extra}


def _write(path, rows):
    path.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    return path


@pytest.fixture(autouse=True)
def _clean_history():
    reset_history()
    yield
    reset_history()


@pytest.fixture
def rubrics(tmp_path):
    rows = [{
        "id": "RUB-CODE", "topic": "Scaled dot-product attention implementation",
        "exercise": "Implement scaled_dot_product_attention(q, k, v) in PyTorch, computing softmax(QK^T / sqrt(d_k)) V for self-attention.",
        "criteria": [{"name": "Scaling", "points": 2.0, "description": "divides by sqrt(d_k)"},
                     {"name": "Softmax", "points": 3.0, "description": "softmax over the last axis"}],
        "max_score": 5.0,
        "sample_submissions": [{"text": "pending reference", "score": 5.0, "review": "pending"},
                               {"text": "approved reference", "score": 5.0, "review": "approved"}],
    }, {"id": "RUB-OLD", "exercise": "Short title only", "marking_grid": [], "sample_submissions": []}]
    return _write(tmp_path / "rubrics.jsonl", rows)


def make(tmp_path, rows, rubrics_path=None, **kw):
    bank = _write(tmp_path / f"bank_{len(list(tmp_path.iterdir()))}.jsonl", rows)
    return QuizGenerator(use_llm=kw.pop("use_llm", False), bank_path=bank,
                         rubrics_path=rubrics_path or tmp_path / "none.jsonl", seed=0, **kw)


# ------------------------------------------------------------------ selection

def test_needs_review_items_are_never_served(tmp_path):
    g = make(tmp_path, [_item(1, needs_review="broken options"), _item(2)])
    assert {g.generate_exercise(chapter=3)["id"] for _ in range(20)} == {"EX-T-02"}


def test_chapter_comes_from_topic_text(tmp_path):
    g = make(tmp_path, [_item(1, topic="Perplexity"), _item(2, topic="Naive Bayes classifier")])
    assert g.generate_exercise(topic="Naive Bayes with Laplace Smoothing")["id"] == "EX-T-02"
    assert g.generate_exercise(topic="Language Modeling and Perplexity")["chapter"] == 3


def test_nearest_difficulty_and_real_level_reported(tmp_path):
    g = make(tmp_path, [_item(1, difficulty="intermediate"), _item(2, difficulty="advanced")])
    r = g.generate_exercise(chapter=3, difficulty="beginner")
    assert (r["id"], r["difficulty"], r["requested_difficulty"]) == ("EX-T-01", "intermediate", "beginner")
    assert g.generate_exercise(chapter=3, difficulty="advanced")["id"] == "EX-T-02"


def test_format_preference(tmp_path):
    g = make(tmp_path, [_item(1, type_="mcq"), _item(2, type_="calculation")])
    assert g.generate_exercise(chapter=3, question_type="mcq")["id"] == "EX-T-01"
    assert g.generate_exercise(chapter=3, question_type="calculation")["id"] == "EX-T-02"


def test_no_repeat_until_every_fitting_question_was_shown(tmp_path):
    g = make(tmp_path, [_item(i, type_="mcq" if i < 3 else "calculation") for i in range(8)])
    ids = [g.generate_exercise(chapter=3, student_id="s1")["id"] for _ in range(8)]
    assert len(set(ids)) == 8
    # another student starts fresh
    assert g.generate_exercise(chapter=3, student_id="s2")["id"] in {"EX-T-00", "EX-T-01", "EX-T-02"}


def test_number_swapped_variants_count_as_one_template(tmp_path):
    rows = [dict(_item(i), question=f"Compute PP for count {i}.") for i in range(3)] + [_item(9)]
    g = make(tmp_path, rows)
    first_two = [g.generate_exercise(chapter=3, student_id="s")["id"] for _ in range(2)]
    assert "EX-T-09" in first_two          # the other template comes before a second variant


def test_exclude_ids(tmp_path):
    g = make(tmp_path, [_item(1), _item(2)])
    assert g.generate_exercise(chapter=3, exclude_ids=["EX-T-01"])["id"] == "EX-T-02"


def test_nothing_available_raises_without_llm(tmp_path):
    g = make(tmp_path, [_item(1)])
    with pytest.raises(LookupError):
        g.generate_exercise(chapter=19)


# ------------------------------------------------------------------ result shape

def test_result_shape_matches_frontend_and_submit_route(tmp_path):
    r = make(tmp_path, [_item(1)]).generate_exercise(chapter=3)
    ex = r["exercise"]
    assert {"topic", "difficulty", "question", "options", "solution", "marking_rubric",
            "total_points", "explanation"} <= ex.keys()
    assert {"id", "chapter", "topic", "difficulty", "question_type", "correct_answer", "points"} <= r.keys()
    assert r["verified"] is True and r["source"] == "exercise_bank"
    # QuizView's getCorrectOption reads the letter from "Correct answer: X"
    assert re.match(r"Correct answer: B\b", ex["solution"])
    assert "_template" not in r


def test_open_formats_use_rubric_exercises(tmp_path, rubrics):
    g = make(tmp_path, [_item(1, topic="Self-attention")], rubrics_path=rubrics)
    r = g.generate_exercise(topic="Self-Attention and Multi-Head Attention", question_type="coding")
    assert r["id"] == "RUB-CODE" and r["exercise"]["options"] is None
    assert r["exercise"]["solution"] == "approved reference"      # pending samples are not references
    assert r["exercise"]["total_points"] == 5.0
    assert [c["points"] for c in r["exercise"]["marking_rubric"]] == [2.0, 3.0]
    assert len(g.rubrics) == 1                                     # title-only rubric skipped


def test_open_format_falls_back_to_bank_and_says_so(tmp_path, rubrics):
    g = make(tmp_path, [_item(1)], rubrics_path=rubrics)
    r = g.generate_exercise(chapter=3, question_type="derivation")
    assert r["id"] == "EX-T-01" and r["question_type"] == "calculation"


def test_generate_quiz_spreads_chapters_without_duplicates(tmp_path):
    rows = [_item(i) for i in range(4)] + [_item(10 + i, topic="Naive Bayes") for i in range(4)]
    quiz = make(tmp_path, rows).generate_quiz(n=6, chapters=[3, 4])
    assert [q["chapter"] for q in quiz] == [3, 4, 3, 4, 3, 4]
    assert len({q["id"] for q in quiz}) == 6


# ------------------------------------------------------------------ LLM fallback

class _FakeClient:
    def __init__(self, replies):
        self.replies, self.calls = list(replies), 0

    def chat(self, **kwargs):
        self.calls += 1
        return {"message": {"content": self.replies.pop(0)}}


GOOD = json.dumps({"question": "Which smoothing adds one to every count?",
                   "options": {"A": "Kneser-Ney", "B": "Laplace", "C": "Good-Turing", "D": "Backoff"},
                   "solution": "B", "total_points": 1, "explanation": "Add-one is Laplace."})


def test_llm_used_when_bank_is_empty_and_marked_unverified(tmp_path):
    g = make(tmp_path, [_item(1)], use_llm=True)
    g._llm = _FakeClient(["not json at all", GOOD])          # first reply rejected, second accepted
    r = g.generate_exercise(chapter=19, question_type="mcq")
    assert g._llm.calls == 2
    assert r["verified"] is False and r["source"].startswith("llm:")
    assert r["correct_answer"] == "B" and r["id"].startswith("GEN-19-")


def test_llm_used_only_after_bank_is_exhausted(tmp_path):
    g = make(tmp_path, [_item(1)], use_llm=True)
    g._llm = _FakeClient([GOOD])
    assert g.generate_exercise(chapter=3, student_id="s")["id"] == "EX-T-01"
    assert g._llm.calls == 0
    assert g.generate_exercise(chapter=3, student_id="s")["verified"] is False


def test_llm_unavailable_falls_back_to_repeat(tmp_path):
    class Down:
        def chat(self, **kw):
            raise ConnectionError("ollama not running")
    g = make(tmp_path, [_item(1)], use_llm=True)
    g._llm = Down()
    g.generate_exercise(chapter=3, student_id="s")
    assert g.generate_exercise(chapter=3, student_id="s")["id"] == "EX-T-01"


# ------------------------------------------------------------------ output validation

@pytest.mark.parametrize("raw", [
    GOOD,
    f"```json\n{GOOD}\n```",
    f"<think>let me think {{ }}</think>Here you go: {GOOD} Hope it helps.",
    GOOD.replace('"solution": "B"', '"solution": "Correct answer: B. Laplace"'),
])
def test_validate_exercise_accepts_common_wrappings(raw):
    ex = QuizGenerator(use_llm=False)._validate_exercise(raw, "Smoothing", "beginner")
    assert ex["solution"] == "B" and ex["topic"] == "Smoothing" and ex["difficulty"] == "beginner"
    assert ex["marking_rubric"]


@pytest.mark.parametrize("bad", [
    GOOD.replace('"Backoff"', '"Laplace"'),                     # duplicate options
    GOOD.replace('"solution": "B"', '"solution": "E"'),          # no such option
    GOOD.replace('"D": "Backoff"', '"E": "Backoff"'),            # wrong keys
    json.dumps({"question": "Derive the gradient of the loss.", "options": None, "solution": "..."}),
    "{broken",
])
def test_validate_exercise_rejects_bad_mcqs(bad):
    with pytest.raises(ValueError):
        QuizGenerator(use_llm=False)._validate_exercise(bad, "t", "intermediate", "mcq")


# ------------------------------------------------------------------ real data

def test_every_frontend_topic_gets_a_verified_exercise():
    topics = re.findall(r"practiceTopic:\s*'([^']+)'",
                        (ROOT / "frontend/src/lib/curriculum.ts").read_text(encoding="utf-8"))
    assert topics
    g = QuizGenerator(use_llm=False, seed=0)
    for topic in topics:
        for fmt in ("mcq", "calculation", "derivation", "coding"):
            r = g.generate_exercise(topic=topic, question_type=fmt, difficulty="beginner")
            assert r["verified"] and r["exercise"]["question"], (topic, fmt)
            if r["exercise"]["options"]:
                assert r["correct_answer"] in r["exercise"]["options"]

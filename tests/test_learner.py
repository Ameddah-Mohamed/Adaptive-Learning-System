"""
Tests for the learner model: BKT maths, SQLite persistence, the prerequisite
graph, recommendations and the diagnostic profile.

The API tests at the bottom need FastAPI and are skipped without it.
"""

import json
from pathlib import Path

import pytest

from src.learner import bkt
from src.learner.curriculum import (
    CHAPTERS,
    CODING_TASK_CHAPTER,
    PREREQUISITES,
    all_prerequisites,
    resolve_chapter,
    topological_order,
)
from src.learner.db import LearningDatabase
from src.learner.mastery import LearnerEngine

EXERCISE_BANK = Path(__file__).resolve().parents[1] / "data" / "sft" / "exercise_bank.jsonl"


@pytest.fixture
def mem_db():
    return LearningDatabase(":memory:")


@pytest.fixture
def engine(mem_db):
    return LearnerEngine(mem_db)


def answer(engine, student, chapter, correct, difficulty="intermediate", times=1):
    for _ in range(times):
        engine.update_from_quiz_attempt(student, CHAPTERS[chapter], correct,
                                        chapter=chapter, difficulty=difficulty)


# ------------------------------------------------------------------ BKT maths

def test_bkt_correct_raises_wrong_lowers():
    params = bkt.params_for("intermediate")
    p = 0.5
    assert bkt.update(p, 1.0, params) > p
    assert bkt.update(p, 0.0, params) < p


def test_bkt_matches_hand_computation():
    # P(L)=0.25, S=0.1, G=0.2, T=0.1, correct answer:
    # posterior = 0.225 / (0.225 + 0.15) = 0.6; after learning 0.6 + 0.4*0.1 = 0.64
    assert bkt.update(0.25, 1.0, bkt.params_for("intermediate")) == pytest.approx(0.64)
    # wrong answer: posterior = 0.025 / (0.025 + 0.6) = 0.04; after learning 0.136
    assert bkt.update(0.25, 0.0, bkt.params_for("intermediate")) == pytest.approx(0.136)


def test_bkt_partial_credit_lies_between():
    params = bkt.params_for("intermediate")
    lo, mid, hi = (bkt.update(0.4, c, params) for c in (0.0, 0.5, 1.0))
    assert lo < mid < hi


def test_bkt_hard_items_are_stronger_evidence():
    p = 0.4
    assert bkt.update(p, 1.0, bkt.params_for("advanced")) > bkt.update(p, 1.0, bkt.params_for("beginner"))
    assert bkt.update(p, 0.0, bkt.params_for("beginner")) < bkt.update(p, 0.0, bkt.params_for("advanced"))


def test_bkt_stays_in_bounds():
    params = bkt.params_for("advanced")
    p = 0.5
    for _ in range(200):
        p = bkt.update(p, 1.0, params)
    assert bkt.P_MIN <= p <= bkt.P_MAX
    for _ in range(200):
        p = bkt.update(p, 0.0, params)
    assert bkt.P_MIN <= p <= bkt.P_MAX
    # out-of-range credit is clipped, not an error
    assert bkt.P_MIN <= bkt.update(0.5, 7.0, params) <= bkt.P_MAX


def test_difficulty_follows_mastery():
    assert bkt.difficulty_for(0.1) == "beginner"
    assert bkt.difficulty_for(0.5) == "intermediate"
    assert bkt.difficulty_for(0.9) == "advanced"


# ------------------------------------------------------------- curriculum

def test_graph_is_acyclic_and_closed():
    order = topological_order()
    assert sorted(order) == sorted(CHAPTERS)
    pos = {ch: i for i, ch in enumerate(order)}
    for ch, pres in PREREQUISITES.items():
        assert ch in CHAPTERS
        for pre in pres:
            assert pre in CHAPTERS
            assert pos[pre] < pos[ch]


def test_transitive_prerequisites():
    assert all_prerequisites(1) == []
    assert all_prerequisites(9) == [1, 2, 3, 4, 5, 6, 7, 8]


@pytest.mark.parametrize("topic,chapter", [
    ("Edit Distance: Parsing to Passing", 2),
    ("Word2Vec Skip-Gram Negative Sampling Objective", 6),
    ("Nucleus (Top-p) Sampling Cutoff", 10),
    ("BERT Token Classification for NER", 11),
    ("Named Entity Recognition Binary Metric", 4),
    ("Macro-Averaged Precision", 4),
    ("Attention Mechanism in Seq2Seq", 8),
    ("Transformer Position-wise Feedforward Network Parameters", 9),
    ("Naive Bayes Laplace Smoothing", 4),
    ("Laplace Add-1 Smoothing on Bigram", 3),
    ("BM25 Document Scoring Calculation", 14),
    ("Dependency Parsing Evaluation (UAS & LAS)", 19),
    ("The Transformer", 9),
    ("Compute the perplexity of the bigram model, the exponential of the cross-entropy", 3),
    ("Train a logistic regression classifier with cross-entropy loss", 5),
    ("Given the CFG below, fill the CKY table", 18),
    ("Distributed Deep Learning & Ring-AllReduce", None),
    ("something unrelated", None),
])
def test_resolve_chapter_from_topic(topic, chapter):
    assert resolve_chapter(topic) == chapter


def test_explicit_chapter_wins_and_unknown_is_ignored():
    assert resolve_chapter("Byte-Pair Encoding", chapter=9) == 9
    assert resolve_chapter("Byte-Pair Encoding", chapter=99) == 2
    assert resolve_chapter(None, chapter="3") == 3


def test_every_exercise_bank_topic_resolves():
    topics = {json.loads(line)["topic"] for line in EXERCISE_BANK.open(encoding="utf-8")}
    unresolved = {t for t in topics if resolve_chapter(t) is None}
    assert unresolved == {"Distributed Deep Learning & Ring-AllReduce"}


def test_coding_tasks_map_to_chapters():
    assert all(ch in CHAPTERS for ch in CODING_TASK_CHAPTER.values())


# ---------------------------------------------------------------- database

def test_new_student_starts_at_prior(mem_db):
    states = mem_db.get_knowledge_states("new")
    assert set(states) == set(CHAPTERS)
    assert all(s["p_known"] == bkt.P_INIT and s["attempts"] == 0 for s in states.values())
    assert len(mem_db.get_all_mastery("new")) == len(CHAPTERS)


def test_mastery_persists_across_instances(tmp_path):
    path = tmp_path / "learn.db"
    LearnerEngine(str(path)).update_from_quiz_attempt("s", "Language Modeling", True, chapter=3)
    reopened = LearnerEngine(str(path))
    assert reopened.db.get_chapter_mastery("s", 3) == pytest.approx(0.64)
    assert reopened.db.get_knowledge_states("s")[3]["attempts"] == 1


def test_chat_history_returns_latest_messages_in_order(mem_db):
    for i in range(5):
        mem_db.add_chat_message("sess", "s", "user", f"m{i}")
    assert [m["content"] for m in mem_db.get_chat_history("sess", limit=3)] == ["m2", "m3", "m4"]


def test_events_are_recorded_newest_first(engine):
    engine.update_from_quiz_attempt("s", "Language Modeling", True, chapter=3)
    engine.db.record_learning_event("s", "tutor", {"question": "q", "chapter": 9})
    events = engine.db.get_recent_events("s")
    assert [e["kind"] for e in events] == ["tutor", "quiz"]
    assert events[1]["chapter"] == 3
    assert events[1]["details"]["new_mastery"] == pytest.approx(0.64)
    assert isinstance(events[0]["timestamp"], int)


def test_reset_clears_student(engine):
    answer(engine, "s", 1, True)
    engine.db.reset_student_data("s")
    assert engine.db.get_chapter_mastery("s", 1) == bkt.P_INIT
    assert engine.db.get_recent_events("s") == []


def test_starter_topic_helpers(mem_db):
    mem_db.update_topic_mastery("s", "Logistic Regression", 0.8)
    assert mem_db.get_topic_mastery("s", "Logistic Regression") == 0.8
    assert mem_db.get_all_mastery("s")["Logistic Regression"] == 0.8


# ----------------------------------------------------------------- updates

def test_quiz_update(engine):
    res = engine.update_from_quiz_attempt("s", "Perplexity Calculation", True, difficulty="intermediate")
    assert res["tracked"] and res["chapter"] == 3
    assert res["prior_mastery"] == bkt.P_INIT
    assert res["new_mastery"] > res["prior_mastery"]
    res = engine.update_from_quiz_attempt("s", "Perplexity Calculation", False)
    assert res["new_mastery"] < res["prior_mastery"]


def test_quiz_partial_points(engine):
    full = engine.update_from_quiz_attempt("a", "Language Modeling", True, chapter=3, score=2, max_score=2)
    half = engine.update_from_quiz_attempt("b", "Language Modeling", False, chapter=3, score=1, max_score=2)
    none = engine.update_from_quiz_attempt("c", "Language Modeling", False, chapter=3, score=0, max_score=2)
    assert none["new_mastery"] < half["new_mastery"] < full["new_mastery"]


def test_untracked_topic_is_logged_only(engine):
    res = engine.update_from_quiz_attempt("s", "Ring-AllReduce bandwidth", True)
    assert res["tracked"] is False and res["new_mastery"] is None
    assert engine.db.get_recent_events("s")[0]["details"]["tracked"] is False


def test_code_run_update(engine):
    res = engine.update_from_code_run("s", task_id="task_01_bpe", passed_tests=2, total_tests=2, is_success=True)
    assert res["chapter"] == 2 and res["task"] == "task_01_bpe"
    assert res["new_mastery"] > bkt.P_INIT
    partial = engine.update_from_code_run("t", task_id="task_02_attention", passed_tests=1, total_tests=3)
    assert partial["chapter"] == 9 and partial["credit"] == pytest.approx(1 / 3, abs=1e-3)


def test_code_run_without_tests_does_not_move_mastery(engine):
    res = engine.update_from_code_run("s", task_id="task_03_perplexity", passed_tests=0, total_tests=0)
    assert res["tracked"] is False
    assert engine.db.get_chapter_mastery("s", 3) == bkt.P_INIT
    assert engine.db.count_events("s") == {"code": 1}


@pytest.mark.parametrize("error_type", ["SecurityViolation", "SyntaxError", "Timeout"])
def test_blocked_or_broken_code_is_not_evidence(engine, error_type):
    # The sandbox reports these as 0 passed out of the full total.
    res = engine.update_from_code_run("s", task_id="task_01_bpe", passed_tests=0, total_tests=2,
                                      is_success=False, error_type=error_type)
    assert res["tracked"] is False
    assert engine.db.get_chapter_mastery("s", 2) == bkt.P_INIT


def test_failing_tests_still_count(engine):
    res = engine.update_from_code_run("s", task_id="task_01_bpe", passed_tests=0, total_tests=2,
                                      error_type="AssertionError")
    assert res["tracked"] is True and res["new_mastery"] < bkt.P_INIT


def test_grading_update_uses_backend_kwargs(engine):
    # Same keyword arguments as backend/app/api/evaluator.py sends.
    res = engine.update_from_grading_result(
        "s", problem_statement="Explain smoothing.", earned_score=9.0, total_score=10.0,
        chapter=3, topic=None,
    )
    assert res["chapter"] == 3 and res["credit"] == pytest.approx(0.9)
    by_pct = engine.update_from_grading_result("t", percentage=45, topic="Logistic Regression")
    assert by_pct["chapter"] == 5 and by_pct["credit"] == pytest.approx(0.45)
    from_text = engine.update_from_grading_result(
        "u", earned_score=1, total_score=4, problem_statement="Compute the BM25 score of document d1")
    assert from_text["chapter"] == 14


# --------------------------------------------------------- recommendation

def test_new_student_starts_at_chapter_one(engine):
    rec = engine.recommend_next_practice("new")
    assert rec["chapter"] == 1
    assert rec["recommended_difficulty"] == "beginner"
    assert rec["prerequisites"] == []
    assert "no prerequisites" in rec["reason"]


def test_mastering_prerequisite_unlocks_next(engine):
    answer(engine, "s", 1, True, times=2)
    rec = engine.recommend_next_practice("s")
    assert rec["chapter"] == 2
    assert rec["prerequisites"][0]["chapter"] == 1
    assert "Ch 1" in rec["reason"]


def test_never_recommends_a_locked_chapter(engine):
    # Strong evidence on chapter 9 alone does not unlock chapter 10,
    # and chapter 9 itself stays locked behind chapter 8.
    answer(engine, "s", 9, True, difficulty="advanced", times=5)
    rec = engine.recommend_next_practice("s")
    assert rec["chapter"] == 1
    profile = engine.get_diagnostic_profile("s")
    status = {b["chapter"]: b["status"] for b in profile["chapter_breakdown"]}
    assert status[9] == "mastered"
    assert status[8] == "locked"


def test_recommendation_respects_prerequisites_along_the_path(engine):
    student = "walker"
    seen = []
    for _ in range(len(CHAPTERS) * 4):
        rec = engine.recommend_next_practice(student)
        ch = rec["chapter"]
        states = engine.db.get_knowledge_states(student)
        assert all(states[pre]["p_known"] >= bkt.UNLOCK for pre in PREREQUISITES[ch])
        seen.append(ch)
        answer(engine, student, ch, True, difficulty=rec["recommended_difficulty"])
    assert set(seen) == set(CHAPTERS)


def test_recommends_weakest_unlocked_chapter(engine):
    answer(engine, "s", 1, True, times=4)   # 1 mastered
    answer(engine, "s", 2, True, times=2)   # 2 >= unlock -> 3 and 18 unlocked
    answer(engine, "s", 3, True)            # 3 is now above 18
    rec = engine.recommend_next_practice("s")
    assert rec["chapter"] == 18
    assert {a["chapter"] for a in rec["alternatives"]} <= {2, 3}


def test_all_mastered_switches_to_review(engine):
    for ch in topological_order():
        answer(engine, "s", ch, True, difficulty="advanced", times=4)
    rec = engine.recommend_next_practice("s")
    assert rec["recommended_difficulty"] == "advanced"
    assert "Review" in rec["reason"]


# ----------------------------------------------------------------- profile

def test_diagnostic_profile(engine):
    answer(engine, "s", 1, True, times=3)
    answer(engine, "s", 2, False, times=2)
    engine.update_from_code_run("s", "task_03_perplexity", 2, 2, True)
    engine.db.record_learning_event("s", "tutor", {"question": "q"})

    p = engine.get_diagnostic_profile("s")
    assert len(p["chapter_breakdown"]) == len(CHAPTERS) == p["chapters_total"]
    assert 0 < p["overall_mastery_pct"] < 100
    assert p["activity_counts"] == {"quizzes_taken": 5, "code_runs": 1, "gradings": 0, "tutor_questions": 1}
    assert p["chapters_practised"] == 3
    assert p["strengths"][0]["chapter"] == 1
    assert p["focus_areas"][0]["chapter"] == 2
    assert p["recommendation"] == p["next_practice"]["topic"]
    status = {b["chapter"]: b["status"] for b in p["chapter_breakdown"]}
    assert status[1] == "mastered" and status[2] == "in_progress" and status[19] == "locked"


# ------------------------------------------------------- API (needs FastAPI)

@pytest.fixture
def api(tmp_path, monkeypatch):
    pytest.importorskip("fastapi")
    pytest.importorskip("httpx")
    from fastapi.testclient import TestClient
    from backend.app.main import app
    from backend.app.api import learner as learner_api, quiz as quiz_api

    engine = LearnerEngine(str(tmp_path / "api.db"))
    monkeypatch.setattr(learner_api, "engine", engine)
    monkeypatch.setattr(quiz_api, "engine", engine)
    return TestClient(app)


def test_api_profile_and_recommendations(api):
    profile = api.get("/api/learner/profile?student_id=api_s").json()
    assert len(profile["chapter_breakdown"]) == len(CHAPTERS)
    rec = api.get("/api/learner/recommendations?student_id=api_s").json()
    assert rec["chapter"] == 1 and "reason" in rec


def test_api_quiz_submit_updates_mastery(api):
    res = api.post("/api/quiz/submit", json={
        "chapter": 3, "topic": "Language Modeling", "difficulty": "intermediate",
        "selected_answer": "B", "correct_answer": "B", "points": 1.0, "student_id": "api_q",
    })
    assert res.status_code == 200
    body = res.json()
    assert body["mastery_update"]["new_mastery"] > bkt.P_INIT
    assert "next_recommendation" in body
    events = api.get("/api/learner/events?student_id=api_q").json()
    assert events[0]["kind"] == "quiz"

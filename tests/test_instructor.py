"""
Tests for Instructor Authentication, Class Overview Dashboard, Safety Alerts, and Quiz Bank Upload.
"""

import json
import pytest
from fastapi.testclient import TestClient

from backend.app.main import app
from backend.app.api import instructor as instructor_api
from src.learner.mastery import LearnerEngine
from src.models.quiz_generator import QuizGenerator


@pytest.fixture
def instructor_env(tmp_path, monkeypatch):
    db_path = tmp_path / "instructor_test.db"
    bank_path = tmp_path / "exercise_bank.jsonl"
    rubrics_path = tmp_path / "grading_rubrics.jsonl"
    bank_path.write_text("", encoding="utf-8")
    rubrics_path.write_text("", encoding="utf-8")

    test_engine = LearnerEngine(str(db_path))
    monkeypatch.setattr(instructor_api, "engine", test_engine)
    monkeypatch.setattr(instructor_api, "EXERCISE_BANK_PATH", bank_path)
    monkeypatch.setattr(instructor_api, "RUBRICS_PATH", rubrics_path)

    client = TestClient(app)
    return {
        "client": client,
        "engine": test_engine,
        "bank_path": bank_path,
        "rubrics_path": rubrics_path,
    }


def _login(client: TestClient, access_code: str = "ensia-nlp-instructor") -> str:
    res = client.post("/api/instructor/login", json={
        "access_code": access_code,
        "instructor_name": "Prof. Test",
    })
    assert res.status_code == 200
    body = res.json()
    assert body["authenticated"] is True
    assert body["instructor_name"] == "Prof. Test"
    return body["token"]


def test_instructor_auth_guard(instructor_env):
    client = instructor_env["client"]
    assert client.get("/api/instructor/overview").status_code == 401
    assert client.get("/api/instructor/questions").status_code == 401
    assert client.get("/api/instructor/verify").status_code == 401

    bad = client.post("/api/instructor/login", json={"access_code": "wrong-code"})
    assert bad.status_code == 401

    token = _login(client)
    verify = client.get("/api/instructor/verify", headers={"X-Instructor-Token": token})
    assert verify.status_code == 200
    assert verify.json()["authenticated"] is True


def test_instructor_overview_aggregates_mastery_and_alerts(instructor_env):
    client = instructor_env["client"]
    engine: LearnerEngine = instructor_env["engine"]

    # Seed student activity across quiz, code (including SecurityViolation), and grading
    engine.update_from_quiz_attempt("s1", "Language Modeling", is_correct=True, chapter=3, difficulty="intermediate")
    engine.update_from_quiz_attempt("s2", "Language Modeling", is_correct=False, chapter=3, difficulty="intermediate")
    engine.update_from_code_run("s2", task_id="task_01_bpe", passed_tests=0, total_tests=2, is_success=False, error_type="SecurityViolation")
    engine.update_from_grading_result("s1", problem_statement="Attention scaling", earned_score=1.5, total_score=2.0, chapter=9)

    token = _login(client)
    res = client.get("/api/instructor/overview", headers={"X-Instructor-Token": token})
    assert res.status_code == 200
    data = res.json()

    assert data["summary"]["total_students"] == 2
    assert data["summary"]["total_submissions"] == 4
    assert data["summary"]["intrusion_alerts_count"] == 1
    assert len(data["chapter_mastery"]) >= 12
    ch3 = next(c for c in data["chapter_mastery"] if c["chapter"] == 3)
    assert ch3["students_practised"] == 2
    assert ch3["total_attempts"] == 2
    assert data["intrusion_alerts"][0]["student_id"] == "s2"
    assert data["intrusion_alerts"][0]["error_type"] == "SecurityViolation"


def test_instructor_upload_mcq_and_rubric_updates_quiz_bank(instructor_env):
    client = instructor_env["client"]
    token = _login(client)
    headers = {"X-Instructor-Token": token}

    # Upload an MCQ question
    mcq_res = client.post("/api/instructor/questions", headers=headers, json={
        "question_type": "mcq",
        "topic": "The Transformer",
        "chapter": 9,
        "difficulty": "intermediate",
        "question": "Why do we scale dot products by 1/sqrt(d_k) in attention?",
        "options": {
            "A": "To prevent large dot products from saturating softmax gradients",
            "B": "To make queries and keys have different dimensions",
            "C": "To remove the need for positional encodings",
            "D": "To replace layer normalization",
        },
        "correct_answer": "A",
        "points": 1.0,
        "explanation": "Scaling keeps the variance of dot products at 1.",
    })
    assert mcq_res.status_code == 200
    mcq_body = mcq_res.json()
    assert mcq_body["target_file"] == "exercise_bank.jsonl"
    assert mcq_body["chapter"] == 9

    # Verify QuizGenerator serves the newly uploaded MCQ immediately
    gen = QuizGenerator(
        use_llm=False,
        bank_path=instructor_env["bank_path"],
        rubrics_path=instructor_env["rubrics_path"],
    )
    served = gen.generate_exercise(chapter=9, difficulty="intermediate", question_type="mcq")
    assert served["id"] == mcq_body["id"]
    assert served["correct_answer"] == "A"

    # Upload an open-ended derivation exercise with rubric criteria
    rubric_res = client.post("/api/instructor/questions", headers=headers, json={
        "question_type": "derivation",
        "topic": "Language Modeling",
        "chapter": 3,
        "difficulty": "advanced",
        "question": "Derive the relationship between cross-entropy H(p, q) and perplexity PP for a sequence of N tokens, and show why minimizing NLL minimizes perplexity.",
        "criteria": [
            {"name": "Cross-entropy definition", "points": 2.0, "description": "States H = -(1/N) sum log P"},
            {"name": "Perplexity link", "points": 2.0, "description": "Shows PP = exp(H)"},
        ],
        "reference_answer": "PP = exp(-(1/N) sum ln P(w_i | context)) = exp(H).",
    })
    assert rubric_res.status_code == 200
    rubric_body = rubric_res.json()
    assert rubric_body["target_file"] == "grading_rubrics.jsonl"

    gen2 = QuizGenerator(
        use_llm=False,
        bank_path=instructor_env["bank_path"],
        rubrics_path=instructor_env["rubrics_path"],
    )
    served_open = gen2.generate_exercise(chapter=3, difficulty="advanced", question_type="derivation")
    assert served_open["id"] == rubric_body["id"]
    assert "PP = exp" in served_open["exercise"]["solution"]

    # List uploaded questions
    listed = client.get("/api/instructor/questions", headers=headers)
    assert listed.status_code == 200
    assert len(listed.json()["questions"]) == 2

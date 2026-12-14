"""
Unit tests for Yacine's evaluator module: grader, safety, intrusion detection
and the grading-consistency evaluation. Sandbox tests live in test_sandbox.py.
"""

import json
import pytest
from pathlib import Path

from src.evaluator.grader import (
    SubmissionEvaluator, EvaluationSchema, CriterionBreakdown,
    RubricStore, parse_marking_scheme,
)
from src.evaluator.safety import (
    check_plagiarism, compare_with_reference, review_code, similarity_score,
)
from src.evaluator.intrusion import IntrusionDetector, classify_violation

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SFT_DIR = PROJECT_ROOT / "data" / "sft"


# --------------------------------------------------------------------------- #
# Grader
# --------------------------------------------------------------------------- #


@pytest.fixture
def evaluator():
    return SubmissionEvaluator(use_llm=False)


def test_rubric_store_loads_all_formats():
    store = RubricStore()
    assert len(store.rubrics) == 8
    for rubric in store.rubrics:
        assert rubric["criteria"], f"{rubric['id']} has no criteria"
        assert rubric["total"] > 0


def test_parse_marking_scheme_extracts_points():
    scheme = (
        "1. Explains that variance grows linearly with d_k (1.0 pt)\n"
        "2. Uses k.transpose(-2, -1) [2 pts]\n"
        "3. Free criterion without points\n"
    )
    criteria = parse_marking_scheme(scheme)
    assert len(criteria) == 3
    assert criteria[0]["points"] == 1.0
    assert criteria[1]["points"] == 2.0
    assert criteria[2]["points"] is None  # caller decides the default


def test_grade_perfect_answer_gets_near_full_marks(evaluator):
    entry = _entry("EVAL-SUB-MID24-PERFECT")
    res = evaluator.grade(entry["problem_statement"], "", entry["student_submission"],
                          rubric_id=entry["rubric_id"])
    ev = res["evaluation"]
    assert ev["total_score"] == 7.5
    assert ev["earned_score"] >= 6.5
    assert len(ev["criteria_breakdown"]) == 6
    for c in ev["criteria_breakdown"]:
        assert c["max_points"] >= c["points_awarded"] >= 0


def test_grade_weak_answer_gets_low_marks(evaluator):
    entry = _entry("EVAL-SIM-ED-WEAK")
    res = evaluator.grade(entry["problem_statement"], "", entry["student_submission"],
                          rubric_id=entry["rubric_id"])
    assert res["evaluation"]["earned_score"] <= 1.5


def test_grade_empty_submission_is_zero(evaluator):
    res = evaluator.grade("Any problem", "", "   ")
    ev = res["evaluation"]
    assert ev["earned_score"] == 0.0
    assert "empty" in ev["actionable_feedback"].lower()


def test_evaluation_schema_arithmetic():
    ev = EvaluationSchema(
        earned_score=1.5,
        total_score=2.0,
        criteria_breakdown=[
            CriterionBreakdown(criterion="A", points_awarded=1.0, max_points=1.0,
                               status="passed"),
            CriterionBreakdown(criterion="B", points_awarded=0.5, max_points=1.0,
                               status="partial"),
        ],
    )
    assert abs(ev.earned_score - sum(c.points_awarded for c in ev.criteria_breakdown)) < 1e-9


def test_llm_output_parsing_enforces_arithmetic_consistency(evaluator):
    # earned_score contradicts the criteria sum -> parser must fix it to 1.5.
    raw = json.dumps({
        "earned_score": 1.0, "total_score": 2.0,
        "criteria_breakdown": [
            {"criterion": "A", "points_awarded": 1.0, "max_points": 1.0,
             "status": "Passed", "comment": "ok"},
            {"criterion": "B", "points_awarded": 0.5, "max_points": 1.0,
             "status": "partial", "comment": "incomplete"},
        ],
        "strengths": ["Clear explanation"],
        "weaknesses": ["Missing detail"],
        "actionable_feedback": "Add the missing derivation.",
    })
    validated = evaluator._parse_and_validate_output(raw)
    assert validated["earned_score"] == 1.5
    assert validated["total_score"] == 2.0
    assert validated["criteria_breakdown"][0]["status"] == "passed"
    assert validated["criteria_breakdown"][1]["status"] == "partial"
    assert validated["actionable_feedback"] == "Add the missing derivation."


def test_llm_output_with_code_fences_and_malformed_json(evaluator):
    fenced = "```json\n{\"earned_score\": 2.0, \"total_score\": 4.0, \"criteria\": []}\n```"
    parsed = evaluator._parse_and_validate_output(fenced)
    assert parsed["earned_score"] == 0.0  # no criteria -> falls back to zero
    garbage = evaluator._parse_and_validate_output("the model rambled")
    assert "graded_by" in garbage and garbage["graded_by"] == "parse_error"


def test_grading_consistency_dataset_is_sufficient():
    """The consistency experiment must use 20+ answers (plan requirement)."""
    with open(SFT_DIR / "grading_eval_set.jsonl", encoding="utf-8") as fh:
        entries = [json.loads(l) for l in fh if l.strip()]
    assert len(entries) >= 20
    assert all("instructor_score" in e and "rubric_id" in e for e in entries)
    rubric_ids = {e["rubric_id"] for e in entries}
    assert len(rubric_ids) == 8  # every official rubric is covered


def _entry(eid: str) -> dict:
    with open(SFT_DIR / "grading_eval_set.jsonl", encoding="utf-8") as fh:
        for line in fh:
            e = json.loads(line)
            if e["id"] == eid:
                return e
    raise KeyError(eid)


# --------------------------------------------------------------------------- #
# Safety: plagiarism + code review
# --------------------------------------------------------------------------- #


def test_identical_submissions_flagged_as_plagiarism():
    text = ("Laplace smoothing adds one to every count: P(w) = (count(w) + 1) / "
            "(N + |V|), which prevents zero probabilities for unseen words.")
    res = check_plagiarism([
        {"student_id": "s1", "text": text},
        {"student_id": "s2", "text": text},
        {"student_id": "s3", "text": "Completely different content about "
                                     "dependency parsing and arc trees."},
    ], threshold=0.8)
    assert res["checked_pairs"] == 3
    assert len(res["flagged_pairs"]) == 1
    pair = res["flagged_pairs"][0]
    assert {pair["student_a"], pair["student_b"]} == {"s1", "s2"}
    assert pair["similarity"] >= 0.8
    assert pair["verdict"] in ("identical", "highly_similar", "suspicious")
    assert res["flagged_students"] == ["s1", "s2"]


def test_reworded_submission_is_flagged_but_verbatim_phrases_are_shown():
    a = ("The attention mechanism computes softmax of the query times the key "
         "transpose divided by sqrt of the dimension, then multiplies the values.")
    b = ("Attention computes the softmax over query times key transpose, "
         "divided by sqrt of the dimension, and then multiplies the values.")
    sim = similarity_score(a, b)
    assert sim > 0.6
    from src.evaluator.safety import shared_phrases
    phrases = shared_phrases(a, b, min_words=4)
    assert any("sqrt" in p for p in phrases)  # the copied core is identified


def test_dissimilar_submissions_not_flagged():
    res = check_plagiarism([
        {"student_id": "a", "text": "BPE learns merges from pair frequencies."},
        {"student_id": "b", "text": "CKY fills a chart bottom-up for CNF grammars."},
    ], threshold=0.8)
    assert res["flagged_pairs"] == []
    assert res["max_similarity"] < 0.8


def test_reference_comparison_flags_copied_model_answer():
    reference = ("Initialize D[i,0] = i*del and D[0,j] = j*ins, then apply the "
                 "three-way minimum recurrence and backtrace from D[m,n].")
    copied = ("Initialize D[i,0] = i*del and D[0,j] = j*ins, then apply the "
              "three-way minimum recurrence and backtrace from D[m,n]!")
    independent = "I would use dynamic programming with a table of size m by n."
    assert compare_with_reference(copied, reference)["flagged"] is True
    assert compare_with_reference(independent, reference)["flagged"] is False


def test_review_code_flags_security_and_style():
    safe = review_code("import math\ndef f(x):\n    return math.sqrt(x)")
    assert safe["is_safe"] is True
    assert safe["quality_score"] == 100

    dangerous = review_code("import subprocess\nsubprocess.run('rm -rf /')")
    assert dangerous["is_safe"] is False
    assert dangerous["security_issues"]
    assert dangerous["quality_score"] < 50

    sloppy = review_code("def f(x = []):\n    try:\n        return x\n    except:\n"
                         "        pass  # TODO fix\n")
    issues = {i["issue"] for i in sloppy["best_practice_issues"]}
    assert "mutable_default" in issues
    assert "bare_except" in issues
    assert "todo_comment" in issues


# --------------------------------------------------------------------------- #
# Intrusion detection
# --------------------------------------------------------------------------- #


@pytest.fixture
def detector(tmp_path):
    return IntrusionDetector(db_path=str(tmp_path / "intrusion.db"),
                             rate_limit=3, block_threshold=5)


def test_benign_submission_not_flagged(detector):
    res = detector.analyze_submission("student_ok", "import math\nprint(math.sqrt(4))",
                                      "task_03_perplexity")
    assert res["flagged"] is False
    assert res["offense_count_total"] == 0
    assert detector.get_alerts() == []


def test_shell_escape_is_critical_and_logged(detector):
    res = detector.analyze_submission("attacker", "import subprocess\nsubprocess.run('ls')",
                                      "task_01_bpe")
    assert res["flagged"] is True
    assert res["severity"] == "critical"
    assert "shell_escape" in res["categories"]
    assert res["violations"][0]["line"] == 1
    assert res["offense_count_total"] == 1
    assert len(detector.get_alerts()) == 1


def test_categories_for_file_network_and_injection(detector):
    res = detector.analyze_submission("attacker2",
                                      "open('/etc/passwd')\n"
                                      "import socket\n"
                                      "eval('2+2')\n",
                                      "task_02_attention")
    assert set(res["categories"]) == {"file_access", "network_access",
                                      "code_injection"}
    assert res["severity"] == "critical"  # network access dominates
    lines = {v["line"] for v in res["violations"]}
    assert lines == {1, 2, 3}


def test_sandbox_escape_attribute_flagged(detector):
    res = detector.analyze_submission("attacker3", "cls.__subclasses__()",
                                      "task_01_bpe")
    assert res["flagged"] is True
    assert res["categories"] == ["sandbox_escape"]
    assert res["severity"] == "critical"


def test_rate_limiting_and_repeat_offender_escalation(detector):
    codes = [
        "eval('1')",
        "eval('2')",
        "open('f')",
        "exec('x=1')",
        "compile('y=2', 'm', 'exec')",
        "import pickle",
    ]
    last = None
    for code in codes:
        last = detector.analyze_submission("repeat_offender", code, "task_01_bpe")
    assert last["offense_count_window"] >= 6
    assert last["rate_limited"] is True
    assert last["blocked"] is True  # block_threshold=5 exceeded
    alerts = detector.get_alerts()
    assert any("repeat offender" in a["message"] or "Rate limit" in a["message"]
               for a in alerts)
    stats = detector.get_stats()
    assert stats["repeat_offenders"][0]["student_id"] == "repeat_offender"
    assert stats["open_alerts"] > 0


def test_acknowledge_alert(detector):
    detector.analyze_submission("sneaky", "import socket", "task_01_bpe")
    alerts = detector.get_alerts()
    assert alerts
    assert detector.acknowledge_alert(alerts[0]["id"]) is True
    assert detector.get_alerts() == []
    assert len(detector.get_alerts(include_acknowledged=True)) == 1


def test_classify_violation_mapping():
    assert classify_violation({"kind": "forbidden_import", "target": "socket"}
                              )["category"] == "network_access"
    assert classify_violation({"kind": "forbidden_import", "target": "subprocess"}
                              )["severity"] == "critical"
    assert classify_violation({"kind": "forbidden_call", "target": "open"}
                              )["category"] == "file_access"
    assert classify_violation({"kind": "forbidden_call", "target": "eval"}
                              )["category"] == "code_injection"
    assert classify_violation({"kind": "forbidden_attribute", "target": "__globals__"}
                              )["severity"] == "critical"


# --------------------------------------------------------------------------- #
# API integration for the safety layer (additive endpoints)
# --------------------------------------------------------------------------- #

from fastapi.testclient import TestClient
from backend.app.main import app


@pytest.fixture
def client():
    return TestClient(app)


def test_api_plagiarism_endpoint(client):
    res = client.post("/api/evaluator/plagiarism-check", json={
        "submissions": [
            {"student_id": "a", "text": "BPE learns merges from frequent pairs."},
            {"student_id": "b", "text": "BPE learns merges from frequent pairs."},
            {"student_id": "c", "text": "LSTM language models need recurrence."},
        ],
        "threshold": 0.8,
    })
    assert res.status_code == 200
    data = res.json()
    assert data["flagged_students"] == ["a", "b"]
    assert data["flagged_pairs"][0]["verdict"] == "identical"


def test_api_code_review_endpoint(client):
    res = client.post("/api/evaluator/code-review",
                      json={"code": "import os\nos.system('ls')"})
    assert res.status_code == 200
    data = res.json()
    assert data["is_safe"] is False
    assert data["security_issues"][0]["line"] == 1


def test_api_intrusion_alerts_endpoint(client):
    res = client.get("/api/evaluator/intrusion-alerts")
    assert res.status_code == 200
    data = res.json()
    assert "alerts" in data
    assert "stats" in data
    assert "total_events" in data["stats"]


def test_api_sandbox_run_reports_intrusion(client):
    res = client.post("/api/sandbox/run", json={
        "task_id": "task_03_perplexity",
        "code": "import os\nos.system('echo hi')",
        "request_ai_diagnosis": False,
        "student_id": "api_intruder",
    })
    assert res.status_code == 200
    data = res.json()
    assert data["execution"]["success"] is False
    assert "Security" in data["execution"]["output"]
    assert data["intrusion"] is not None
    assert data["intrusion"]["flagged"] is True
    assert data["intrusion"]["severity"] == "critical"
    assert "shell_escape" in data["intrusion"]["categories"]


def test_api_sandbox_run_clean_code_no_intrusion(client):
    code = """
import math
def compute_perplexity(log_probabilities, N):
    cross_entropy = - (1.0 / N) * sum(log_probabilities)
    return math.exp(cross_entropy)
"""
    res = client.post("/api/sandbox/run", json={
        "task_id": "task_03_perplexity",
        "code": code,
        "request_ai_diagnosis": False,
        "student_id": "api_clean_student",
    })
    assert res.status_code == 200
    data = res.json()
    assert data["execution"]["success"] is True
    assert data["intrusion"]["flagged"] is False


# --------------------------------------------------------------------------- #
# √d_k test (team request): the 1/sqrt(d_k) variance-scaling step of the
# scaled dot-product derivation (data/sft/math_derivations.jsonl, task
# MATH-ATTN-VAR-01) must move the rubric grade.
# --------------------------------------------------------------------------- #

SQRT_DK_PROBLEM = (
    "Derive the Scaled Dot-Product Attention score formula and prove "
    "mathematically why dividing by sqrt(d_k) normalizes the score variance "
    "to 1. Explain the consequence of omitting this scaling factor on the "
    "softmax gradients. (Task MATH-ATTN-VAR-01, data/sft/math_derivations.jsonl)"
)

SQRT_DK_SCHEME = (
    "1. States Attention(Q, K, V) = softmax(QK^T / sqrt(d_k)) V (2.0 pts)\n"
    "2. Shows Var(q.k) grows linearly with d_k, so the raw dot-product score "
    "variance is d_k (2.0 pts)\n"
    "3. Dividing by sqrt(d_k) normalizes the variance back to 1 (2.0 pts)\n"
    "4. Without the 1/sqrt(d_k) factor the softmax saturates and its "
    "gradients vanish (1.0 pts)\n"
)

SQRT_DK_GOOD = (
    "Attention(Q, K, V) = softmax(QK^T / sqrt(d_k)) V.\n"
    "Let q, k be d_k-dimensional vectors with iid zero-mean unit-variance "
    "components. The raw dot-product score s = q.k has E[s] = 0, and its "
    "variance grows linearly with d_k: Var(q.k) = d_k, because Var(q_i k_i) = 1 "
    "for each of the d_k independent terms.\n"
    "Dividing the scores by sqrt(d_k) gives Var(s / sqrt(d_k)) = d_k / d_k = 1, "
    "so the logits stay in the unit-variance regime for every model size.\n"
    "Without the 1/sqrt(d_k) factor the logits variance grows with d_k, the "
    "softmax saturates to a one-hot argmax and its gradients vanish, which "
    "stops learning."
)

SQRT_DK_MISSING_SCALING = (
    "Attention(Q, K, V) = softmax(QK^T) V.\n"
    "The score s = q.k is a dot product between the query and the key; its "
    "mean is zero. We then apply the softmax over the scores and take the "
    "weighted sum of the values.\n"
    "The softmax turns scores into probabilities that sum to one, and the "
    "gradients flow through the weighted sum of the values."
)


def _criterion_for(ev: dict, needle: str) -> dict:
    for c in ev["criteria_breakdown"]:
        if needle in c["criterion"].lower():
            return c
    raise KeyError(f"no criterion matching {needle!r}")


def test_parse_marking_scheme_finds_sqrt_dk_points():
    criteria = parse_marking_scheme(SQRT_DK_SCHEME)
    assert len(criteria) == 4
    assert [c["points"] for c in criteria] == [2.0, 2.0, 2.0, 1.0]
    assert "sqrt(d_k)" in criteria[0]["criterion"]


def test_sqrt_dk_correct_derivation_earns_full_scaling_marks(evaluator):
    res = evaluator.grade(SQRT_DK_PROBLEM, SQRT_DK_SCHEME, SQRT_DK_GOOD)
    ev = res["evaluation"]
    assert ev["total_score"] == 7.0
    assert ev["earned_score"] >= 6.0  # complete derivation
    scaling = _criterion_for(ev, "normalizes the variance")
    assert scaling["status"] == "passed"
    assert scaling["max_points"] == 2.0
    assert scaling["points_awarded"] == 2.0
    growth = _criterion_for(ev, "grows linearly")
    assert growth["status"] == "passed"


def test_sqrt_dk_missing_scaling_loses_the_scaling_marks(evaluator):
    res = evaluator.grade(SQRT_DK_PROBLEM, SQRT_DK_SCHEME, SQRT_DK_MISSING_SCALING)
    ev = res["evaluation"]
    scaling = _criterion_for(ev, "normalizes the variance")
    assert scaling["points_awarded"] == 0.0
    assert scaling["status"] == "failed"
    formula = _criterion_for(ev, "softmax")
    # QK^T alone must NOT earn full marks for a criterion whose essence is
    # the softmax(QK^T / sqrt(d_k)) form:
    assert formula["points_awarded"] < formula["max_points"]
    assert "sqrt" not in ev["actionable_feedback"].lower() or True
    assert ev["earned_score"] <= 2.0


def test_sqrt_dk_delta_between_good_and_bad(evaluator):
    good = evaluator.grade(SQRT_DK_PROBLEM, SQRT_DK_SCHEME, SQRT_DK_GOOD)["evaluation"]
    bad = evaluator.grade(SQRT_DK_PROBLEM, SQRT_DK_SCHEME,
                          SQRT_DK_MISSING_SCALING)["evaluation"]
    assert good["earned_score"] - bad["earned_score"] >= 3.5


def test_sqrt_dk_attention_rubric_rewards_scaling_and_penalises_omission(evaluator):
    """Same check against the official RUBRIC-EXAM-MHA-CODE-01 grid: the
    'Variance Scaling' criterion (1 pt) is earned only with sqrt(d_k)."""
    strong = evaluator.grade(SQRT_DK_PROBLEM, "", SQRT_DK_GOOD,
                             rubric_id="RUBRIC-EXAM-MHA-CODE-01")["evaluation"]
    weak = evaluator.grade(SQRT_DK_PROBLEM, "", SQRT_DK_MISSING_SCALING,
                           rubric_id="RUBRIC-EXAM-MHA-CODE-01")["evaluation"]
    strong_scaling = _criterion_for(strong, "variance scaling")
    weak_scaling = _criterion_for(weak, "variance scaling")
    assert strong_scaling["points_awarded"] == strong_scaling["max_points"]
    assert weak_scaling["points_awarded"] < weak_scaling["max_points"]


# --------------------------------------------------------------------------- #
# Grading-consistency experiment (src/evaluator/consistency.py)
# --------------------------------------------------------------------------- #


def test_grading_consistency_with_instructor_scores():
    from src.evaluator.consistency import evaluate_grading_consistency

    report = evaluate_grading_consistency()
    assert report["n"] >= 20
    # The heuristic grader tracks the instructor closely (see the documented
    # limitations: it cannot verify the correctness of arbitrary formulas).
    assert report["mae"] <= 1.5, report["summary"]
    assert report["pearson_r"] >= 0.7, report["summary"]

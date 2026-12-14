import csv
import json
import re

import pytest

from src.models.quiz_generator import QuizGenerator, _holdout, reset_history
from src.pilot import analyze as an
from src.pilot import build_forms as bf


@pytest.fixture(scope="module")
def data():
    return bf.build_forms()


def test_forms_are_matched_and_deterministic(data):
    assert data == bf.build_forms()
    lengths = {f: len(items) for f, items in data["forms"].items()}
    assert set(lengths.values()) == {len(bf.DEFAULT_CHAPTERS) * bf.PER_CHAPTER}
    for i in range(lengths["A"]):
        row = [data["forms"][f][i] for f in bf.FORMS]
        assert len({bf.skill_key({"id": e["id"], "template": e["template"]}) for e in row}) == 1   # same skill
        assert len({e["id"] for e in row}) == len(bf.FORMS)                                         # new numbers
        assert len({e["chapter"] for e in row}) == 1
    ids = [e["id"] for items in data["forms"].values() for e in items]
    assert len(ids) == len(set(ids)) == len(data["holdout_ids"])


def test_forms_avoid_rejected_and_latex_items(data):
    for items in data["forms"].values():
        for e in items:
            assert not e["id"].startswith(tuple(bf.SKIP))
            assert "$" not in e["question"] and "\\" not in e["question"]
            assert e["choices"][-1] == bf.DONT_KNOW
            assert e["correct_choice"] in e["choices"]
            assert e["correct_choice"].startswith(e["answer"] + ". ")
            assert not any(c.endswith(")") for c in e["choices"])        # no "(4.20M)" giveaway


def test_skill_key_groups_id_families_only():
    assert bf.skill_key({"id": "EX-PPMI-06", "template": "x"}) == "EX-PPMI"
    assert bf.skill_key({"id": "EX-SGNS-OBJ-14", "template": "x"}) == "EX-SGNS-OBJ"
    assert bf.skill_key({"id": "EX-QUIZ1-Q15", "template": "t"}) == "t"


def test_participants_are_counterbalanced():
    rows = bf.participants(6)
    assert [r["code"] for r in rows] == ["P01", "P02", "P03", "P04", "P05", "P06"]
    assert sum(r["pre_form"] == "A" for r in rows) == 3
    assert all({r["pre_form"], r["post_form"]} == {"A", "B"} and r["followup_form"] == "C" for r in rows)


def test_apps_script_embeds_every_question(data):
    script = bf.apps_script(data)
    blob = json.loads(re.search(r"const DATA = (\{.*?\});\n\nfunction", script, re.S).group(1))
    titles = [q["title"] for f in blob["forms"] for q in f["items"]]
    assert titles == [e["title"] for f in bf.FORMS for e in data["forms"][f]]
    assert all(q["correct"] in q["choices"] for f in blob["forms"] for q in f["items"])
    assert "createPilotForms" in script and blob["feedback"]["likert"] == bf.FEEDBACK_LIKERT


def test_write_all_outputs(tmp_path, data):
    names = {p.name for p in bf.write_all(data, 4, tmp_path)}
    assert {"forms.json", "holdout_ids.json", "form_A.md", "answer_key.md", "google_forms.gs",
            "participants.csv", "feedback_form.md"} <= names
    assert "Answer:" not in (tmp_path / "form_A.md").read_text(encoding="utf-8")


def test_generator_never_serves_held_out_items(tmp_path, data, monkeypatch):
    path = tmp_path / "holdout.json"
    path.write_text(json.dumps(data["holdout_ids"]), encoding="utf-8")
    _holdout.cache_clear()
    monkeypatch.setenv("QUIZ_HOLDOUT_FILE", str(path))
    gen = QuizGenerator(use_llm=False, seed=1)
    assert gen.holdout == set(data["holdout_ids"])
    served = set()
    for ch in data["chapters"]:
        for fmt in ("mcq", "calculation"):
            for _ in range(40):
                served.add(gen.generate_exercise(chapter=ch, question_type=fmt, student_id="holdout-test")["id"])
    reset_history("holdout-test")
    assert served and not served & set(data["holdout_ids"])
    monkeypatch.delenv("QUIZ_HOLDOUT_FILE")
    assert QuizGenerator(use_llm=False).holdout == frozenset()


# ------------------------------------------------------------------ analysis

def _google_csv(path, form_items, rows):
    """rows: (code, confidence, [answer per question as choice text or ''])"""
    header = ["Timestamp", "Score", bf.CODE_TITLE, bf.CONFIDENCE_TITLE] + [e["title"] for e in form_items]
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        for code, conf, answers in rows:
            w.writerow(["2026/12/15 10:00:00", "", code, conf] + answers)


def _right(items, k):
    """Answers with the first k questions right and the rest 'I don't know'."""
    return [e["correct_choice"] if i < k else bf.DONT_KNOW for i, e in enumerate(items)]


def test_analysis_end_to_end(tmp_path, data):
    forms, plan = data["forms"], {r["code"]: r for r in bf.participants(4)}
    A, B, C = forms["A"], forms["B"], forms["C"]
    # P01, P03: A before, B after.  P02, P04: B before, A after.
    _google_csv(tmp_path / "form_A.csv", A, [("P01", 2, _right(A, 2)), ("p3", 2, _right(A, 4)),
                                             ("P02", 4, _right(A, 1)), ("P04", 3, _right(A, 4)),
                                             ("P09", 3, _right(A, 8)), ("P01", 5, _right(A, 8))])
    _google_csv(tmp_path / "form_B.csv", B, [("P01", 4, _right(B, 6)), ("P03", 4, _right(B, 6)),
                                             ("P02", 2, _right(B, 2))])
    with (tmp_path / "paper.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["code", "form", "confidence"] + [f"Q{i}" for i in range(1, 9)])
        w.writerow(["P04", "B", 2] + [e["answer"] for e in B[:2]] + ["E"] * 6)              # pre 2/8
        w.writerow(["P01", "C", 4] + [e["answer"] for e in C[:5]] + ["", "?", "E"])         # follow-up 5/8
    with (tmp_path / "feedback.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["Timestamp", bf.CODE_TITLE] + bf.FEEDBACK_LIKERT + [bf.FEEDBACK_PARTS_TITLE] + bf.FEEDBACK_OPEN)
        w.writerow(["t", "P01", 5, 4, 4, 3, 4, 5, "Tutor chat, Practice quizzes", "The worked steps", "", ""])
        w.writerow(["t", "P02", 3, 4, 2, 4, 4, 4, "Practice quizzes", "", "One wrong answer", ""])

    res = an.analyze(sorted(tmp_path.glob("*.csv")), forms, plan)
    rows = {r["code"]: r for r in res["participants"]}
    assert rows["P01"]["pre"] == 2 / 8 and rows["P01"]["post"] == 6 / 8 and rows["P01"]["followup"] == 5 / 8
    assert rows["P03"]["gain"] == pytest.approx(2 / 8)                     # "p3" understood as P03
    assert rows["P02"]["pre"] == 2 / 8 and rows["P02"]["gain"] == pytest.approx(-1 / 8)   # B before, A after
    assert rows["P04"]["pre"] == 2 / 8 and rows["P04"]["post"] == 4 / 8
    assert rows["P01"]["normalized_gain"] == pytest.approx((6 / 8 - 2 / 8) / (1 - 2 / 8))
    g = res["learning_gain"]
    assert g["n"] == 4 and (g["improved"], g["same"], g["worse"]) == (3, 0, 1)
    assert g["mean_change"] == pytest.approx((4 + 2 - 1 + 2) / 8 / 4)
    assert res["retention"]["n"] == 1
    assert res["confidence"]["n"] == 4
    assert any("P09" in w for w in res["warnings"])                        # not in the plan
    assert any("second pre answer from P01" in w or "second post answer from P01" in w for w in res["warnings"])
    assert res["feedback"]["n"] == 2 and res["feedback"]["parts_used"]["Practice quizzes"] == 2
    assert res["feedback"]["likert"][0]["mean"] == 4.0
    md = an.report_markdown(res)
    assert "| P01 | 25% | 75% | 62% | +50 |" in md and "One wrong answer" in md


def test_sign_flip_and_codes():
    assert an.sign_flip_p([0.1] * 5) == pytest.approx(2 / 32)
    assert an.sign_flip_p([0, 0]) == 1.0
    assert an.sign_flip_p([]) is None
    assert 0 < an.sign_flip_p([0.1, -0.1, 0.2, 0.3] * 6) <= 1                 # Monte Carlo branch
    assert [an.normalize_code(c) for c in ("P3", " p03 ", "P10", "x", "")] == ["P03", "P03", "P10", None, None]

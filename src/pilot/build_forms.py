"""Build the pilot-study materials: three matched quiz forms, the holdout list and a Google Forms script.

Design (docs/PILOT_STUDY.md):
    * Forms A, B and C ask the same skills (question families) in the same order (2 per chapter by
      default), each with different numbers: a number-swapped variant from the verified bank.
      So pre, post and follow-up test the same skills without repeating a question.
    * Counterbalancing: odd participant codes take A before the app and B after, even codes
      the other way round; everyone takes C at the follow-up (retention).
    * Every form item is written to holdout_ids.json. Starting the backend with
      QUIZ_HOLDOUT_FILE=data/pilot/holdout_ids.json keeps the app's practice quizzes off them;
      other variants of the same templates stay available for practice.
    * Items listed in SKIP (read and rejected by hand) and templates that use LaTeX are skipped, so every question reads correctly in Google Forms
      and on paper.

Usage:
    python -m src.pilot.build_forms                       # chapters 2 3 6 9, seed 2026
    python -m src.pilot.build_forms --chapters 2 3 4 9 --participants 8

Writes to data/pilot/: forms.json, holdout_ids.json, participants.csv, form_A.md, form_B.md,
form_C.md, answer_key.md, feedback_form.md and google_forms.gs.
"""

from __future__ import annotations

import argparse
import csv
import json
import random
import re
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

from src.learner.curriculum import CHAPTERS
from src.models.quiz_generator import EXERCISE_BANK_PATH, _bank

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "data" / "pilot"

FORMS = ("A", "B", "C")
DEFAULT_CHAPTERS = (2, 3, 6, 9)
PER_CHAPTER = 2
MIN_VARIANTS = len(FORMS) + 1          # one variant per form, and at least one left for practice
DEFAULT_SEED = 2026
DONT_KNOW = "I don't know"
CODE_TITLE = "Participant code (for example P03)"
CONFIDENCE_TITLE = "How confident do you feel about these topics right now?"

# Bank items kept out of the forms after reading every candidate question (id prefix -> reason).
SKIP = {
    "EX-BPE-": "words are treated as single symbols, so the 'first merge' is just the largest count; "
               "it does not test BPE (to fix in the bank)",
    "EX-PE-01": "2i = 0 reduces to sin(pos): much easier than the other variants",
    "EX-PE-02": "2i = 0 reduces to sin(pos): much easier than the other variants",
    "EX-PE-05": "2i = 0 reduces to sin(pos): much easier than the other variants",
    "EX-PPMI-06": "PMI is negative so the answer is 0: tests a different step than the other variants",
    "EX-ED-01": "intention/execution is the worked example on the slides",
    **{f"EX-ED-{n:02d}": "substitution cost 1; the forms keep the course's cost of 2" for n in (2, 4, 6, 8, 10)},
}

FEEDBACK_TITLE = "NLP Adaptive Learning System: pilot feedback"
FEEDBACK_LIKERT = [
    "The explanations after each quiz question helped me understand my mistakes.",
    "The tutor's answers were clear and easy to follow.",
    "The tutor's answers matched what we saw in the course slides.",
    "The practice questions were at the right difficulty for me.",
    "The app moved me to easier or harder questions at a sensible pace.",
    "I would use this app to prepare for the NLP exam.",
]
FEEDBACK_PARTS_TITLE = "Which parts of the app did you use?"
FEEDBACK_PARTS = ["Tutor chat", "Practice quizzes", "Coding exercises", "Progress / mastery view"]
FEEDBACK_OPEN = [
    "What helped you the most?",
    "Was anything confusing or wrong? (for example an incorrect answer or explanation)",
    "Anything else you would change?",
]
LIKERT_LABELS = ("Strongly disagree", "Strongly agree")
CONFIDENCE_LABELS = ("Not confident", "Very confident")


_FAMILY_RE = re.compile(r"^(EX(?:-[A-Z]+)+)-\d+$")


def skill_key(item: Dict[str, Any]) -> str:
    """Number-swapped variants of one skill: the id family (EX-PPMI-01..06) where there is one,
    since a family can span two near-identical wordings; else the question template."""
    m = _FAMILY_RE.match(item["id"])
    return m.group(1) if m else item["template"]


def _plain(item: Dict[str, Any]) -> bool:
    text = item["question"] + " ".join(item["options"].values())
    return "$" not in text and "\\" not in text


def _one_line(text: str) -> str:
    return " ".join(text.split())


def _choice_text(text: str) -> str:
    """Drop a trailing note such as "(4.20M)": in the bank only the correct option tends to carry one."""
    return re.sub(r"\s*\([^()]*\)\s*$", "", _one_line(text))


def build_forms(chapters: Sequence[int] = DEFAULT_CHAPTERS, per_chapter: int = PER_CHAPTER,
                seed: int = DEFAULT_SEED, bank_path: Path = EXERCISE_BANK_PATH) -> Dict[str, Any]:
    bank = _bank(str(bank_path))
    rng = random.Random(seed)
    forms: Dict[str, List[Dict[str, Any]]] = {f: [] for f in FORMS}
    for ch in chapters:
        by_template: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        for item in bank:
            if item["chapter"] == ch and not item["id"].startswith(tuple(SKIP)):
                by_template[skill_key(item)].append(item)
        eligible = sorted(t for t, items in by_template.items()
                          if len(items) >= MIN_VARIANTS and all(_plain(i) for i in items)
                          and len({_one_line(i["question"]) for i in items}) == len(items))
        if len(eligible) < per_chapter:
            raise ValueError(f"Chapter {ch} has {len(eligible)} usable question templates "
                             f"(need {per_chapter} with at least {MIN_VARIANTS} variants)")
        for template in rng.sample(eligible, per_chapter):
            variants = rng.sample(sorted(by_template[template], key=lambda i: i["id"]), len(FORMS))
            for form, item in zip(FORMS, variants):
                forms[form].append(_entry(item, ch, template))
    for form, items in forms.items():
        for n, entry in enumerate(items, 1):
            entry["number"] = n
            entry["title"] = f"Q{n}. {_one_line(entry['question'])}"
    holdout = sorted(e["id"] for items in forms.values() for e in items)
    return {"seed": seed, "chapters": list(chapters), "per_chapter": per_chapter,
            "chapter_titles": {str(ch): CHAPTERS.get(ch) for ch in chapters},
            "forms": forms, "holdout_ids": holdout}


def _entry(item: Dict[str, Any], ch: int, template: str) -> Dict[str, Any]:
    letter = item["correct_answer"]
    choices = [f"{k}. {_choice_text(v)}" for k, v in sorted(item["options"].items())]
    if len({c.split(". ", 1)[1] for c in choices}) != len(choices):
        raise ValueError(f"{item['id']}: options are no longer distinct once notes are dropped")
    return {"id": item["id"], "chapter": ch, "chapter_title": CHAPTERS.get(ch), "template": template,
            "type": item["type"], "difficulty": item["difficulty"], "question": item["question"],
            "options": item["options"], "answer": letter, "choices": choices + [DONT_KNOW],
            "correct_choice": f"{letter}. {_choice_text(item['options'][letter])}",
            "explanation": item.get("explanation", "")}


def participants(n: int) -> List[Dict[str, str]]:
    rows = []
    for i in range(1, n + 1):
        pre, post = ("A", "B") if i % 2 else ("B", "A")
        rows.append({"code": f"P{i:02d}", "pre_form": pre, "post_form": post, "followup_form": "C"})
    return rows


# ------------------------------------------------------------------ writers

def _form_title(form: str) -> str:
    return f"NLP pilot quiz, form {form}"


QUIZ_DESCRIPTION = ("A short quiz for our NLP course project's pilot study. It is not graded and does not count "
                    "toward any course grade. Answer on your own, without notes, the app or AI tools; a calculator "
                    f"is fine. If you do not know an answer, choose \"{DONT_KNOW}\" instead of guessing. "
                    "About 10 minutes.")


def form_markdown(form: str, items: List[Dict[str, Any]]) -> str:
    lines = [f"# {_form_title(form)}", "", QUIZ_DESCRIPTION, "", f"**{CODE_TITLE}:** ________", "",
             f"**{CONFIDENCE_TITLE}** (circle one) 1 = {CONFIDENCE_LABELS[0].lower()} . . . 5 = "
             f"{CONFIDENCE_LABELS[1].lower()}:  1  2  3  4  5", ""]
    for e in items:
        lines += [f"**{e['title']}**", ""] + [f"- [ ] {c}" for c in e["choices"]] + [""]
    return "\n".join(lines)


def answer_key_markdown(data: Dict[str, Any]) -> str:
    lines = ["# Pilot quiz answer key (do not share with participants)", "",
             f"Seed {data['seed']}; chapters {', '.join(map(str, data['chapters']))}; "
             f"{data['per_chapter']} questions per chapter. Q<n> asks the same template in every form.", "",
             "| Q | Chapter | " + " | ".join(f"Form {f}" for f in FORMS) + " |",
             "|---|---|" + "---|" * len(FORMS)]
    first = data["forms"][FORMS[0]]
    for i, e in enumerate(first):
        cells = [f"{data['forms'][f][i]['answer']} ({data['forms'][f][i]['id']})" for f in FORMS]
        lines.append(f"| {e['number']} | {e['chapter']}. {e['chapter_title']} | " + " | ".join(cells) + " |")
    for f in FORMS:
        lines += ["", f"## Form {f}", ""]
        for e in data["forms"][f]:
            lines += [f"**{e['title']}**", "", f"Answer: {e['correct_choice']}", "",
                      _one_line(e["explanation"]) or "(no explanation in the bank)", ""]
    return "\n".join(lines)


def feedback_markdown() -> str:
    lines = [f"# {FEEDBACK_TITLE}", "", f"**{CODE_TITLE}:** ________", "",
             f"Rate each statement from 1 ({LIKERT_LABELS[0].lower()}) to 5 ({LIKERT_LABELS[1].lower()}).", ""]
    lines += [f"{i}. {s}  1  2  3  4  5" for i, s in enumerate(FEEDBACK_LIKERT, 1)]
    lines += ["", f"**{FEEDBACK_PARTS_TITLE}** (tick all)", ""] + [f"- [ ] {p}" for p in FEEDBACK_PARTS]
    for q in FEEDBACK_OPEN:
        lines += ["", f"**{q}**", "", "&nbsp;", ""]
    return "\n".join(lines)


def apps_script(data: Dict[str, Any]) -> str:
    """Google Apps Script that creates the three quiz forms (with answer key) and the feedback form."""
    payload = {
        "code": CODE_TITLE, "confidence": CONFIDENCE_TITLE, "confidenceLabels": CONFIDENCE_LABELS,
        "quizDescription": QUIZ_DESCRIPTION,
        "forms": [{"title": _form_title(f), "items": [
            {"title": e["title"], "choices": e["choices"], "correct": e["correct_choice"]}
            for e in data["forms"][f]]} for f in FORMS],
        "feedback": {"title": FEEDBACK_TITLE, "likert": FEEDBACK_LIKERT, "likertLabels": LIKERT_LABELS,
                     "partsTitle": FEEDBACK_PARTS_TITLE, "parts": FEEDBACK_PARTS, "open": FEEDBACK_OPEN},
    }
    blob = json.dumps(payload, ensure_ascii=False, indent=1).replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    return f"""// Generated by `python -m src.pilot.build_forms`. Do not edit by hand: rebuild instead.
// 1. Open https://script.google.com, create a new project and paste this whole file.
// 2. Run createPilotForms (allow the permissions it asks for).
// 3. View > Logs (or Execution log) lists the link to share and the edit link of every form.
// In each form's Responses tab, "Link to Sheets", then File > Download > CSV, gives the files
// that `python -m src.pilot.analyze` reads.

const DATA = {blob};

function createPilotForms() {{
  const log = [];
  DATA.forms.forEach(function (f) {{
    const form = FormApp.create(f.title);
    form.setDescription(DATA.quizDescription);
    form.setIsQuiz(true);
    form.setCollectEmail(false);
    form.addTextItem().setTitle(DATA.code).setRequired(true);
    form.addScaleItem().setTitle(DATA.confidence).setBounds(1, 5)
        .setLabels(DATA.confidenceLabels[0], DATA.confidenceLabels[1]).setRequired(true);
    f.items.forEach(function (q) {{
      const item = form.addMultipleChoiceItem();
      item.setTitle(q.title).setPoints(1).setRequired(true)
          .setChoices(q.choices.map(function (c) {{ return item.createChoice(c, c === q.correct); }}));
    }});
    log.push(f.title + "\\n  share: " + form.getPublishedUrl() + "\\n  edit:  " + form.getEditUrl());
  }});

  const fb = DATA.feedback;
  const form = FormApp.create(fb.title);
  form.setCollectEmail(false);
  form.addTextItem().setTitle(DATA.code).setRequired(true);
  fb.likert.forEach(function (s) {{
    form.addScaleItem().setTitle(s).setBounds(1, 5)
        .setLabels(fb.likertLabels[0], fb.likertLabels[1]).setRequired(true);
  }});
  form.addCheckboxItem().setTitle(fb.partsTitle).setChoiceValues(fb.parts);
  fb.open.forEach(function (q) {{ form.addParagraphTextItem().setTitle(q); }});
  log.push(fb.title + "\\n  share: " + form.getPublishedUrl() + "\\n  edit:  " + form.getEditUrl());

  Logger.log(log.join("\\n\\n"));
}}
"""


def write_all(data: Dict[str, Any], n_participants: int, out_dir: Path = OUT_DIR) -> List[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    written = []

    def put(name: str, text: str) -> None:
        path = out_dir / name
        path.write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8")
        written.append(path)

    put("forms.json", json.dumps(data, ensure_ascii=False, indent=2))
    put("holdout_ids.json", json.dumps(data["holdout_ids"], indent=2))
    for f in FORMS:
        put(f"form_{f}.md", form_markdown(f, data["forms"][f]))
    put("answer_key.md", answer_key_markdown(data))
    put("feedback_form.md", feedback_markdown())
    put("google_forms.gs", apps_script(data))
    path = out_dir / "participants.csv"
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["code", "pre_form", "post_form", "followup_form"])
        w.writeheader()
        w.writerows(participants(n_participants))
    written.append(path)
    return written


def main(argv: Optional[List[str]] = None) -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--chapters", type=int, nargs="+", default=list(DEFAULT_CHAPTERS))
    p.add_argument("--per-chapter", type=int, default=PER_CHAPTER)
    p.add_argument("--participants", type=int, default=10)
    p.add_argument("--seed", type=int, default=DEFAULT_SEED)
    p.add_argument("--out", type=Path, default=OUT_DIR)
    args = p.parse_args(argv)
    data = build_forms(args.chapters, args.per_chapter, args.seed)
    for path in write_all(data, args.participants, args.out):
        print(path.relative_to(ROOT) if path.is_relative_to(ROOT) else path)


if __name__ == "__main__":
    main()

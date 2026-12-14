"""Score the pilot study: learning gain from the quiz before to the quiz after using the app,
retention at the follow-up quiz, and the feedback form.

Inputs (all CSV, any number of files, recognised by their columns):
    * a Google Forms export of quiz form A, B or C (Responses > Link to Sheets > File > Download > CSV);
      the form is recognised from its question titles;
    * the Google Forms export of the feedback form;
    * a paper-scoring sheet with columns  code, form, confidence, Q1 ... Q8  holding the letter
      ticked (A-D; blank, E or ? for "I don't know").
The phase (before / after / follow-up) comes from data/pilot/participants.csv: P01 took form A
before the app, so a P01 answer on form A is P01's pre-test.

Usage:
    python -m src.pilot.analyze responses/*.csv              # writes reports/pilot_results.{md,json}
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import random
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from src.pilot.build_forms import (CODE_TITLE, CONFIDENCE_TITLE, DONT_KNOW, FEEDBACK_LIKERT, FEEDBACK_OPEN,
                                   FEEDBACK_PARTS, FEEDBACK_PARTS_TITLE, OUT_DIR as PILOT_DIR, ROOT)

REPORT_DIR = ROOT / "reports"
PHASES = ("pre", "post", "followup")
PHASE_NAMES = {"pre": "before the app", "post": "after the app", "followup": "follow-up"}
EXACT_LIMIT = 20                    # sign-flip test enumerates all 2^n sign patterns up to this n


def _norm(text: Any) -> str:
    return " ".join(str(text or "").split()).casefold()


def normalize_code(raw: str) -> Optional[str]:
    m = re.fullmatch(r"\s*p\s*0*(\d{1,3})\s*", str(raw or ""), re.I)
    return f"P{int(m.group(1)):02d}" if m else None


def _number(raw: Any) -> Optional[float]:
    try:
        return float(str(raw).strip())
    except ValueError:
        return None


# ------------------------------------------------------------------ loading

def load_forms(path: Path = PILOT_DIR / "forms.json") -> Dict[str, List[Dict[str, Any]]]:
    return json.loads(path.read_text(encoding="utf-8"))["forms"]


def load_participants(path: Path = PILOT_DIR / "participants.csv") -> Dict[str, Dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as fh:
        return {row["code"]: row for row in csv.DictReader(fh)}


def phase_of(plan: Dict[str, Dict[str, str]], code: str, form: str) -> Optional[str]:
    row = plan.get(code)
    if not row:
        return None
    for phase in PHASES:
        if row.get(f"{phase}_form") == form:
            return phase
    return None


def _read_csv(path: Path) -> Tuple[List[str], List[Dict[str, str]]]:
    with path.open(newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        return list(reader.fieldnames or []), list(reader)


def _find_column(header: Sequence[str], title: str) -> Optional[str]:
    want = _norm(title)
    return next((h for h in header if _norm(h) == want), None)


def detect_form(header: Sequence[str], forms: Dict[str, List[Dict[str, Any]]]) -> Optional[str]:
    """The quiz form whose question titles appear in the header (most matches, at least half)."""
    cols = {_norm(h) for h in header}
    best, hits = None, 0
    for form, items in forms.items():
        n = sum(_norm(e["title"]) in cols for e in items)
        if n > hits:
            best, hits = form, n
    return best if best and hits * 2 >= len(forms[best]) else None


def _score_item(entry: Dict[str, Any], answer: str) -> Tuple[bool, bool]:
    """(correct, said 'I don't know'). `answer` is either the choice text or a bare letter."""
    a = _norm(answer)
    if a in ("", "e", "?", _norm(DONT_KNOW)):
        return False, True
    if re.fullmatch(r"[a-d]", a):
        return a.upper() == entry["answer"], False
    return a == _norm(entry["correct_choice"]), False


def read_quiz_rows(path: Path, forms, warnings: List[str]) -> List[Dict[str, Any]]:
    """Every quiz response in the file as {code, form, confidence, items: [(entry, correct, dont_know)]}."""
    header, rows = _read_csv(path)
    out = []
    lower = {h.strip().lower(): h for h in header}
    if "code" in lower and "form" in lower:                                   # paper-scoring sheet
        for r in rows:
            form = (r[lower["form"]] or "").strip().upper()
            if form not in forms:
                warnings.append(f"{path.name}: unknown form {form!r} for {r[lower['code']]!r}; skipped")
                continue
            items = []
            for e in forms[form]:
                col = lower.get(f"q{e['number']}")
                if col is None:
                    warnings.append(f"{path.name}: no column Q{e['number']}")
                    break
                items.append((e, *_score_item(e, r[col])))
            else:
                conf = _number(r[lower["confidence"]]) if "confidence" in lower else None
                out.append({"code": r[lower["code"]], "form": form, "confidence": conf, "items": items,
                            "source": path.name})
        return out
    form = detect_form(header, forms)
    if not form:
        return []
    code_col, conf_col = _find_column(header, CODE_TITLE), _find_column(header, CONFIDENCE_TITLE)
    cols = {e["number"]: _find_column(header, e["title"]) for e in forms[form]}
    missing = [n for n, c in cols.items() if c is None]
    if missing:
        warnings.append(f"{path.name}: form {form} export is missing Q{missing}; those count as unanswered")
    for r in rows:
        items = [(e, *_score_item(e, r[cols[e["number"]]] if cols[e["number"]] else "")) for e in forms[form]]
        out.append({"code": r.get(code_col, "") if code_col else "", "form": form,
                    "confidence": _number(r.get(conf_col)) if conf_col else None, "items": items,
                    "source": path.name, "timestamp": r.get("Timestamp", "")})
    return out


def read_feedback_rows(path: Path) -> List[Dict[str, Any]]:
    header, rows = _read_csv(path)
    likert_cols = [_find_column(header, s) for s in FEEDBACK_LIKERT]
    if sum(c is not None for c in likert_cols) * 2 < len(FEEDBACK_LIKERT):
        return []
    code_col = _find_column(header, CODE_TITLE)
    parts_col = _find_column(header, FEEDBACK_PARTS_TITLE)
    open_cols = [_find_column(header, q) for q in FEEDBACK_OPEN]
    out = []
    for r in rows:
        used = r.get(parts_col, "") if parts_col else ""
        out.append({
            "code": normalize_code(r.get(code_col, "")) if code_col else None,
            "likert": [_number(r[c]) if c else None for c in likert_cols],
            "parts": [p for p in FEEDBACK_PARTS if p.casefold() in used.casefold()],
            "open": [(r.get(c) or "").strip() if c else "" for c in open_cols],
        })
    return out


# ------------------------------------------------------------------ statistics

def sign_flip_p(diffs: Sequence[float], rounds: int = 100_000, seed: int = 0) -> Optional[float]:
    """Two-sided paired permutation test of mean(diffs) = 0 (exact up to EXACT_LIMIT pairs)."""
    d = [x for x in diffs if x != 0]
    if not d:
        return 1.0 if diffs else None
    observed = abs(sum(d)) - 1e-12
    if len(d) <= EXACT_LIMIT:
        patterns = itertools.product((1, -1), repeat=len(d))
        hits = total = 0
        for signs in patterns:
            total += 1
            hits += abs(sum(s * x for s, x in zip(signs, d))) >= observed
        return hits / total
    rng = random.Random(seed)
    hits = sum(abs(sum(x if rng.random() < 0.5 else -x for x in d)) >= observed for _ in range(rounds))
    return (hits + 1) / (rounds + 1)


def _mean(xs: Sequence[float]) -> Optional[float]:
    xs = [x for x in xs if x is not None]
    return statistics.fmean(xs) if xs else None


def _paired(a: Dict[str, float], b: Dict[str, float]) -> Dict[str, Any]:
    codes = sorted(set(a) & set(b))
    diffs = [b[c] - a[c] for c in codes]
    out: Dict[str, Any] = {"n": len(codes)}
    if not codes:
        return out
    sd = statistics.stdev(diffs) if len(diffs) > 1 else None
    out.update({
        "mean_before": _mean([a[c] for c in codes]), "mean_after": _mean([b[c] for c in codes]),
        "mean_change": _mean(diffs), "sd_change": sd,
        "effect_size_dz": (_mean(diffs) / sd) if sd else None,
        "improved": sum(x > 0 for x in diffs), "same": sum(x == 0 for x in diffs), "worse": sum(x < 0 for x in diffs),
        "p_value": sign_flip_p(diffs),
    })
    return out


def analyze(files: Sequence[Path], forms=None, plan=None) -> Dict[str, Any]:
    forms = forms or load_forms()
    plan = plan or load_participants()
    warnings: List[str] = []
    responses: Dict[Tuple[str, str], Dict[str, Any]] = {}
    feedback: List[Dict[str, Any]] = []
    for path in files:
        quiz = read_quiz_rows(path, forms, warnings)
        if quiz:
            for r in quiz:
                code = normalize_code(r["code"])
                if not code:
                    warnings.append(f"{r['source']}: participant code {r['code']!r} not understood; skipped")
                    continue
                phase = phase_of(plan, code, r["form"])
                if not phase:
                    warnings.append(f"{r['source']}: {code} is not planned to take form {r['form']}; skipped")
                    continue
                if (code, phase) in responses:
                    warnings.append(f"{r['source']}: second {phase} answer from {code}; kept the first")
                    continue
                responses[(code, phase)] = {**r, "code": code, "phase": phase}
            continue
        fb = read_feedback_rows(path)
        if fb:
            feedback.extend(fb)
        else:
            warnings.append(f"{path.name}: not a pilot quiz, feedback or paper-scoring file; skipped")

    score = {p: {} for p in PHASES}
    conf = {p: {} for p in PHASES}
    per_chapter = defaultdict(lambda: defaultdict(lambda: [0, 0]))      # chapter -> phase -> [right, asked]
    per_form = defaultdict(list)
    dont_know = defaultdict(lambda: [0, 0])
    participants = []
    for (code, phase), r in sorted(responses.items()):
        right = sum(c for _, c, _ in r["items"])
        n = len(r["items"])
        score[phase][code] = right / n
        if r["confidence"] is not None:
            conf[phase][code] = r["confidence"]
        per_form[(r["form"], phase)].append(right / n)
        dont_know[phase][0] += sum(d for _, _, d in r["items"])
        dont_know[phase][1] += n
        for e, c, _ in r["items"]:
            cell = per_chapter[f"{e['chapter']}. {e['chapter_title']}"][phase]
            cell[0] += c
            cell[1] += 1
    for code in sorted({c for c, _ in responses}):
        row = {"code": code, **{p: score[p].get(code) for p in PHASES}}
        if row["pre"] is not None and row["post"] is not None:
            row["gain"] = row["post"] - row["pre"]
            row["normalized_gain"] = row["gain"] / (1 - row["pre"]) if row["pre"] < 1 else None
        participants.append(row)

    gain = _paired(score["pre"], score["post"])
    if gain.get("n"):
        before = gain["mean_before"]
        gain["class_normalized_gain"] = (gain["mean_after"] - before) / (1 - before) if before < 1 else None
    likert = []
    for i, statement in enumerate(FEEDBACK_LIKERT):
        vals = [f["likert"][i] for f in feedback if f["likert"][i] is not None]
        likert.append({"statement": statement, "n": len(vals), "mean": _mean(vals),
                       "median": statistics.median(vals) if vals else None,
                       "agree_share": (sum(v >= 4 for v in vals) / len(vals)) if vals else None})
    return {
        "n_items": {f: len(items) for f, items in forms.items()},
        "responses": {p: len(score[p]) for p in PHASES},
        "participants": participants,
        "learning_gain": gain,
        "retention": _paired(score["post"], score["followup"]),
        "confidence": _paired(conf["pre"], conf["post"]),
        "form_means": {f"{form} {phase}": _mean(v) for (form, phase), v in sorted(per_form.items())},
        "per_chapter": {ch: {p: (v[0] / v[1] if v[1] else None) for p, v in cells.items()}
                        for ch, cells in sorted(per_chapter.items())},
        "dont_know_share": {p: v[0] / v[1] for p, v in dont_know.items() if v[1]},
        "feedback": {"n": len(feedback), "likert": likert,
                     "parts_used": dict(Counter(p for f in feedback for p in f["parts"])),
                     "open": {q: [f["open"][i] for f in feedback if f["open"][i]] for i, q in enumerate(FEEDBACK_OPEN)}},
        "warnings": warnings,
    }


# ------------------------------------------------------------------ report

def _pct(x: Optional[float]) -> str:
    return "-" if x is None else f"{x:.0%}"


def _num(x: Optional[float], digits: int = 2) -> str:
    return "-" if x is None else f"{x:.{digits}f}"


def _p(x: Optional[float]) -> str:
    return "-" if x is None else ("< 0.001" if x < 0.001 else f"{x:.3f}")


def report_markdown(res: Dict[str, Any]) -> str:
    g, ret, conf = res["learning_gain"], res["retention"], res["confidence"]
    lines = ["# Pilot study results", "",
             f"Quiz answers: {res['responses']['pre']} before the app, {res['responses']['post']} after, "
             f"{res['responses']['followup']} at the follow-up. Feedback forms: {res['feedback']['n']}.", ""]
    lines += ["## Learning gain (before → after)", ""]
    if g.get("n"):
        lines += [
            f"- Participants with both quizzes: **{g['n']}**",
            f"- Mean score: {_pct(g['mean_before'])} before, {_pct(g['mean_after'])} after "
            f"(change {g['mean_change'] * 100:+.0f} points, SD {_num(g['sd_change'] and g['sd_change'] * 100, 0)})",
            f"- Improved / same / worse: {g['improved']} / {g['same']} / {g['worse']}",
            f"- Class normalized gain ⟨g⟩ = {_num(g.get('class_normalized_gain'))} "
            "(share of the possible improvement that was achieved)",
            f"- Effect size d_z = {_num(g['effect_size_dz'])}; paired sign-flip test p = {_p(g['p_value'])}",
            "", "With 5–10 people this shows direction and size, not proof; report it as a pilot.", ""]
    else:
        lines += ["No participant has both a before and an after quiz yet.", ""]
    lines += ["| Participant | Before | After | Follow-up | Gain | Normalized gain |", "|---|---|---|---|---|---|"]
    for r in res["participants"]:
        gain = r.get("gain")
        lines.append(f"| {r['code']} | {_pct(r['pre'])} | {_pct(r['post'])} | {_pct(r['followup'])} | "
                     f"{'-' if gain is None else f'{gain * 100:+.0f}'} | {_num(r.get('normalized_gain'))} |")
    lines += ["", "## Retention (after → follow-up)", ""]
    lines += ([f"- {ret['n']} participants: {_pct(ret['mean_before'])} after the app, {_pct(ret['mean_after'])} "
               f"at the follow-up (change {ret['mean_change'] * 100:+.0f} points, p = {_p(ret['p_value'])})"]
              if ret.get("n") else ["No follow-up quizzes yet."])
    lines += ["", "## Checks", ""]
    lines += [f"- Mean score per form and phase (forms should be about equally hard): "
              + ", ".join(f"{k} {_pct(v)}" for k, v in res["form_means"].items())]
    lines += [f"- \"{DONT_KNOW}\" share: " + ", ".join(f"{PHASE_NAMES[p]} {_pct(v)}" for p, v in res["dont_know_share"].items())]
    if conf.get("n"):
        lines += [f"- Self-rated confidence (1–5): {_num(conf['mean_before'], 1)} before, "
                  f"{_num(conf['mean_after'], 1)} after (n = {conf['n']})"]
    lines += ["", "## Per chapter (share correct)", "", "| Chapter | Before | After | Follow-up |", "|---|---|---|---|"]
    for ch, cells in res["per_chapter"].items():
        lines.append(f"| {ch} | {_pct(cells.get('pre'))} | {_pct(cells.get('post'))} | {_pct(cells.get('followup'))} |")
    fb = res["feedback"]
    lines += ["", "## Feedback", ""]
    if fb["n"]:
        lines += ["| Statement | n | Mean (1–5) | Agree (4–5) |", "|---|---|---|---|"]
        lines += [f"| {x['statement']} | {x['n']} | {_num(x['mean'], 1)} | {_pct(x['agree_share'])} |" for x in fb["likert"]]
        lines += ["", "Parts used: " + (", ".join(f"{k} {v}" for k, v in fb["parts_used"].items()) or "-")]
        for q, answers in fb["open"].items():
            lines += ["", f"**{q}**", ""] + ([f"- {a}" for a in answers] or ["- (none)"])
    else:
        lines += ["No feedback forms yet."]
    if res["warnings"]:
        lines += ["", "## Warnings", ""] + [f"- {w}" for w in res["warnings"]]
    return "\n".join(lines) + "\n"


def main(argv: Optional[List[str]] = None) -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("files", nargs="+", type=Path, help="CSV exports and/or paper-scoring sheets")
    p.add_argument("--forms", type=Path, default=PILOT_DIR / "forms.json")
    p.add_argument("--participants", type=Path, default=PILOT_DIR / "participants.csv")
    p.add_argument("--out", type=Path, default=REPORT_DIR)
    args = p.parse_args(argv)
    res = analyze(args.files, load_forms(args.forms), load_participants(args.participants))
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "pilot_results.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    (args.out / "pilot_results.md").write_text(report_markdown(res), encoding="utf-8")
    for w in res["warnings"]:
        print("warning:", w, file=sys.stderr)
    print(args.out / "pilot_results.md")


if __name__ == "__main__":
    main()

"""Audit of the frozen V3.1 training rows (standard library only; V3.1 is read, never written).

    python handover/team_dataset_work/tools/audit_v31.py            # from the repository root

Writes to handover/team_dataset_work/audit/:
  v31_audit.json            figures quoted in TEAM_DATASET_PLAN.md
  v31_row_decisions.csv     one line per V3.1 row: proposed decision, reason, group, who works on it
  family_rows_<member>.csv  every V3.1 row of the families a member corrects (a model correction covers its whole family)
  coverage_targets.csv      one line per learning objective: rows today, floor, rows still needed
  coverage_change.csv       the same figures if all proposed label corrections were confirmed, and without the exclusion candidates

audit/v31_metadata_corrections.csv holds PROPOSALS for wrong learning objectives. A line counts only when the dataset lead has filled in
confirmed_by; until then every figure uses the labels of V3.1. Rows in audit/v31_quarantine.csv never count as coverage until they are released.

Every decision is a PROPOSAL made by rules. It becomes final only when the dataset lead builds the next version.
"""
import collections
import csv
import hashlib
import json
import re
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEAM = HERE.parent
ROOT = TEAM.parents[1]
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import mathcheck as M  # noqa: E402

OUT = TEAM / "audit"
V31 = TEAM / "private_data/v31/train.jsonl"
TOKENS = ROOT / "experiments/full_evaluation_2026-12-23/analysis/answer_token_counts.json"   # local only; kept in the CSV afterwards
C = collections.Counter

SOLVE = {"calculation", "calculation_mcq", "multi_step_exercise", "exam_exercise", "derivation"}
PROSE = {"concept_explanation", "concept_comparison", "concept_mcq", "misconception_correction", "claim_check", "grounded_answer"}
# The student asked for a short answer, so a short answer is right.
SHORT = {"format:" + x for x in ("answer_line", "brief_answer_line", "json", "json_choice", "letter_and_text", "letter_only", "number_only", "one_sentence")}
# Read by hand: these answers show every state in words or symbols, which a check of numbers cannot see.
SYMBOLIC = {"agreement.check", "agreement.fill", "cky_v3.cell", "cky_v3.count", "cky_v3.complexity", "dependency_v3.oracle", "mha.shape",
            "bpe_apply", "pp_attachment", "EX-BPE", "EX-CKY", "EX-AMB-CAT", "EX-DEC-NUC", "EX-DEP-EVAL"}
# Read by hand: the result is stated although the table that produces it is never shown.
HIDDEN = {"edit_distance", "EX-ED"}
MATH_A = {2, 3, 4, 5, 6, 12}            # Mohammed; the other chapters: Amani
GROUP_OWNER = {"EX-DEC-TEMP": "amani"}   # filed under chapter 5 (softmax), but it belongs to decoding
CODE = {"code_output_prediction", "code_debugging", "code_review", "code_implementation"}
MASK = re.compile(r"\d+(?:[.,]\d+)*")

user = lambda r: r["messages"][1]["content"]
answer = lambda r: r["messages"][2]["content"]
mask = lambda s: MASK.sub("#", s)


def group(r):
    """The template a row comes from: the generator function, or the series of the exercise bank."""
    kind, module = r["origin"]["kind"], r["origin"].get("module") or ""
    if r["task_type"] == "code_output_prediction":
        return r["family"].split(":")[-1]
    if kind in ("v2_generator", "v3_generator"):
        g = module.split(":")[-1]
        m = re.fullmatch(r"FAMILIES\['(\w+)'\]", g)
        return m.group(1) if m else g
    if r["id"].startswith("v3-bank-"):
        name = r["id"][len("v3-bank-"):]
        return name if re.match(r"EX-(QUIZ|FIN)", name) else re.sub(r"-\d+$", "", name)
    return r["family"].split(":")[-1]


def defects(r):
    """Defects of a worked solution. A row that was asked to be short has none."""
    if r["task_type"] not in SOLVE or r["task_type"] == "derivation" or r["structure"] in SHORT:
        return []
    g, a = group(r), answer(r)
    if g in SYMBOLIC or (r["task_type"] == "exam_exercise" and not M.computed_steps(a) and not M.symbolic_jumps(a)):
        return []
    steps, out = M.computed_steps(a), []
    if max((s[0] for s in steps), default=0) >= 3:
        out.append("packed_step")
    if M.symbolic_jumps(a):
        out.append("formula_to_result")
    if not steps:
        out.append("no_computed_step")
    if g in HIDDEN:
        out.append("table_not_shown")
    return out


def label_corrections(rows):
    """({id: proposed lo_ids}, {ids that the dataset lead confirmed}). Stops if a line does not describe the V3.1 row it names."""
    known, out, confirmed = {r["id"]: r for r in rows}, {}, set()
    objectives = {x["lo"] for x in csv.DictReader((OUT / "learning_objectives.csv").open(encoding="utf-8"))}
    for x in csv.DictReader((OUT / "v31_metadata_corrections.csv").open(encoding="utf-8")):
        r, new = known.get(x["id"]), x["lo_ids"].split()
        if (r is None or x["id"] in out or x["lo_ids_in_v31"].split() != r["lo_ids"] or x["chapter_in_v31"] != str(r["chapter"]) or new == r["lo_ids"]
                or x["answer_sha256"] != hashlib.sha256(answer(r).encode("utf-8")).hexdigest() or not new or set(new) - objectives or x["chapter"] != new[0].split(".")[0]):
            raise SystemExit(f"v31_metadata_corrections.csv: the line of {x['id']} does not fit V3.1")
        out[x["id"]] = new
        if x["confirmed_by"].strip():
            confirmed.add(x["id"])
    return out, confirmed


def pages(text):
    out = set()
    for a, b in re.findall(r"(\d+)(?:\s*[-–]\s*(\d+))?", text or ""):
        out |= set(range(int(a), int(b or a) + 1))
    return out


def main():
    rows = [json.loads(x) for x in V31.read_text(encoding="utf-8").splitlines()]
    proposed, confirmed = label_corrections(rows)
    labels = {i: x for i, x in proposed.items() if i in confirmed}
    sys.path.insert(0, str(HERE))
    from validate import quarantined
    blocked = quarantined()
    if blocked - {r["id"] for r in rows}:
        raise SystemExit("v31_quarantine.csv names a row that is not in V3.1")
    decisions_file = OUT / "v31_row_decisions.csv"
    if TOKENS.exists():
        tokens = json.loads(TOKENS.read_text())["qwen3-8b|train"]
    else:
        tokens = {r["id"]: int(r["answer_tokens"]) for r in csv.DictReader(decisions_file.open(encoding="utf-8"))}
    total = sum(tokens.values())
    audit = {"rows": len(rows), "supervised_tokens_qwen3": total, "multi_turn_rows": sum(len(r["messages"]) > 3 for r in rows)}

    audit["task_types"] = {}
    for t, n in C(r["task_type"] for r in rows).most_common():
        rs = [r for r in rows if r["task_type"] == t]
        tk = sum(tokens[r["id"]] for r in rs)
        audit["task_types"][t] = {
            "rows": n, "rows_pct": round(100 * n / len(rows), 1), "tokens": tk, "tokens_pct": round(100 * tk / total, 1),
            "median_tokens": statistics.median(tokens[r["id"]] for r in rs),
            "answers_repeating_another_once_numbers_are_masked": sum(v - 1 for v in C(mask(answer(r)) for r in rs).values())}
    audit["difficulty"] = dict(C(r["difficulty"] for r in rows))
    audit["chapters"] = {str(k): v for k, v in sorted(C(r["chapter"] for r in rows).items())}
    audit["review_status"] = dict(C(r["review"]["status"] for r in rows))
    audit["human_reviewed_rows"] = sum(r["review"]["status"] == "human_reviewed" for r in rows)
    audit["off_syllabus_rows"] = sum(r["enrichment"] for r in rows)
    audit["false_equalities"] = sum(len(M.check_steps(answer(r))) for r in rows)
    solve = [r for r in rows if r["task_type"] in SOLVE]
    steps = [s for r in solve for s in M.computed_steps(answer(r))]
    audit["solutions"] = {
        "rows": len(solve), "short_on_request": sum(r["structure"] in SHORT for r in solve),
        "computed_steps": len(steps), "steps_of_one_operation": sum(s[0] == 1 for s in steps),
        "steps_of_two": sum(s[0] == 2 for s in steps), "steps_of_three_or_more": sum(s[0] >= 3 for s in steps),
        "rows_with_a_defect": sum(bool(defects(r)) for r in solve),
        "rows_by_defect": dict(C(d for r in solve for d in defects(r)))}
    grading = [json.loads(answer(r)) for r in rows if r["task_type"] == "submission_assessment"]
    ratio = [g["earned_score"] / g["total_score"] for g in grading]
    kind = C(r["structure"].split("/")[-1] for r in rows if r["task_type"] == "submission_assessment")
    comments = C(mask(c["comment"]) for g in grading for c in g["criteria_breakdown"])
    audit["grading"] = {"rows": len(grading), "zero": sum(x == 0 for x in ratio), "full": sum(x == 1 for x in ratio), "between_035_and_1": sum(0.35 < x < 1 for x in ratio),
                        "answer_only_submissions": kind["grade-answer-only"],
                        "real_partial_credit": sum(0 < x < 1 for x in ratio) - kind["grade-answer-only"],
                        "comments": sum(comments.values()), "share_of_the_three_most_used_comments_pct": round(100 * sum(n for _, n in comments.most_common(3)) / sum(comments.values()))}
    fb = [r for r in rows if r["task_type"] == "work_feedback"]
    audit["feedback"] = {"rows": len(fb), "same_opening_sentence": C(answer(r)[:50] for r in fb).most_common(1)[0][1]}
    audit["code_output_answers_that_start_with_the_output"] = sum(answer(r).lstrip().startswith("```") for r in rows if r["task_type"] == "code_output_prediction")

    # ------------------------------------------------------------------ one proposed decision per row
    seen, praise, table = C(), set(), []
    for r in rows:
        t, g, d = r["task_type"], group(r), defects(r)
        key = (t, mask(answer(r)))
        seen[key] += 1
        reason, decision, who = "", "preserve", ""
        if r["enrichment"]:
            decision, reason, who = "lead_decision", "topic outside the course slides", "lead"
        elif t == "code_output_prediction":
            decision, reason, who = "correct_by_family", "output_before_trace", "yacine"
        elif t == "code_review":
            decision, reason, who = "correct_by_hand", "same_opening_sentence_no_reason_given", "yacine"
        elif d:
            decision, reason, who = "correct_by_family", "+".join(d), GROUP_OWNER.get(g) or ("mohammed" if r["chapter"] in MATH_A else "amani")
        elif t == "work_feedback" and "correct" in r["structure"] and r["family"] in praise:
            decision, reason, who = "exclusion_candidate", "canned_praise_beyond_one_per_family", "lead"
        elif seen[key] > 2:
            decision, reason, who = "exclusion_candidate", "third_or_later_copy_once_numbers_are_masked", "lead"
        elif t == "misconception_correction":
            decision, reason, who = "correct_by_hand_if_selected", "verdict_without_diagnosis", "amani"
        elif r["review"]["status"] != "automated_verified" and t in PROSE | {"derivation", "exam_exercise", "submission_assessment"}:
            decision, reason, who = "preserve_until_reviewed", "no_person_has_read_it", "lead"
        if t == "work_feedback" and "correct" in r["structure"]:
            praise.add(r["family"])
        table.append({"id": r["id"], "chapter": r["chapter"], "lo_ids": " ".join(r["lo_ids"]), "proposed_lo_ids": " ".join(proposed.get(r["id"], [])), "task_type": t, "group": g, "structure": r["structure"],
                      "difficulty": r["difficulty"], "origin": r["origin"]["kind"], "review_status": r["review"]["status"], "answer_tokens": tokens[r["id"]],
                      "decision": decision, "reason": reason, "worked_on_by": who, "quarantined": "yes" if r["id"] in blocked else ""})
    audit["proposed_decisions"] = dict(C(x["decision"] for x in table))
    write(decisions_file, table)
    write(OUT / "exclusion_candidates.csv", [{**{k: x[k] for k in ("id", "chapter", "task_type", "group", "decision", "reason")}, "lead_verdict": ""} for x in table if x["decision"] in ("exclusion_candidate", "lead_decision")])

    # ------------------------------------------------------------------ worklists: how many model corrections per group
    work = collections.defaultdict(list)
    for x in table:
        if x["decision"] in ("correct_by_family", "correct_by_hand"):
            work[x["worked_on_by"], x["group"] if x["decision"] == "correct_by_family" else x["id"]].append(x)
    lists, audit["model_corrections"] = collections.defaultdict(list), {}
    for (who, g), xs in sorted(work.items(), key=lambda kv: (kv[0][0], kv[1][0]["chapter"], kv[0][1])):
        n = 2 if len(xs) >= 4 and who != "yacine" else 1
        # full, unrequested layouts first: they carry the style of the family
        order = sorted(xs, key=lambda x: (x["structure"].startswith("format"), x["task_type"] == "calculation_mcq", x["id"]))
        for i, x in enumerate(order):
            lists[who].append({"group": g if x["decision"] == "correct_by_family" else x["group"], "write_a_correction": "yes" if i < n else "no (follows by program)", "id": x["id"], "chapter": x["chapter"],
                               "lo_ids": " ".join(labels.get(x["id"], [])) or x["lo_ids"], "task_type": x["task_type"], "structure": x["structure"], "defects": x["reason"]})
    for who, xs in lists.items():
        write(OUT / f"family_rows_{who}.csv", xs)
        audit["model_corrections"][who] = {"groups": len({x["group"] for x in xs}), "rows_covered": len(xs), "corrections_to_write": sum(x["write_a_correction"] == "yes" for x in xs)}

    # ------------------------------------------------------------------ coverage floors
    los = list(csv.DictReader((OUT / "learning_objectives.csv").open(encoding="utf-8")))
    candidates = [json.loads(x) for x in (TEAM / "private/concept_candidates.jsonl").read_text(encoding="utf-8").splitlines()]
    dropped = {x["id"] for x in table if x["decision"] == "exclusion_candidate"}

    def coverage(rows, labels):
        cov = []
        for lo in los:
            mine = [r for r in rows if lo["lo"] in labels.get(r["id"], r["lo_ids"])]
            prose = [r for r in mine if r["task_type"] in PROSE]
            core = bool(lo["historical_exam"].strip(" -")) or lo["kind"] in ("math", "algorithm")
            floor = 8 if core else 6
            need = 0 if lo["lo"] in ("14.5",) else max(floor - len(mine), 4 - len(prose), 0)
            pend = sum(c["lo"] == lo["lo"] for c in candidates)
            usable = int(pend * 0.8)
            cov.append({"lo": lo["lo"], "kind": lo["kind"], "title": lo["title"], "slides": lo["slides"], "core": "yes" if core else "no", "rows_today": len(mine), "concept_rows_today": len(prose),
                        "floor": floor, "rows_needed": need, "candidates_waiting": pend, "candidates_to_review": min(pend, -(-need * 5 // 4)) if need else 0, "new_rows_to_write": max(0, need - usable)})
        return cov

    def total_of(cov):
        return {"objectives": len(cov), "below_floor": sum(c["rows_needed"] > 0 for c in cov), "rows_needed": sum(c["rows_needed"] for c in cov),
                "candidates_to_review": sum(c["candidates_to_review"] for c in cov), "new_rows_to_write": sum(c["new_rows_to_write"] for c in cov)}

    usable_rows = [r for r in rows if r["id"] not in blocked]
    cov, after, strict = coverage(usable_rows, labels), coverage(usable_rows, proposed), coverage([r for r in usable_rows if r["id"] not in dropped], proposed)
    write(OUT / "coverage_targets.csv", cov)
    audit["label_corrections"] = {"proposed": len(proposed), "confirmed_by_the_dataset_lead": len(confirmed)}
    audit["quarantined_rows"] = len(blocked)
    audit["coverage"], audit["coverage_if_all_proposals_are_confirmed"], audit["the_same_without_the_exclusion_candidates"] = map(total_of, (cov, after, strict))
    keys = ("rows_today", "concept_rows_today", "rows_needed", "candidates_to_review", "new_rows_to_write")
    write(OUT / "coverage_change.csv", [{"lo": a["lo"], "title": a["title"], "floor": a["floor"]} | {f"{k}{end}": x[k] for k in keys for x, end in ((a, "_today"), (b, "_if_all_proposals_confirmed"), (c, "_and_without_exclusion_candidates"))}
                                        for a, b, c in zip(cov, after, strict) if any(a[k] != b[k] or b[k] != c[k] for k in keys)])
    (OUT / "v31_audit.json").write_text(json.dumps(audit, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(audit, indent=1, ensure_ascii=False))


def write(path, table):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(table[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(table)


if __name__ == "__main__":
    main()

"""Write contributions as readable text files and turn them into JSONL (Python 3.10+, standard library only). Run from the repository root:

    python handover/team_dataset_work/tools/pack.py start MOH-C01 MOH-C02      create drafts for slots of your assignment file
    python handover/team_dataset_work/tools/pack.py build mohammed             drafts/*.md  ->  corrections/ and extensions/ (JSONL)
    python handover/team_dataset_work/tools/pack.py review amani               review sheets for all rows assigned to Amani
    python handover/team_dataset_work/tools/pack.py candidates                 review sheets for the waiting concept rows (malak)
    python handover/team_dataset_work/tools/pack.py readings amani             the follow-up rows that amani reads, with their questions, in shown/
    python handover/team_dataset_work/tools/pack.py exclude yacine V31_ID REASON "explanation"      propose to leave out a V3.1 row
    python handover/team_dataset_work/tools/pack.py show V31_ID                print a V3.1 row
    python handover/team_dataset_work/tools/pack.py sample [NAME]              dataset lead: list and check the sample templates, or create an empty one

A draft has `key: value` lines (one line each), then sections that start with `=== user ===`, `=== assistant ===` and, for code
rows, `=== program ===`, `=== expected_stdout ===`, `=== buggy_program ===`. Inside a section, write normal text and normal
LaTeX (\\frac, not \\\\frac). Do not edit the JSONL files by hand: the next build overwrites them.

Texts of V3.1 and of rows under review are written to shown/, a folder that stays on your computer. Your files hold @v31_question
and @v31_program in their place, so that there is only one copy of each question: the frozen one.
"""
import datetime
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import pilot
import validate as V  # noqa: E402

SECTIONS = ("user", "assistant", "program", "expected_stdout", "buggy_program")
TODAY = datetime.date.today().isoformat()


v31 = V.load_v31


def dump(rows):
    return "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in rows)


def head(fields):
    return "\n".join(f"{k}: {v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)}" for k, v in fields.items()) + "\n\n"


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    print(path.relative_to(V.ROOT).as_posix())


def parse(path, old):
    fields, sections = V.read_text(path, SECTIONS)
    text = path.read_text(encoding="utf-8")
    row = {"schema_version": V.SCHEMA, "answer_key": {}, "provenance": {}, "original": None, "verification": {}, **fields}
    messages, code = [], {}
    for name, body in sections:
        if name in ("user", "assistant"):
            messages.append({"role": name, "content": body.strip()})
        elif name in code:
            raise ValueError(f"{path.name}: section {name} is given twice")
        else:
            code[name] = body.strip("\n") + "\n"
    if isinstance(row["original"], dict) and row["original"].get("id") in old:
        source = old[row["original"]["id"]]["messages"]
        row["original"]["answer_sha256"] = V.sha(source[2]["content"])
        for name, body in (("question; leave the section user out", source[1]["content"]), ("program; write @v31_program in its place", V.v31_program(old[row["original"]["id"]]))):
            if body.strip() and body.strip() in text:
                raise ValueError(f"{path.name}: holds the text of the V3.1 {name}")
        if messages and messages[0]["role"] == "assistant":        # the question of the original is copied exactly
            messages.insert(0, {"role": "user", "content": "@v31_question"})
    row["messages"] = [{"role": "system", "content": "@" + V.PROMPT_FOR.get(row.get("task_type"), "practice_tutor")}, *messages]
    if code:
        row["code_check"] = code
    order = [k for k in ("schema_version", "id", "slot", "record_type", "task_type", "chapter", "lo_ids", "topic", "structure", "difficulty", "request_style", "messages",
                         "answer_key", "dialogue", "code_check", "provenance", "original", "verification") if k in row]
    return {**{k: row[k] for k in order}, **{k: x for k, x in row.items() if k not in order}}


def build(member):
    folder, old, rows, problems = V.TEAM / "contributions" / member, v31(), [], []
    for path in sorted((folder / "drafts").glob("*.md")):
        try:
            row = parse(path, old)
            if row.get("record_type") not in V.KINDS.values() or row.get("id") != path.stem:
                raise ValueError(f"{path.name}: id must be the file name, and record_type must be correction or extension")
            rows.append(row)
        except ValueError as x:
            problems.append(str(x))
    if problems:
        sys.exit("Nothing was built.\n" + "\n".join(problems))
    if member == "malak":
        pilots = [x for x in rows if x["slot"] in pilot.BY_SLOT]
        rows = [x for x in rows if x["slot"] not in pilot.BY_SLOT]
        target = folder / "extensions/feedback_pilot.jsonl"
        if pilots or target.exists():
            write(target, dump(pilots))
    for name, kind in V.KINDS.items():
        mine = [x for x in rows if x["record_type"] == kind]
        if mine or (folder / name / f"{name}.jsonl").exists():
            write(folder / name / f"{name}.jsonl", dump(mine))
            print(f"  {len(mine)} rows")


def start(slot):
    """A draft with everything the assignment already fixes. For a correction, shown/ gets the question and the old answer."""
    x = V.SLOTS.get(slot)
    if x is None:
        sys.exit(f"{slot} is not in assignments/*.csv")
    if why := V.refused(slot):
        sys.exit(f"{slot} is closed: {why}")
    member, kind, task, letter = x["member"], x["kind"], x["task_type"], slot.split("-")[1][0]
    new_id = pilot.draft_id(slot, member)
    path = V.TEAM / "contributions" / member / "drafts" / f"{new_id}.md"
    if path.exists():
        print(f"{path.name} already exists; it was not touched")
        return
    r = v31().get(x["original_id"])
    if x["original_id"] and r is None:
        sys.exit(f"{slot}: {x['original_id']} is not in V3.1. Tell the dataset lead")
    pages = sorted({p for s in r["sources"] for p in s.get("pdf_pages", [])}) if r else []
    known = V.LABEL_FIX.get(x["original_id"]) or (r["lo_ids"] if r else [])
    objectives = [x["lo"], *(k for k in known if k != x["lo"])]          # the main objective first
    fields = {"id": new_id, "slot": slot, "record_type": kind, "task_type": task, "chapter": int(x["chapter"]), "lo_ids": objectives, "topic": r["topic"] if r else V.LO_TITLES[x["lo"]],
              "structure": r["structure"] if r else task + (":" + x["variant"] if x["variant"] else ""), "difficulty": x["difficulty"],
              "request_style": "format" if r and r["structure"].startswith("format:") else "none"}
    if task in V.CODE:
        fields["answer_key.type"] = "code"
    elif task.endswith("_mcq"):
        fields |= {"answer_key.type": "choice", "answer_key.choice": ""}
    else:
        fields |= {"answer_key.type": "number" if task in V.SOLVE | {"submission_assessment"} else "text", "answer_key.value": ""}
    fields |= {"provenance.author": member, "provenance.created": TODAY, "provenance.method": "human_written", "provenance.ai_tool": None,
               "provenance.sources": [{"doc": f"ch{int(x['chapter']):02d}", "pdf_pages": pages}]}
    if slot in pilot.BY_SLOT:
        fields["structure"] = task
    if r:
        fields |= {"original.id": x["original_id"], "original.defects": x["defects"].split("+"), "original.change": ""}
    if task == "tutoring_dialogue":
        fields |= {"dialogue.student_state": x["variant"], "dialogue.misconception": "", "dialogue.depends_on_earlier_turn": ""}
    fields |= {"verification.status": "draft", "verification.author_check": "", "verification.notes": ""}
    text, program, printed = head(fields) + f"# TASK: {x['task']}\n", "", ""
    if r:
        q = r["messages"][1]["content"]
        text += f"# The question and the V3.1 answer are in shown/{new_id}.txt. The build step adds the question.\n\n=== assistant ===\n\n"
        program = "@v31_program"
        printed = "".join(re.findall(r"```text\n(.*?)```", q, re.S)[:1]) if task == "code_review" else ""
    elif slot in pilot.BY_SLOT:
        text += "\n=== user ===\n" + pilot.FRAMES[letter] + pilot.SUFFIX[letter] + "\n\n=== assistant ===\n"
    else:
        text += "\n=== user ===\n\n=== assistant ===\n" * (2 if task == "tutoring_dialogue" else 1)
    if task in V.CODE:
        text += f"\n=== program ===\n{program}\n=== expected_stdout ===\n{printed}" + ("\n=== buggy_program ===\n" if task == "code_debugging" else "")
    write(path, text)
    if r:
        show(new_id, "V3.1 row " + x["original_id"], q, r["messages"][2]["content"])


def show(name, first, question, answer):
    write(V.SHOWN / f"{name}.txt", f"{first}\nSolve the question yourself and write down your result BEFORE you read the answer.\n\n--- QUESTION\n{question}\n\n\n\n--- ANSWER\n{answer}\n")


def readings(me):
    """The new answers on the branch, joined with the V3.1 questions from the private files."""
    source = V.TEAM / "contributions" / me / "readings" / f"readings_{me}.jsonl"
    if not source.exists():
        sys.exit("There are no follow-up rows for you yet")
    text = "Solve each question yourself and write down your result BEFORE you read the answer.\n"
    for x in map(json.loads, source.read_text(encoding="utf-8").strip().split("\n")):
        if V.READER.get(x["id"]) != me:
            sys.exit(f"{x['id']} is not assigned to {me}")
        text += f"\n{'=' * 90}\n{x['id']}\n\n--- QUESTION\n{v31()[x['id']]['messages'][1]['content']}\n\n\n\n--- NEW ANSWER\n{x['answer']}\n"
    write(V.SHOWN / f"readings_{me}.txt", text)


def review(me):
    """One sheet per finished row of the partner, and its text in shown/. A sheet whose row has changed is renewed; one that still fits is not touched."""
    authors = {V.SLOTS[s]["member"] for s, reviewer in V.REVIEWER.items() if reviewer == me}
    n = 0
    for source in sorted(p for author in authors for kind in V.KINDS
                         for p in (V.TEAM / "contributions" / author / kind).glob("*.jsonl")):
        for x in map(json.loads, source.read_text(encoding="utf-8").strip().split("\n") if source.exists() and source.stat().st_size else []):
            if V.REVIEWER.get(x["slot"]) != me or x["provenance"]["author"] == me or V.refused(x["slot"]):
                continue
            if not V.ID.fullmatch(x["id"]):
                sys.exit("Invalid contribution ID. Validate before generating reviews.")
            V.resolve(x, v31())
            path, before = V.TEAM / "contributions" / me / "reviews" / f"{x['id']}.md", ""
            if x["verification"].get("status") != "author_checked":
                continue
            if x["slot"] in pilot.BY_SLOT:
                write(V.SHOWN / me / (x["slot"] + ".txt"), V.question(x) + "\n")
            turns = x["messages"][1:]
            extra = "".join(f"\n--- {k}\n{t}" for k, t in (x.get("code_check") or {}).items())
            show(x["id"], "Row " + x["id"], turns[0]["content"], turns[1]["content"] + "".join(f"\n\n--- {t['role'].upper()}\n{t['content']}" for t in turns[2:])
                 + extra + "\n\n--- KEY, SOURCES, CHECK BY THE AUTHOR\n" + json.dumps({k: x[k] for k in ("answer_key", "provenance", "original", "verification")}, ensure_ascii=False, indent=1))
            if path.exists():
                old, _ = V.read_text(path, ())
                if old.get("row_sha256") == V.row_sha(x):
                    continue
                before = f"# Your review of the earlier version: {old.get('decision') or 'none'}. {old.get('notes') or ''}\n\n"
            fields = {"id": x["id"], "row_sha256": V.row_sha(x), "reviewer": me, "date": "", "decision": "", "independent_answer": ""} | {f"checks.{c}": False for c in V.CHECKS} | {"notes": ""}
            write(path, head(fields) + before + f"# Question and answer: shown/{x['id']}.txt. Solve the question before you read the answer.\n")
            n += 1
    print(f"{n} new or refreshed sheets for {me}")


def candidates():
    if not V.wave_open("malak", 2):
        sys.exit("The decisions belong to wave 2, which has not been opened by the dataset lead")
    for i, x in V.candidate_rows().items():
        path = V.TEAM / "contributions/malak/candidates" / f"{i}.md"
        show(i, f"Objective {x['lo']}. Pages named by its author: {x['cited_pages']}. Automatic remarks: {x['auto_flags'] or 'none'}", x["question"], x["answer"])
        if not path.exists():
            fields = {"id": i, "answer_sha256": V.sha(x["answer"]), "reviewer": "malak", "date": "", "decision": "", "checked_pages": ""} | {f"checks.{c}": False for c in V.CANDIDATE_CHECKS} | {"notes": ""}
            write(path, head(fields) + f"# Question and answer: shown/{i}.txt\n\n=== corrected_answer ===\n\n")


def exclude(member, original, reason, explanation):
    r = v31().get(original) or sys.exit(f"{original} is not in V3.1")
    path = V.TEAM / "contributions" / member / "exclusions/exclusions.jsonl"
    lines = path.read_text(encoding="utf-8") if path.exists() else ""
    if f'"original_id": "{original}"' in lines:
        sys.exit(f"{original} is already in {path.name}")
    if reason not in V.EXCLUSION_REASONS:
        sys.exit(f"REASON must be one of {', '.join(sorted(V.EXCLUSION_REASONS))}")
    write(path, lines + dump([{"schema_version": V.SCHEMA, "original_id": original, "answer_sha256": V.sha(r["messages"][2]["content"]), "reason": reason, "explanation": explanation,
                               "proposed_by": member, "date": TODAY, "decision": "proposed"}]))


# name: (record_type, task_type, needed for the pilot)
SAMPLES = {"correction_math": ("correction", "calculation", True), "correction_belief": ("correction", "misconception_correction", True), "correction_trace": ("correction", "code_output_prediction", True),
           "correction_code_review": ("correction", "code_review", True), "extension_exercise": ("extension", "multi_step_exercise", True), "extension_concept": ("extension", "concept_explanation", True),
           "extension_grounded": ("extension", "grounded_answer", True), "extension_dialogue": ("extension", "tutoring_dialogue", True), "extension_code": ("extension", "code_implementation", True),
           "extension_debugging": ("extension", "code_debugging", True), "extension_grading": ("extension", "submission_assessment", False), "review": ("review", "", True), "candidate_decision": ("decision", "", False)}
SAMPLE_DIR = V.TEAM / "SAMPLE_TEMPLATES"


def new_sample(name):
    """The empty shape of a sample template. Its content is written by the dataset lead."""
    kind, task, _ = SAMPLES[name]
    path = SAMPLE_DIR / f"{name}.md"
    if path.exists():
        sys.exit(f"{path.name} exists; it was not touched")
    if kind == "review":
        fields = {"id": "", "row_sha256": "", "reviewer": "lead", "date": "", "decision": "", "independent_answer": ""} | {f"checks.{c}": False for c in V.CHECKS} | {"notes": ""}
        return write(path, head(fields) + "# id: the id of the sample template that this sheet reviews, for example sample-correction_math; `pack.py sample` prints its row_sha256\n")
    if kind == "decision":
        fields = {"id": "sample-candidate", "answer_sha256": "", "reviewer": "lead", "date": "", "decision": "fix", "checked_pages": ""} | {f"checks.{c}": False for c in V.CANDIDATE_CHECKS} | {"notes": ""}
        return write(path, head(fields) + "=== corrected_answer ===\n\n")
    fields = {"id": f"sample-{name}", "slot": "SAMPLE", "record_type": kind, "task_type": task, "chapter": "", "lo_ids": [], "topic": "", "structure": "", "difficulty": "", "request_style": "none",
              "answer_key.type": "code" if task in V.CODE else "number" if task in V.SOLVE | {"submission_assessment"} else "text"} | ({} if task in V.CODE else {"answer_key.value": ""})
    fields |= {"provenance.author": "lead", "provenance.created": TODAY, "provenance.method": "human_written", "provenance.ai_tool": None, "provenance.sources": []}
    if kind == "correction":
        fields |= {"original.id": "v3-sample", "original.defects": [], "original.change": ""}
    if task == "tutoring_dialogue":
        fields |= {"dialogue.student_state": "stuck", "dialogue.misconception": "", "dialogue.depends_on_earlier_turn": ""}
    fields |= {"verification.status": "draft", "verification.author_check": "", "verification.notes": ""}
    write(path, head(fields) + "=== user ===\n\n=== assistant ===\n\n" * (2 if task == "tutoring_dialogue" else 1)
          + ("=== program ===\n\n=== expected_stdout ===\n\n" if task in V.CODE else "") + ("=== buggy_program ===\n\n" if task == "code_debugging" else ""))


def samples():
    """Check every sample template. Exit code 0 only if all that the pilot needs are there, right, and checked by a person.

    `waits`: the tools find nothing wrong, but a person has not checked and signed it yet. It stays open."""
    rows, unsigned, open_ = {}, set(), 0
    for name, (kind, task, pilot) in SAMPLES.items():
        path, r, waits = SAMPLE_DIR / f"{name}.md", V.Report(), []
        if not path.exists():
            print(f"missing  {name}.md" + ("" if pilot else "  (not needed for the pilot)"))
            open_ += pilot
            continue
        try:
            if kind in ("review", "decision"):
                x, found = V.read_text(path, ("corrected_answer",) if kind == "decision" else ())
                names = V.CHECKS if kind == "review" else V.CANDIDATE_CHECKS
                if x.get("decision") in ("", None) and not any(x["checks"].values()):
                    waits.append("nobody has filled in this sheet yet: a person decides, never a tool")
                elif not V.decided(name, x, names, r):
                    r.e(name, "the decision is missing or not complete")
                elif not all(x["checks"].values()):
                    r.e(name, "a sample shows a finished sheet: every check true")
                if kind == "review" and not waits and (x.get("id") not in set(rows) - unsigned or x.get("row_sha256") != rows[x["id"]] or not str(x.get("independent_answer", "")).strip()):
                    r.e(name, "id must be a sample template that passes, row_sha256 the value printed for it, and independent_answer your own result")
                if kind == "decision" and (x.get("decision") != "fix" and not waits or not dict(found).get("corrected_answer", "").strip() or not str(x.get("checked_pages") or "").strip()):
                    r.e(name, "show the decision fix, with checked_pages, notes and a corrected_answer")
            else:
                row = parse(path, {})
                V.check_row(row, name, None, {}, r, sample=True)
                if row.get("id") != f"sample-{name}" or (row.get("record_type"), row.get("task_type")) != (kind, task):
                    r.e(name, f"must keep id sample-{name}, record_type {kind} and task_type {task}")
                if row["verification"].get("status") == "draft":
                    waits.append("verification.status must be author_checked: a person checks every line first")
                    r.warnings = [w for w in r.warnings if "still a draft" not in w]
                close = [k for k, s in V.SLOTS.items() if s["kind"] == kind == "extension" and s["task_type"] == task and s["lo"] in row["lo_ids"]]
                if close:
                    r.w(name, f"same kind of task and same objective as {', '.join(close)}: compare the topics")
                match, other = V.v31_questions().match(V.question(row))
                if match:
                    r.e(name, f"{match} as {other}: a sample must not repeat V3.1")
                if task in V.CODE and not r.errors:
                    V.check_code(row, name, r)
                if task == "submission_assessment" and not r.errors:
                    g = json.loads(row["messages"][2]["content"])
                    if not 0.35 <= g["earned_score"] / g["total_score"] <= 0.95:
                        r.e(name, "show partial credit: 35 to 95 % of the points")
                if not r.errors:
                    rows[row["id"]] = V.row_sha(row)
                    unsigned |= {row["id"]} if waits else set()
        except (ValueError, KeyError, TypeError, AttributeError, IndexError) as x:
            r.e(name, repr(x))
        print(f"{'ERROR  ' if r.errors else 'waits  ' if waits else 'ok     '}  {name}.md" + (f"  row_sha256 {rows['sample-' + name]}" if f"sample-{name}" in rows else ""))
        print("".join(f"         {x}\n" for x in r.errors + waits + r.warnings), end="")
        open_ += pilot and bool(r.errors or waits)
    print(f"{open_} templates still open for the pilot")
    return bool(open_)


def main():
    a = sys.argv[1:]
    sys.stdout.reconfigure(encoding="utf-8")
    command = a[0] if a else ""
    if command == "review" and len(a) == 2 and a[1] in V.REVIEWERS:
        review(a[1])
    elif command in ("build", "readings") and len(a) == 2 and a[1] in V.MEMBERS:
        {"build": build, "readings": readings}[command](a[1])
    elif command == "start" and len(a) > 1:
        for slot in a[1:]:
            start(slot)
    elif a == ["sample"]:
        return samples()
    elif command == "sample" and len(a) == 2 and a[1] in SAMPLES:
        new_sample(a[1])
    elif a == ["candidates"]:
        candidates()
    elif command == "exclude" and len(a) == 5 and a[1] in V.MEMBERS:
        exclude(*a[1:])
    elif command == "show" and len(a) == 2:
        r = v31().get(a[1]) or sys.exit(f"{a[1]} is not in V3.1")
        print(f"{r['task_type']} | chapter {r['chapter']} | {r['structure']}\n\n--- question\n{r['messages'][1]['content']}\n\n--- answer\n{r['messages'][2]['content']}")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    sys.exit(main())

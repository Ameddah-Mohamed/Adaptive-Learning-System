"""Test validate.py and pack.py on artificial rows, in a temporary copy (standard library only):

    python handover/team_dataset_work/tools/selftest.py

The rows below only exercise the tools. They are NOT examples to imitate and never enter the dataset.
"""
import contextlib
import copy
import csv
import io
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
# Resolve Windows short names before comparing with validate.py's resolved paths.
# TemporaryDirectory retries removal of read-only Git files on Windows.
workspace = tempfile.TemporaryDirectory(prefix="team selftest-é-")
TMP = Path(workspace.name).resolve()
COPY = TMP / "handover/team_dataset_work"
for part in ("tools", "assignments", "audit"):          # only what is on the branch
    shutil.copytree(HERE.parent / part, COPY / part, ignore=shutil.ignore_patterns("__pycache__"))
shutil.copy(HERE.parent / ".gitignore", COPY / ".gitignore")
(COPY / "private_data/v31").mkdir(parents=True)
for name in ("v31/train.jsonl", "v31/nlp_sft_v3_train.jsonl", "malak_candidates.jsonl"):          # from the private ZIP
    if not (HERE.parent / "private_data" / name).exists():
        workspace.cleanup()
        sys.exit(f"private_data/{name} is missing. Put the private ZIP into the project folder and run there: python -m zipfile -e nlp_team_private_v31.zip .")
    shutil.copy(HERE.parent / "private_data" / name, COPY / "private_data" / name)
CLOSED = json.loads((COPY / "assignments/release.json").read_text(encoding="utf-8"))
(COPY / "assignments/release.json").write_text('{"waves": [1, 2, 3], "hold": {}}', encoding="utf-8")          # section 8 tests the real settings
sys.path[:] = [str(COPY / "tools")] + [x for x in sys.path if Path(x or ".").resolve() != HERE]
import pack as P  # noqa: E402
import validate as V  # noqa: E402

assert Path(V.__file__).parent == COPY / "tools"
assert V.V31_ROWS == COPY / "private_data/v31/train.jsonl" and sorted(p.name for p in V.FULL.iterdir()) == ["nlp_sft_v3_train.jsonl", "train.jsonl"]
OLD, TEAM, passed, failed = P.v31(), V.TEAM / "contributions", 0, []
NEW_LINES = lambda p: [V.resolve(json.loads(x), OLD) for x in p.read_text(encoding="utf-8").split("\n") if x]


def expect(name, ok, detail=""):
    global passed
    passed += bool(ok)
    if not ok:
        failed.append(f"{name}: {detail}"[:600])


def call(module, *args):
    """Run a command line in this process: (exit code, everything printed)."""
    out, old = io.StringIO(), sys.argv
    out.reconfigure = lambda **k: None
    sys.argv = [module.__name__, *map(str, args)]
    try:
        with contextlib.redirect_stdout(out):
            code = module.main()
    except SystemExit as x:
        code = x.code
    finally:
        sys.argv = old
    if isinstance(code, str):
        return 1, out.getvalue() + code
    return code or 0, out.getvalue()


def slot(task, member=None, kind="extension", n=0, **more):
    return [k for k, x in V.SLOTS.items() if x["task_type"] == task and x["kind"] == kind and member in (None, x["member"]) and all(x[a] == b for a, b in more.items())][n]


def draft_path(s):
    x = V.SLOTS[s]
    return TEAM / x["member"] / "drafts" / (V.pilot.draft_id(s, x["member"]) + ".md")


def fill(s, sections, **values):
    """Start a draft and fill it in as a member would: values on their lines, then the sections."""
    call(P, "start", s)
    path = draft_path(s)
    top = path.read_text(encoding="utf-8").split("\n===")[0]
    values = {"topic": "Test only", "provenance.sources": '[{"doc": "ch01", "pdf_pages": [1]}]', "verification.status": "author_checked",
              "verification.author_check": "Artificial row, written to test the tools.", **{k.replace("__", "."): v for k, v in values.items()}}
    lines = [f"{line.partition(':')[0]}: {values[line.partition(':')[0]]}" if line.partition(":")[0] in values else line for line in top.split("\n")]
    path.write_text("\n".join(lines) + "\n" + "".join(f"\n=== {a} ===\n{b}\n" for a, b in sections), encoding="utf-8")
    return s


def findings(row):
    r = V.Report()
    try:
        V.check_row(row, "x", None, OLD, r)
    except (KeyError, TypeError, AttributeError, IndexError) as x:
        r.e("x", f"a field has the wrong shape: {x!r}")
    return r


def ends(s):
    return V.final_line(OLD[V.SLOTS[s]["original_id"]]["messages"][2]["content"])


# ------------------------------------------------------------------ 1. every slot can be started, and an empty draft is never accepted
for s in V.SLOTS:
    code, out = call(P, "start", s)
    expect(f"start {s}", code == 0 and draft_path(s).exists(), out)
expect("start twice leaves the draft alone", "not touched" in call(P, "start", next(iter(V.SLOTS)))[1])
expect("start with an unknown slot", call(P, "start", "MOH-X99")[0] == 1)
for m in V.MEMBERS:
    expect(f"build {m}", call(P, "build", m)[0] == 0)
rows = {x["slot"]: x for p in TEAM.glob("*/*/*.jsonl") for x in NEW_LINES(p)}
for s in (k for k, x in V.SLOTS.items() if x["task_type"] == "code_review"):
    r = V.Report()
    V.check_code(rows[s], s, r)
    expect(f"the program filled in for {s} gives the filled-in output", not r.errors, r.errors)
expect("one row per slot", set(rows) == set(V.SLOTS))
for s, x in rows.items():
    expect(f"empty draft {s} is rejected", findings(x).errors)
V31_TEXTS = [t for s, x in V.SLOTS.items() if x["original_id"] for t in (OLD[x["original_id"]]["messages"][1]["content"], OLD[x["original_id"]]["messages"][2]["content"])]


def uploaded_text():
    """Everything a member would push."""
    return "\n".join(p.read_text(encoding="utf-8").replace("\\n", "\n").replace('\\"', '"').replace("\\\\", "\\") for p in TEAM.rglob("*") if p.is_file())


pushed = uploaded_text()
expect("drafts and JSONL files hold no V3.1 text", not any(t.strip() in pushed for t in V31_TEXTS), [t[:60] for t in V31_TEXTS if t.strip() in pushed][:3])
expect("the texts to read are in shown/", all((V.SHOWN / draft_path(s).with_suffix(".txt").name).exists() for s in V.SLOTS if "-C" in s))
shutil.rmtree(TEAM)
shutil.rmtree(V.SHOWN)

# ------------------------------------------------------------------ 2. one complete row of every kind passes
FIX, OUT_FIX, REVIEW_FIX = slot("calculation_mcq", "mohammed", "correction"), slot("code_output_prediction", kind="correction"), slot("code_review", kind="correction")
BELIEF = slot("misconception_correction", kind="correction")
python = lambda code: f"```python\n{code}\n```"
program = lambda s: OLD[V.SLOTS[s]["original_id"]]["messages"][1]["content"].split("```python\n")[1].split("```")[0]
_, printed = V.run(program(OUT_FIX))
# Use the test output from the generated review draft, including when torch is available.
review_output = rows[REVIEW_FIX]["code_check"]["expected_stdout"]
expect("the review fixture includes its printed test result", bool(review_output.strip()))
GRADE = {"earned_score": 2, "total_score": 4, "criteria_breakdown": [{"criterion": "a", "max_points": 2, "points_awarded": 2, "status": "passed", "comment": "Fine."},
         {"criterion": "b", "max_points": 2, "points_awarded": 0, "status": "failed", "comment": "Test only: the second line adds where it should multiply."}], "strengths": ["a"], "weaknesses": ["b"], "actionable_feedback": "Test only."}
GOOD = {
    "solution": fill(slot("multi_step_exercise", "mohammed"), [("user", "TEST ONLY. Add 2 and 3 and multiply the sum by 4."), ("assistant", "$2 + 3 = 5$\n\n$5 \\times 4 = 20$\n\n**Result:** $20$")], answer_key__value=20),
    "correction": fill(FIX, [("assistant", "TEST ONLY.\n\n$1 + 1 = 2$\n\n" + ends(FIX))], answer_key__choice=ends(FIX).split("** ")[1][0], original__change="Test only, nothing real was changed."),
    "belief": fill(BELIEF, [("assistant", "TEST ONLY. No.")], answer_key__value="test only", original__change="Test only, nothing real was changed."),
    "output": fill(OUT_FIX, [("assistant", "TEST ONLY.\n\n```text\n" + printed.strip() + "\n```"), ("program", "@v31_program"), ("expected_stdout", printed)], original__change="Test only, nothing real was changed."),
    "review": fill(REVIEW_FIX, [("assistant", "TEST ONLY. Yes."), ("program", "@v31_program"), ("expected_stdout", review_output)], original__change="Test only, nothing real was changed."),
    "derivation": fill(slot("derivation", "amani"), [("user", "TEST ONLY. Expand (a+b)c."), ("assistant", "$(a+b)c = ac + bc$")], answer_key__value="ac + bc"),
    "concept": fill(slot("concept_explanation", "malak"), [("user", "TEST ONLY. What is a test row?"), ("assistant", "A row that tests a tool.")], answer_key__value="tests a tool"),
    "choice": fill(slot("concept_mcq"), [("user", "TEST ONLY. Pick the second.\n\nA. one\nB. two\nC. three\nD. four"), ("assistant", "The second is two.\n\n**Correct Answer:** B. two")], answer_key__choice="B"),
    "grounded": fill(slot("grounded_answer"), [("user", "### Course material (numbered):\n\n[1] TEST ONLY. A test row tests a tool.\n\n### Student question:\nWhat does it test?"), ("assistant", "A tool [1].")], answer_key__value="a tool"),
    "dialogue": fill(slot("tutoring_dialogue", "amani", variant="stuck"), [("user", "TEST ONLY. I must add 2 and 3 and multiply by 4."), ("assistant", "What do you add first?"), ("user", "It gives 5."), ("assistant", "Yes. $5 \\times 4 = 20$.")],
                     answer_key__type="number", answer_key__value=20, dialogue__depends_on_earlier_turn="the sum 5"),
    "implementation": fill(slot("code_implementation"), [("user", "TEST ONLY. Write double(x)."), ("assistant", python("def double(x):\n    return 2 * x")), ("program", "def double(x):\n    return 2 * x\n\nprint(double(4))"), ("expected_stdout", "8")]),
    "debugging": fill(slot("code_debugging"), [("user", "TEST ONLY. Why wrong?\n" + python("def triple(x):\n    return 2 * x")), ("assistant", "Wrong factor.\n" + python("def triple(x):\n    return 3 * x")),
                      ("program", "def triple(x):\n    return 3 * x\n\nprint(triple(4))"), ("expected_stdout", "12"), ("buggy_program", "def triple(x):\n    return 2 * x\n\nprint(triple(4))")]),
    "grading": fill(slot("submission_assessment", variant="35 to 65 %"), [("user", "TEST ONLY. Grade this."), ("assistant", json.dumps(GRADE))], answer_key__value=2)}
for m in V.MEMBERS:
    code, out = call(P, "build", m)
    expect(f"build complete rows of {m}", code == 0, out)
    code, out = call(V, "--member", m, "--run-code")
    expect(f"complete rows of {m} pass", code == 0, out)
rows = {x["slot"]: x for p in TEAM.glob("*/*/*.jsonl") for x in NEW_LINES(p)}
expect("review stdout survives the round trip", rows[REVIEW_FIX]["code_check"]["expected_stdout"] == review_output)
expect("text survives the round trip", "$5 \\times 4 = 20$" in rows[GOOD["solution"]]["messages"][2]["content"])

# ------------------------------------------------------------------ 3. every rule fires on a row that breaks only that rule


def answer(text):
    return lambda x: x["messages"][-1].update(content=text)


def put(path, new):
    def change(x):
        *keys, last = path.split(".")
        for k in keys:
            x = x[int(k) if isinstance(x, list) else k]
        x[last] = new
    return change


def grade(**new):
    return answer(json.dumps({**GRADE, **new}))


BROKEN = [
    ("solution", answer("$2 + 3 = 6$\n\n**Result:** $20$"), "false equality"),
    ("solution", answer("$2 \\times 4 + 3 \\times 4 = 20$\n\n**Result:** $20$"), "operations in one step"),
    ("solution", answer("$x \\times y + z = 20$\n\n**Result:** $20$"), "result straight after a formula"),
    ("solution", answer("$2 + 3 = 5$\n\nSo it is 20."), "the last line must be"),
    ("solution", answer("$2 + 3 = 5$\n\n**Result:** $21$"), "does not state answer_key.value"),
    ("solution", answer("$2 + 3 = 5\n\n**Result:** 20"), "odd number of $"),
    ("solution", answer("$2 + 3 = 5$, \frac{1}{2}\n\n**Result:** $20$"), "control character"),
    ("solution", answer("\\frac{1}{2}, $2 + 3 = 5$\n\n**Result:** $20$"), "LaTeX outside"),
    ("solution", answer("<think>$2 + 3 = 5$\n\n**Result:** $20$"), "chat token"),
    ("solution", answer("As an AI, $2 + 3 = 5$\n\n**Result:** $20$"), "forbidden phrase"),
    ("solution", answer("```python\nx\n\n**Result:** $20$"), "code block is not closed"),
    ("solution", answer("  "), "is empty"),
    ("solution", put("messages.0.content", "Be nice."), "system message must be exactly"),
    ("solution", lambda x: x["messages"].extend(copy.deepcopy(x["messages"][1:])), "only tutoring_dialogue"),
    ("solution", lambda x: x["messages"].pop(), "roles must be"),
    ("solution", put("slot", "MOH-E99"), "is not in your file"),
    ("solution", put("slot", GOOD["dialogue"]), "is not in your file"),
    ("solution", put("difficulty", "easy"), "difficulty must be"),
    ("solution", lambda x: x.update(difficulty={"beginner": "advanced"}.get(x["difficulty"], "beginner")), "does not fit slot"),
    ("solution", put("task_type", "calculation"), "does not fit slot"),
    ("solution", put("lo_ids", ["99.9"]), "are not all in"),
    ("solution", put("chapter", 14), "must belong to the chapter"),
    ("solution", put("id", "row-1"), "id must look like"),
    ("solution", put("schema_version", "3.0"), "schema_version"),
    ("solution", put("provenance.author", "amani"), "provenance.author must be you"),
    ("solution", put("provenance.method", "ai"), "provenance.method"),
    ("solution", put("provenance.method", "ai_draft_human_edited"), "name the AI tool"),
    ("solution", put("provenance.sources", []), "provenance.sources needs"),
    ("solution", put("provenance.created", "today"), "must be a date"),
    ("solution", put("verification.status", "human_reviewed"), "can only be draft"),
    ("solution", put("verification.author_check", "ok"), "must say how you checked"),
    ("solution", put("answer_key", {}), "answer_key.type must be"),
    ("solution", put("answer_key.value", "20"), "must be a number"),
    ("solution", put("extra", 1), "unknown ['extra']"),
    ("solution", lambda x: x.pop("topic"), "fields missing ['topic']"),
    ("solution", put("topic", ""), "must be filled in"),
    ("solution", put("messages", "text"), "wrong shape"),
    ("solution", put("original", {"id": "x"}), "original must be null"),
    ("correction", put("original.answer_sha256", "0"), "answer_sha256 should be"),
    ("correction", put("original.id", "v3-none"), "is not a V3.1 row"),
    ("correction", put("original.defects", ["ugly"]), "defects must be taken from"),
    ("correction", put("original.change", ""), "must say what you changed"),
    ("correction", put("messages.1.content", "Another question?\nA. 1\nB. 2\nC. 3\nD. 4"), "the question differs from V3.1"),
    ("correction", lambda x: x["messages"][2].update(content=OLD[x["original"]["id"]]["messages"][2]["content"]), "identical to the original"),
    ("correction", lambda x: (x["messages"][2].update(content=x["messages"][2]["content"].replace(f"** {x['answer_key']['choice']}.", "** Z.").replace("Z.", {"A": "B."}.get(x["answer_key"]["choice"], "A.")))), "V3.1 answers"),
    ("output", lambda x: x["messages"][2].update(content="```text\n1\n```\nBecause."), "trace the code first"),
    ("output", lambda x: x["messages"][2].update(content="So:\n```text\nwrong\n```"), "must end with a ```text block"),
    ("output", put("code_check.program", "print(1)"), "not part of code_check.program"),
    ("output", lambda x: x.pop("code_check"), "code rows need"),
    ("debugging", lambda x: x["code_check"].pop("buggy_program"), "needs code_check.buggy_program"),
    ("concept", put("answer_key.value", ""), "expected answer or the key idea"),
    ("choice", answer("**Correct Answer:** C. three"), "with the letter in answer_key.choice"),
    ("choice", put("messages.1.content", "Pick.\nA. one\nB. two\nC. two\nD. four"), "four different options"),
    ("choice", put("messages.1.content", "Pick.\nA. one\nB. Outputs $two$\nC. two\nD. four"), "four different options"),
    ("grounded", answer("A tool [2]."), "must cite the given passages"),
    ("grounded", answer("A tool."), "must cite the given passages"),
    ("grounded", put("messages.1.content", "What is [1]?"), "the question needs ### Course material"),
    ("dialogue", put("messages.2.content", "It is 20. What do you add first?"), "the result appears before the last answer"),
    ("dialogue", lambda x: x["messages"].__delitem__(slice(3, 5)), "2 to 4 student turns"),
    ("dialogue", put("dialogue.student_state", "follow_up"), "does not fit slot"),
    ("dialogue", put("dialogue.depends_on_earlier_turn", ""), "must quote what a later answer"),
    ("dialogue", lambda x: x["dialogue"].update(student_state="wrong_method"), "must name the student's wrong idea"),
    ("grading", answer("2 of 4"), "not valid grading JSON"),
    ("grading", grade(total_score=5), "do not add up"),
    ("grading", grade(strengths=None, extra=1), "missing or extra keys"),
    ("grading", grade(criteria_breakdown=[{**c, "status": "partial"} for c in GRADE["criteria_breakdown"]]), "status should be"),
    ("grading", grade(criteria_breakdown=[GRADE["criteria_breakdown"][0], {**GRADE["criteria_breakdown"][1], "comment": "Wrong."}]), "must name the error and its place"),
    ("grading", put("answer_key.value", 3), "must be the earned score"),
    ("grading", grade(earned_score=4, criteria_breakdown=[GRADE["criteria_breakdown"][0], {**GRADE["criteria_breakdown"][1], "points_awarded": 2, "status": "passed"}]), "asks for a submission that earns"),
]
for kind, change, message in BROKEN:
    row = copy.deepcopy(rows[GOOD[kind]])
    change(row)
    found = findings(row).errors
    expect(f"{kind}: {message}", any(message in x for x in found), found)
for text, message in (("$2 + 3 = 5$ " + "word " * 900 + "\n\n**Result:** $20$", "cautious estimate"), ("It is 20.\n\n**Result:** $20$", "no written step")):
    row = copy.deepcopy(rows[GOOD["solution"]])
    answer(text)(row)
    expect(f"warning: {message}", any(message in x for x in findings(row).warnings))

# rounding must not raise a false alarm
for text in ("$1 / 3 = 0.333$", "$1/3 \\approx 0.33$", "$0.333 \\times 3 = 1.0$", "$60{,}000 / 2 = 30{,}000$", "$\\ln(0.5) = -0.693$", "$3 - 5 = -2$", "$0.0002 = 2 \\times 10^{-4}$", "$(-2)^2 = 4$", "$P(a) = 0.5$", "costs \\$5"):
    row = copy.deepcopy(rows[GOOD["solution"]])
    answer(text + "\n\n**Result:** $20$")(row)
    expect(f"no false alarm: {text}", not findings(row).errors, findings(row).errors)

# ------------------------------------------------------------------ 4. rules that need the whole file, programs, broken input
box = TMP / "box"
box.mkdir()


def file(*lines, name="rows.jsonl"):
    (box / name).write_text("".join((x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)) + "\n" for x in lines), encoding="utf-8")
    return box / name


one, other = rows[GOOD["solution"]], copy.deepcopy(rows[GOOD["solution"]])
other.update(id=other["id"][:-3] + "998", slot=slot("multi_step_exercise", "mohammed", n=1))
known = copy.deepcopy(other)
known["messages"][1]["content"] = OLD[V.SLOTS[FIX]["original_id"]]["messages"][1]["content"]
near = copy.deepcopy(other)
near["messages"][1]["content"] = OLD[V.SLOTS[FIX]["original_id"]]["messages"][1]["content"].replace("9", "8", 1)
written = copy.deepcopy(rows[GOOD["correction"]])
expect("the program puts the question back", written["messages"][1]["content"] == OLD[written["original"]["id"]]["messages"][1]["content"])
half = copy.deepcopy(other)
half["messages"][1]["content"] = "TEST ONLY. @v31_question"
for name, path, message in (
        ("V3.1 text written out", file(written, name="v.jsonl"), "is written out"), ("placeholder in a new row", file(half, name="w.jsonl"), "may only stand for the unchanged question"),
        ("same id", file(one, one), "id already used"), ("same slot", file(one, one, name="b.jsonl"), "is already used in"), ("same question", file(one, other, name="c.jsonl"), "the question already exists"),
        ("question of V3.1", file(known, name="d.jsonl"), "the question already exists: v3-"), ("broken JSON", file('{"id": 1,', name="e.jsonl"), "not valid JSON"), ("a list", file("[1]", name="f.jsonl"), "one JSON object")):
    code, out = call(V, path)
    expect(name, code == 1 and message in out, out)
expect("question of V3.1 with other numbers", "the question already exists" in (t := call(V, file(near, name="g.jsonl"))[1]) or "same wording" in t, t)
three = []
for i in range(3):
    x = copy.deepcopy(rows[GOOD["solution"]])
    x.update(id=x["id"][:-3] + f"99{i}", slot=slot("multi_step_exercise", "mohammed", n=i))
    x["messages"][1]["content"] = f"TEST ONLY. {'red blue green'.split()[i]} question number {i}."
    x["messages"][2]["content"] = "We first write down all the given numbers here. $2 + 3 = 5$\n\n**Result:** $20$"
    three.append(x)
expect("repeated opening", "open with the same words" in (t := call(V, file(*three, name="h.jsonl"))[1]), t)
line = copy.deepcopy(one)
line["messages"][1]["content"] += "\u2028\u0085TEST"
expect("unusual line separators", call(V, file(line, name="i.jsonl"))[0] == 0)
for name, change, message in (("wrong output", {"expected_stdout": "9\n"}, "does not give expected_stdout"), ("crash", {"program": "def double(x):\n    return 2 * x\n\nraise SystemExit(3)"}, "does not give expected_stdout (failed)"),
                              ("exception", {"program": "def double(x):\n    return 2 * x\n\n1/0"}, "ZeroDivisionError"), ("missing library", {"program": "def double(x):\n    return 2 * x\n\nimport no_such_library"}, "NOT EXECUTED")):
    x = copy.deepcopy(rows[GOOD["implementation"]])
    x["code_check"].update(change)
    t = call(V, file(x, name="k.jsonl"), "--run-code")[1]
    expect(f"program: {name}", message in t, t)
x = copy.deepcopy(rows[GOOD["debugging"]])
x["code_check"]["buggy_program"] = x["code_check"]["program"]
expect("program: bug without effect", "already gives the expected output" in call(V, file(x, name="l.jsonl"), "--run-code")[1])
expect("program: endless loop", V.run("while True: pass", 1)[0] == "timeout")
expect("UTF-8 and CRLF subprocess output", V.run("print('é €')\r\nprint('✓')\r\n") == ("ok", "é €\n✓\n"))
expect("program: accents", V.run("print('é → ü')")[1].strip() == "é → ü")

path = draft_path(GOOD["solution"])
whole = path.read_text(encoding="utf-8")
for name, text, message in (("unknown section", whole.replace("=== assistant ===", "=== asistant ==="), "unknown section"), ("no colon", "hello\n" + whole, "expected `key: value`"),
                            ("broken list", whole.replace('"pdf_pages": [1]', '"pdf_pages": [1 2]'), "brackets, quotes or commas"), ("key twice", "topic: again\n" + whole, "given twice"), ("wrong id", whole.replace("id: team", "id: tem", 1), "id must be the file name")):
    path.write_text(text, encoding="utf-8")
    code, out = call(P, "build", "mohammed")
    expect(f"draft with {name}", code == 1 and message in out, out)
fix = draft_path(OUT_FIX)
kept = fix.read_text(encoding="utf-8")
for name, text in (("program", kept.replace("@v31_program", program(OUT_FIX))), ("question", kept.replace("=== assistant ===", "=== user ===\n" + OLD[V.SLOTS[OUT_FIX]["original_id"]]["messages"][1]["content"] + "\n=== assistant ==="))):
    fix.write_text(text, encoding="utf-8")
    code, out = call(P, "build", V.SLOTS[OUT_FIX]["member"])
    expect(f"draft with the V3.1 {name} pasted in", code == 1 and "holds the text of the V3.1" in out, out)
fix.write_text(kept, encoding="utf-8")
missing = V.SLOTS[FIX]["original_id"]
parked = OLD.pop(missing)
draft_path(FIX).rename(TMP / "parked.md")
expect("a row that is not in V3.1", "not in V3.1" in call(P, "start", FIX)[1] and "not in V3.1" in call(P, "show", missing)[1])
(TMP / "parked.md").rename(draft_path(FIX))
OLD[missing] = parked
path.write_bytes(b"\xef\xbb\xbf" + whole.replace("\n", "\r\n").encode())
expect("draft saved by Windows Notepad", call(P, "build", "mohammed")[0] == 0 and call(V, "--member", "mohammed")[0] == 0)
path.write_text(whole, encoding="utf-8")
call(P, "build", "mohammed")

# ------------------------------------------------------------------ 5. reviews, candidates, exclusions, export


def sheet(path, answer_text=None, **values):
    values = {k.replace("__", "."): v for k, v in values.items()}
    top, sep, rest = path.read_text(encoding="utf-8").partition("\n===")
    top = "\n".join(f"{x.partition(':')[0]}: {values[x.partition(':')[0]]}" if x.partition(":")[0] in values else x for x in top.split("\n"))
    text = top + sep + rest
    path.write_text(text if answer_text is None else text.replace("=== corrected_answer ===\n", f"=== corrected_answer ===\n{answer_text}\n"), encoding="utf-8")


good = {"date": "2026-12-28", "decision": "accept", "independent_answer": "20"} | {f"checks.{c}": "true" for c in V.CHECKS}
for m in V.REVIEWERS:
    expect(f"review sheets of {m}", call(P, "review", m)[0] == 0)
reviews = sorted((TEAM / "amani/reviews").glob("*.md"))
expect("one sheet per finished row", len(list(TEAM.glob("*/reviews/*.md"))) == len(GOOD))
text = (V.SHOWN / f"{reviews[0].stem}.txt").read_text(encoding="utf-8")
expect("the question stands before the answer", "BEFORE you read the answer" in text and text.index("--- QUESTION") < text.index("--- ANSWER"))
expect("the sheet itself holds neither", "$5 \\times 4" not in "".join(p.read_text(encoding="utf-8") for p in reviews))
pushed = uploaded_text()
expect("built rows hold no V3.1 question", not any(OLD[V.SLOTS[s]["original_id"]]["messages"][1]["content"].strip() in pushed for s in V.SLOTS if "-C" in s))
expect("built rows hold no V3.1 program", program(OUT_FIX).strip() not in pushed and program(REVIEW_FIX).strip() not in pushed)
target = TEAM / "amani/reviews" / draft_path(GOOD["solution"]).name
blank = target.read_text(encoding="utf-8")
count = lambda *a: call(V, *a)[1]
expect("an empty sheet accepts nothing", " 0 accepted" in count())
for name, change, message in (("no own answer", {**good, "independent_answer": ""}, "needs your own independent_answer"), ("a check is false", {**good, "checks.judged_by_me_not_by_an_ai": "false"}, "every check set to true"), ("unknown decision", {**good, "decision": "yes"}, "decision must be"),
                              ("no date", {**good, "date": ""}, "date must be"), ("fix without notes", {**good, "decision": "fix"}, "say in notes"), ("other reviewer", {**good, "reviewer": "malak"}, "reviewer must be"), ("stale", {**good, "row_sha256": "0"}, "changed after this review")):
    sheet(target, **change)
    t = count()
    expect(f"review: {name}", message in t and " 0 accepted" in t, t)
    target.write_text(blank, encoding="utf-8")
wrong = TEAM / "yacine/reviews" / target.name
wrong.write_text(blank.replace("reviewer: amani", "reviewer: yacine"), encoding="utf-8")
sheet(wrong, **good)
expect("review by the wrong person", "you are not the reviewer" in (t := count()) and " 0 accepted" in t, t)
wrong.unlink()
for p in TEAM.glob("*/reviews/*.md"):
    sheet(p, **good)
expect("complete reviews are accepted", f" {len(GOOD)} accepted" in (t := count()) and " 0 errors" in t, t)
draft = path.read_text(encoding="utf-8")
path.write_text(draft.replace("Add 2 and 3", "First add 2 and 3"), encoding="utf-8")
call(P, "build", "mohammed")
expect("an edit voids the review", "changed after this review" in (t := count()) and f" {len(GOOD) - 1} accepted" in t, t)
call(P, "review", "amani")
expect("the sheet is renewed and remembers", "earlier version: accept" in target.read_text(encoding="utf-8") and f" {len(GOOD) - 1} accepted" in count())
path.write_text(draft.replace("status: author_checked", "status: draft"), encoding="utf-8")
call(P, "build", "mohammed")
sheet(target, **good, row_sha256=V.row_sha(P.parse(path, OLD)))
expect("a draft cannot be accepted", "still a draft and cannot be accepted" in (t := count()), t)
path.write_text(draft, encoding="utf-8")
call(P, "build", "mohammed")
sheet(target, **good, row_sha256=V.row_sha(P.parse(path, OLD)))

call(P, "candidates")
sheets = sorted((TEAM / "malak/candidates").glob("*.md"))
expect("a sheet per candidate", len(sheets) == len(V.candidate_rows()))
expect("candidate sheets hold no text of the row", not any(c["answer"].strip() in uploaded_text() for c in V.candidate_rows().values()))
yes = {"date": "2026-12-28", "checked_pages": "ch01 p1"} | {f"checks.{c}": "true" for c in V.CANDIDATE_CHECKS}
sheet(sheets[0], **yes, decision="accept")
sheet(sheets[1], "TEST ONLY.", **yes, decision="fix", notes="test only, nothing was wrong")
sheet(sheets[2], **yes, decision="reject", notes="test only, nothing was wrong")
expect("candidate decisions", "decided   3" in (t := count("--progress")) and " 0 errors" in t, t)
keep = sheets[3].read_text(encoding="utf-8")
for name, values, message in (("fix without text", {**yes, "decision": "fix", "notes": "test only, nothing was wrong"}, "corrected_answer is filled in for fix"), ("accept without pages", {**yes, "decision": "accept", "checked_pages": ""}, "give checked_pages"),
                              ("another text", {**yes, "decision": "accept", "answer_sha256": "0"}, "does not belong to this candidate")):
    sheet(sheets[3], **values)
    expect(f"candidate: {name}", message in (t := count()), t)
    sheets[3].write_text(keep, encoding="utf-8")

call(P, "exclude", "yacine", V.SLOTS[FIX]["original_id"], "duplicate", "Test only: this row was not really judged.")
excluded = TEAM / "yacine/exclusions/exclusions.jsonl"
expect("exclusion", excluded.exists() and " 0 errors" in count())
expect("exclusion twice", call(P, "exclude", "yacine", V.SLOTS[FIX]["original_id"], "duplicate", "again")[0] == 1)
expect("exclusion with an unknown reason", call(P, "exclude", "yacine", V.SLOTS[BELIEF]["original_id"], "boring", "Test only")[0] == 1)
text = excluded.read_text(encoding="utf-8")
excluded.write_text(text.replace('"proposed"', '"excluded"'), encoding="utf-8")
expect("exclusions stay proposals", "decision must be proposed" in count())
expect("no export while there are errors", "nothing exported" in count("--export", TMP / "no") and not (TMP / "no").exists())
excluded.write_text(text, encoding="utf-8")

code, out = call(V, "--export", TMP / "out")
load = lambda name: [json.loads(x) for x in (TMP / "out" / name).read_text(encoding="utf-8").split("\n") if x]
corrections, extensions, chosen = load("corrections.jsonl"), load("extensions.jsonl"), load("candidates.jsonl")
expect("export", code == 0 and len(corrections) == sum("-C" in s for s in GOOD.values()) and len(extensions) == sum("-E" in s for s in GOOD.values()) and len(chosen) == 2 and len(load("proposed_exclusions.jsonl")) == 1, out)
expect("export names the replaced rows", all(x["replaces"]["id"] in OLD for x in corrections) and not any("replaces" in x for x in extensions))
expect("export holds the full system prompt", all(x["messages"][0]["content"] in V.PROMPTS.values() for x in corrections + extensions + chosen))
expect("export uses the corrected candidate", any(x["messages"][2]["content"] == "TEST ONLY." for x in chosen))

# ------------------------------------------------------------------ 6. the frozen files; quarantine; label proposals
expect("no follow-up rows yet", call(P, "readings", "amani")[0] != 0)
some = next(k for k, me in V.READER.items() if me == "amani")
(TEAM / "amani/readings").mkdir(parents=True, exist_ok=True)
(TEAM / "amani/readings/readings_amani.jsonl").write_text(json.dumps({"id": some, "answer": "TEST ONLY."}) + "\n", encoding="utf-8")
code, out = call(P, "readings", "amani")
shown = (V.SHOWN / "readings_amani.txt").read_text(encoding="utf-8")
expect("the follow-up text holds the question, then the new answer", not code and 0 < shown.index(OLD[some]["messages"][1]["content"]) < shown.index("TEST ONLY."), out)
expect("the frozen files are recognised", call(V, "--frozen")[0] == 0)
for path in (V.V31_ROWS, V.FULL / "nlp_sft_v3_train.jsonl", V.CANDIDATES):
    kept = path.read_bytes()
    path.write_bytes(kept + b"\n")
    code, out = call(V, "--frozen")
    expect(f"a changed frozen file is an error: {path.name}", code == 1 and "CHANGED" in out and "differs from the frozen file" in out, out)
    path.write_bytes(kept)
kept = V.V31_ROWS.read_bytes()
V.V31_ROWS.unlink()
expect("a missing frozen file is an error", call(V, "--frozen")[0] == 1)
V.V31_ROWS.write_bytes(kept)
if shutil.which("git"):
    git = lambda *a: subprocess.run(["git", "-C", str(COPY), *a], capture_output=True, text=True, encoding="utf-8", errors="replace")
    git("init", "-q")
    expect("private files outside Git are no error", call(V, "--frozen")[0] == 0)
    git("add", "-A", ".")
    staged = git("ls-files").stdout
    expect("git add leaves out the private files", "tools/validate.py" in staged and not any(x in staged for x in ("private_data", "shown/", "train.jsonl", "malak_candidates")), staged)
    for name in ("elsewhere/train.jsonl", "contributions/amani/nlp_sft_v3_train.jsonl", "malak_candidates.jsonl", "nlp_team_private_v31.zip", "contributions/malak/nlp_team_private_v31 (1).zip"):
        expect(f"Git ignores a copy in another place: {name}", git("check-ignore", name).returncode == 0)
    for name in ("contributions/amani/corrections/corrections.jsonl", "contributions/malak/candidates/x.md", "contributions/malak/reviews/x.md", "contributions/malak/drafts/x.md"):
        expect(f"Git keeps contributions: {name}", git("check-ignore", name).returncode == 1)
    git("add", "-f", "private_data/v31/train.jsonl")
    code, out = call(V, "--member", "amani")
    expect("a private file forced into Git is an error", code == 1 and "a private file is in Git" in out, out)
    shutil.rmtree(COPY / ".git", ignore_errors=True)
expect("V3.1 is complete and holds training rows only", len(OLD) == 2005 and all(x["split"] == "train" for x in OLD.values()))
expect("V3.1 holds the row of every slot", {x["original_id"] for x in V.SLOTS.values() if x["original_id"]} <= set(OLD))
plain = {x["id"]: x["messages"] for x in map(json.loads, (V.FULL / "nlp_sft_v3_train.jsonl").read_text(encoding="utf-8").strip().split("\n"))}
expect("both files of V3.1 hold the same rows", plain == {i: x["messages"] for i, x in OLD.items()})

line = {"id": "x", "status": "released", "corrected_by": "amani", "corrected_in": "team-amani-fix-004", "verified_by": "mohammed", "verified_on": "2026-12-28"}
expect("a corrected and verified row leaves the quarantine", V.quarantined([line]) == set())
for name, change in (("not released", {"status": "quarantined"}), ("nobody corrected it", {"corrected_by": ""}), ("no place of the correction", {"corrected_in": ""}), ("nobody verified it", {"verified_by": ""}),
                     ("verified by its own author", {"verified_by": "Amani "}), ("no date", {"verified_on": ""})):
    expect(f"quarantine: {name}", V.quarantined([{**line, **change}]) == {"x"})
held = load("quarantined_v31_rows.jsonl")
expect("the export lists every quarantined row", {x["id"] for x in held} == V.quarantined() and all(x["use_only"] == ("the accepted correction" if x["id"] in {c["replaces"]["id"] for c in corrections} else "nothing") for x in held), held)
expect("a label correction counts only with a name", all(x["confirmed_by"].strip() for x in csv.DictReader((V.TEAM / "audit/v31_metadata_corrections.csv").open(encoding="utf-8")) if x["id"] in V.LABEL_FIX))
proposals = V.TEAM / "audit/v31_metadata_corrections.csv"
lines = list(csv.DictReader(proposals.open(encoding="utf-8")))
expect("an unconfirmed label changes no slot", all(V.SLOTS[s]["lo"] in OLD[V.SLOTS[s]["original_id"]]["lo_ids"] for s in V.SLOTS if V.SLOTS[s]["original_id"] and V.SLOTS[s]["original_id"] not in V.LABEL_FIX))

read = list(csv.DictReader((V.TEAM / "assignments/readings.csv").open(encoding="utf-8")))
follow = {x["id"]: m for m in ("mohammed", "amani", "yacine") for x in csv.DictReader((V.TEAM / f"audit/family_rows_{m}.csv").open(encoding="utf-8")) if x["write_a_correction"] != "yes"}
expect("every row that follows a model has one reader", len(read) == len(follow) == 289 and {x["id"] for x in read} == set(follow))
expect("nobody reads rows made after the own model", all(x["reader"] in V.MEMBERS and x["reader"] != x["author_of_the_model"] == follow[x["id"]] for x in read))
expect("all Yacine slots routed", [sum(s.startswith("YAC-") and me == m for s, me in V.REVIEWER.items())
                                    for m in ("lead", "amani", "mohammed")] == [77, 12, 14])
expect("readings handed over", [list(V.READER.values()).count(m) for m in V.MEMBERS] == [113, 88, 88, 0])
expect("pilot slots have independent reviewers", all(V.REVIEWER[s] == "amani" for s in V.pilot.BY_SLOT))
expect("no self reviews", all(V.SLOTS[s]["member"] != me for s, me in V.REVIEWER.items()))

# ------------------------------------------------------------------ 7. sample templates (artificial content, in the temporary copy)
P.SAMPLE_DIR.mkdir(exist_ok=True)
code, out = call(P, "sample")
expect("missing templates are listed", code == 1 and out.count("missing") == len(P.SAMPLES), out)
CONTENT = {"correction_math": "solution", "correction_belief": "concept", "correction_trace": "output", "correction_code_review": "review", "extension_exercise": "solution", "extension_concept": "concept", "extension_grounded": "grounded",
           "extension_dialogue": "dialogue", "extension_code": "implementation", "extension_debugging": "debugging", "extension_grading": "grading"}
code_text = "a = 2\nprint(a + a)"


def fill_sample(name, values, body):
    path = P.SAMPLE_DIR / f"{name}.md"
    top = path.read_text(encoding="utf-8").split("\n===")[0]
    top = "\n".join(f"{x.partition(':')[0]}: {values[x.partition(':')[0]]}" if x.partition(":")[0] in values else x for x in top.split("\n"))
    path.write_text(top + "\n" + body, encoding="utf-8")


for name, kind in CONTENT.items():
    expect(f"empty template {name}", call(P, "sample", name)[0] == 0)
    x = rows[GOOD[kind]]
    turns = [(m["role"], m["content"] + " Again." * (m["role"] == "user" and x["task_type"] != "submission_assessment")) for m in x["messages"][1:]]
    program_parts = [(k, x["code_check"][k]) for k in ("program", "expected_stdout", "buggy_program") if k in x.get("code_check", {})]
    if name == "correction_trace":
        turns, program_parts = [("user", "TEST ONLY.\n" + python(code_text)), ("assistant", "TEST ONLY. It adds.\n\n```text\n4\n```")], [("program", code_text), ("expected_stdout", "4")]
    if name == "correction_code_review":
        turns, program_parts = [("user", "TEST ONLY. Right?\n" + python(code_text)), ("assistant", "TEST ONLY. Yes.")], [("program", code_text), ("expected_stdout", "4")]
    fill_sample(name, {"chapter": x["chapter"], "lo_ids": json.dumps(x["lo_ids"]), "topic": "Test only", "structure": "test", "difficulty": "beginner", "answer_key.value": x["answer_key"].get("value"), "answer_key.type": x["answer_key"]["type"],
                       "provenance.sources": '[{"doc": "ch01", "pdf_pages": [1]}]', "original.defects": '["packed_step"]', "original.change": "Test only, nothing real changed.",
                       "dialogue.depends_on_earlier_turn": "the sum 5", "verification.status": "author_checked", "verification.author_check": "Artificial row, written to test the tools."},
                "".join(f"\n=== {a} ===\n{b}\n" for a, b in turns + program_parts))
code, out = call(P, "sample")
expect("complete templates pass", out.count("ok     ") == len(CONTENT) and "2 missing" not in out, out)
mark = out.split("correction_math.md  row_sha256 ")[1].split()[0]
yes = {"date": "2026-12-28", "decision": "accept", "independent_answer": "20", "row_sha256": mark, "id": "sample-correction_math"} | {f"checks.{c}": "true" for c in V.CHECKS}
call(P, "sample", "review")
fill_sample("review", yes, "")
code, out = call(P, "sample")
expect("only the templates of wave 2 may be missing", code == 0 and "0 templates still open" in out, out)
call(P, "sample", "candidate_decision")
fill_sample("candidate_decision", {**yes, "decision": "fix", "id": "sample-candidate", "checked_pages": "ch01 p1", "notes": "test only, nothing was wrong"}, "\n=== corrected_answer ===\nTEST ONLY.\n")
code, out = call(P, "sample")
expect("all templates pass", code == 0 and out.count("ok     ") == len(P.SAMPLES), out)
expect("a template is not overwritten", call(P, "sample", "review")[0] == 1)
path = P.SAMPLE_DIR / "correction_math.md"
kept = path.read_text(encoding="utf-8")
for name, a, b, message in (("wrong step", "$2 + 3 = 5$", "$2 + 3 = 6$", "false equality"), ("a slot", "slot: SAMPLE", "slot: MOH-C01", "slot: SAMPLE"), ("another V3.1 row", "v3-sample", V.SLOTS[FIX]["original_id"], "original.id: v3-sample"),
                            ("only a draft", "author_checked", "draft", "must be author_checked"), ("changed after the review", "Add 2 and 3", "First add 2 and 3", "row_sha256 the value")):
    path.write_text(kept.replace(a, b), encoding="utf-8")
    code, out = call(P, "sample")
    expect(f"template: {name}", code == 1 and message in out, out)
path.write_text(kept.replace(kept.split("=== user ===\n")[1].split("\n===")[0], OLD["v3-calc-cosine-" + next(k for k in OLD if k.startswith("v3-calc-cosine-")).rsplit("-", 1)[1]]["messages"][1]["content"] + "\n"), encoding="utf-8")
expect("template: repeats V3.1", "a sample must not repeat V3.1" in (t := call(P, "sample")[1]), t)
path.write_text(kept, encoding="utf-8")

# a sample that nobody has signed waits, and an unsigned one cannot carry a review
path.write_text(kept.replace("author_checked", "draft"), encoding="utf-8")
code, out = call(P, "sample")
expect("an unsigned sample waits and stays open", code == 1 and "waits    correction_math.md" in out and "ERROR    correction_math.md" not in out, out)
expect("an unsigned sample cannot be the reviewed one", "ERROR    review.md" in out, out)
path.write_text(kept.replace("author_checked", "draft").replace("$2 + 3 = 5$", "$2 + 3 = 6$"), encoding="utf-8")
code, out = call(P, "sample")
expect("a wrong step in an unsigned sample is an error", "ERROR    correction_math.md" in out and "false equality" in out, out)
path.write_text(kept, encoding="utf-8")
program = P.SAMPLE_DIR / "extension_code.md"
kept_program = program.read_text(encoding="utf-8")
program.write_text(kept_program.replace("author_checked", "draft").replace("=== expected_stdout ===\n", "=== expected_stdout ===\nwrong "), encoding="utf-8")
out = call(P, "sample")[1]
expect("the program of an unsigned sample is run", "ERROR    extension_code.md" in out, out)
program.write_text(kept_program, encoding="utf-8")
sheet = P.SAMPLE_DIR / "review.md"
kept_sheet = sheet.read_text(encoding="utf-8")
sheet.write_text("\n".join("decision: " if x.startswith("decision:") else x.replace(": true", ": false") if x.startswith("checks.") else x for x in kept_sheet.split("\n")), encoding="utf-8")
code, out = call(P, "sample")
expect("an empty review sheet waits", code == 1 and "waits    review.md" in out and "1 templates still open" in out, out)
sheet.write_text(kept_sheet, encoding="utf-8")

# samples are neither training rows nor work of a member
expect("all samples are complete again", call(P, "sample")[0] == 0)
for old in (TMP / "with", TMP / "without"):
    shutil.rmtree(old, ignore_errors=True)
with_samples = (call(V, "--progress"), call(V, "--export", TMP / "with"))
P.SAMPLE_DIR.rename(TMP / "samples")
without = (call(V, "--progress"), call(V, "--export", TMP / "without"))
(TMP / "samples").rename(P.SAMPLE_DIR)
files = {d: {p.name: p.read_text(encoding="utf-8") for p in (TMP / d).glob("*")} for d in ("with", "without")}
expect("samples do not change the progress", with_samples[0] == without[0], with_samples[0])
expect("samples do not enter the export", with_samples[1][0] == 0 and files["with"] and files["with"] == files["without"] and "sample-" not in str(files["with"]), with_samples[1])
for name in CONTENT:
    row = P.parse(P.SAMPLE_DIR / f"{name}.md", {})
    expect(f"sample {name} is refused as a contribution", "slot 'SAMPLE' is not in your file" in str(findings(row).errors) and "provenance.author must be you" in str(findings(row).errors), findings(row).errors)

# Exercise the paired pilot with synthetic student work. It must stay separate from the original extensions.
import lead_review
for s, x in V.pilot.BY_SLOT.items():
    tag = s[4]
    target = x["variant"].split()[1]
    text = ["blue plum", "navy plum and fruit", "yellow melon", "gold melon and juice",
            "green apple", "lime fruit and apple"][int(s[-1])-1]
    text = ("letters " if tag == "F" else "counts ") + text
    answer = text + " was the test input"
    key = target + ": test only"
    if tag == "G":
        key = int(target[0])
        parts = [dict(criterion=str(j), max_points=1, points_awarded=int(j < key),
                      status="passed" if j < key else "failed", comment="Artificial test comment that explains the error in this place.") for j in range(4)]
        answer = json.dumps(dict(GRADE, earned_score=key, criteria_breakdown=parts))
    fill(s, [("user", V.pilot.FRAMES[tag]+text+V.pilot.SUFFIX[tag]), ("assistant", answer)], answer_key__value=key)
expect("paired drafts build separately", call(P, "build", "malak")[0] == 0)
f = TEAM / "malak/extensions/feedback_pilot.jsonl"
pairs = NEW_LINES(f)
expect("all paired submissions validate", (t := call(V, "--member", "malak"))[0] == 0 and len(pairs) == 12, t)
bad = copy.deepcopy(pairs[-1])
bad["messages"][2]["content"] = json.dumps(GRADE)
expect("reject wrong pilot breakdown", "four one-point" in str(findings(bad).errors))
bad = copy.deepcopy(pairs[0])
bad["answer_key"]["value"] = "incorrect: different label"
expect("reject wrong pilot verdict", "assigned verdict" in str(findings(bad).errors))
call(P, "review", "lead")
call(P, "review", "amani")
expect("only Amani gets the pilot sheets", all(
    (TEAM / "amani/reviews" / (x["id"]+".md")).exists() and
    not (TEAM / "lead/reviews" / (x["id"]+".md")).exists() for x in pairs))
queue = lead_review.prepare()
expect("lead queue retains only Yacine", len(queue) == 77 and all(x[1].startswith("YAC-") for x in queue))
expect("blind file omits answer", all((V.SHOWN/"amani"/(x["slot"]+".txt")).read_text(encoding="utf-8").strip()==V.question(x) for x in pairs))
expect("other reader cannot open Amani's assigned batch", call(P, "readings", "mohammed")[0]!=0)
for s in V.pilot.BY_SLOT:
    draft_path(s).unlink()
    (TEAM / "amani/reviews" / draft_path(s).name).unlink()
call(P, "build", "malak")

# ------------------------------------------------------------------ 8. closed waves and slots, with the settings the dataset lead made
for s, x in V.SLOTS.items():
    V.RELEASE.update(CLOSED)
    opened = CLOSED["waves"] + CLOSED.get("member_waves", {}).get(x["member"], [])
    closed = int(x["wave"]) not in opened or s in CLOSED["hold"]
    path = draft_path(s)
    path.unlink(missing_ok=True)
    code, out = call(P, "start", s)
    expect(f"start {s} when closed={closed}", (code == 1 and "is closed" in out and not path.exists()) if closed else (code == 0 and path.exists()), out)
V.RELEASE.update({"waves": [1], "member_waves": {"malak": [2]}, "hold": {}})
expect("only Malak receives the extra wave", all(
    bool(V.refused(s)) == (x["member"] != "malak") for s, x in V.SLOTS.items() if x["wave"] == "2"))
expect("member wave opens candidate sheets", call(P, "candidates")[0] == 0)
V.RELEASE.pop("member_waves")
expect("closed wave blocks submitted decisions", "candidate decisions require wave 2" in call(V, "--member", "malak")[1])
expect("the decisions wait for wave 2", call(P, "candidates")[0] == 1)
sleeping = copy.deepcopy(rows[GOOD["solution"]])
sleeping["slot"] = next(s for s, x in V.SLOTS.items() if x["wave"] == "3" and x["member"] == "mohammed" and x["task_type"] == "multi_step_exercise")
expect("a row for a closed wave is an error", "wave 3 has not been opened" in str(findings(sleeping).errors), findings(sleeping).errors)
V.RELEASE.update({"waves": [1, 2, 3], "hold": {sleeping["slot"]: "waits for permission"}})
expect("a row for a slot on hold is an error", "waits for permission" in str(findings(sleeping).errors), findings(sleeping).errors)
if 3 not in CLOSED["waves"]:
    expect("42 exercises of wave 3 are closed", sum(x["wave"] == "3" for x in V.SLOTS.values()) == 42)

readonly = TMP / "read-only"
readonly.touch()
readonly.chmod(0o444)
workspace.cleanup()
expect("temporary tree including read-only files is gone", not TMP.exists())
print("\n".join(["FAILED  " + x for x in failed] + [f"{passed} checks passed, {len(failed)} failed"]))
sys.exit(bool(failed))

"""Validate team contributions (Python 3.10+, standard library only). Run from the repository root:

    python handover/team_dataset_work/tools/validate.py --member mohammed            check every file of one member
    python handover/team_dataset_work/tools/validate.py path/to/file.jsonl           check single files
    ... --run-code                                                                   also run the programs of code rows (read them first!)
    ... --frozen                                                                     check that the files from the private ZIP are complete and unchanged
    ... --progress                                                                   show which assigned slots are written and accepted
    ... --export DIR                                                                 dataset lead: accepted rows, one file per kind, in training format

Exit code 0 means: no errors. Warnings have to be read and either fixed or explained in `verification.notes`.
A pass says that the form is right and that no arithmetic contradiction was found. It does not say that the content is right.
"""
import argparse
import collections
import csv
import functools
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEAM = HERE.parent
ROOT = TEAM.parents[1]
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import pilot
import mathcheck as M  # noqa: E402

SCHEMA = "team-1.0"
M.REL_TOL = 0.002          # stricter than the 1 % used when V3.1 was built; rounding of written decimals is still allowed for
MEMBERS = ("mohammed", "amani", "yacine", "malak")
REVIEWERS = (*MEMBERS, "lead")
SHOWN = TEAM / "shown"              # stays on your computer: texts of V3.1 rows and of rows under review, for reading
PRIVATE = TEAM / "private_data"     # from the private ZIP; Git ignores the folder, and it must never be published
FULL = PRIVATE / "v31"              # V3.1, frozen: 2,005 training rows
V31_ROWS = FULL / "train.jsonl"
CANDIDATES = PRIVATE / "malak_candidates.jsonl"
if missing := [p.relative_to(ROOT).as_posix() for p in (V31_ROWS, CANDIDATES) if not p.exists()]:
    sys.exit(f"Missing: {', '.join(missing)}. Put the private ZIP into the project folder and run there: python -m zipfile -e nlp_team_private_v31.zip .")
FROZEN = {TEAM / k: x["sha256"] for k, x in json.loads((TEAM / "audit/frozen_files.json").read_text(encoding="utf-8"))["files"].items()}
RELEASE = json.loads((TEAM / "assignments/release.json").read_text(encoding="utf-8"))
PROMPTS = json.loads((HERE / "system_prompts.json").read_text(encoding="utf-8"))
SOLVE = {"calculation", "calculation_mcq", "multi_step_exercise", "exam_exercise"}
CONCEPT = {"concept_explanation", "concept_comparison", "concept_mcq", "misconception_correction", "claim_check"}
CODE = {"code_output_prediction", "code_debugging", "code_review", "code_implementation"}
TASKS = SOLVE | CONCEPT | CODE | {"derivation", "hint", "work_feedback", "submission_assessment", "grounded_answer", "grounded_redirect", "tutoring_dialogue"}
PROMPT_FOR = {"submission_assessment": "grader", "code_debugging": "code_diagnostic", "code_review": "code_diagnostic", "grounded_answer": "course_tutor", "grounded_redirect": "course_tutor"}
STATES = {"stuck", "wrong_method", "follow_up", "changed_question"}
METHODS = {"human_written", "ai_draft_human_edited", "program_generated"}
DEFECTS = {"packed_step", "formula_to_result", "no_computed_step", "table_not_shown", "output_before_trace", "canned_text", "verdict_without_diagnosis",
           "wrong_answer", "unclear_question", "unsupported_statement", "bad_formatting"}
EXCLUSION_REASONS = {"duplicate", "canned_text", "wrong_content", "off_syllabus", "unclear_question", "unsupported_statement"}
KINDS = {"corrections": "correction", "extensions": "extension"}
STYLES = {"none", "detail", "brief", "format"}
FIELDS = {"schema_version", "id", "record_type", "task_type", "chapter", "lo_ids", "topic", "structure", "difficulty", "request_style", "messages",
          "answer_key", "provenance", "original", "verification", "slot"}
OPTIONAL = {"dialogue", "code_check"}
DATE = re.compile(r"20\d\d-\d\d-\d\d")
ID = re.compile(r"team-(mohammed|amani|yacine|malak)-[a-z]+-\d{3}")
FORBIDDEN = re.compile(r"as an AI\b|language model trained by|\bour (?:project|dataset|pipeline)\b|\bV3\.1\b|benchmark item|2025[-–/ ]+(?:20)?26 exam", re.I)
SEQUENCE_LIMIT = 1152          # tokens per row in the present training configuration


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def published():
    """Private files that Git would publish: the folders are ignored, but `git add -f` gets past that."""
    p = subprocess.run(["git", "-C", str(TEAM), "ls-files", "--", "private_data", "shown", "private"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.stdout.split("\n")[:-1] if p.returncode == 0 else []


def tokens(text):
    """Estimated length for the Qwen3 tokenizer: a fit on the 2,005 answers of V3.1. The true length was at most 18 % higher (1 % of the long answers: more than 14 %)."""
    return (1.27 * len(re.findall(r"\d", text)) + 0.73 * len(re.findall(r"[^\W\d_]+", text)) + 0.06 * len(re.findall(r"[^\W\d_]", text))
            + 0.77 * len(re.findall(r"[^\w\s]|_", text)) + 0.64 * text.count("\n"))


def row_sha(row):
    """What a reviewer signs: every field except the author's verification notes."""
    return sha(json.dumps({k: v for k, v in row.items() if k != "verification"}, ensure_ascii=False, sort_keys=True))


HEADING = re.compile(r"^===\s*(.*?)\s*===[ \t]*$", re.M)


def value(text, where=""):
    try:
        return json.loads(text)
    except ValueError:
        if text[:1] in ("[", "{"):
            raise ValueError(f"{where}: brackets, quotes or commas are wrong in {text}") from None
        return text


def read_text(path, sections):
    """A draft or review file: `key: value` lines, then `=== name ===` sections. Returns (fields, [(name, text)])."""
    parts = HEADING.split(path.read_text(encoding="utf-8-sig"))
    fields = {}
    for n, line in enumerate(parts[0].splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        name, sep, rest = line.partition(":")
        if not sep:
            raise ValueError(f"{path.name}, line {n}: expected `key: value`; every value has to stay on one line")
        target, keys = fields, name.strip().split(".")
        for k in keys[:-1]:
            if not isinstance(target.get(k), dict):
                target[k] = {}
            target = target[k]
        if keys[-1] in target:
            raise ValueError(f"{path.name}, line {n}: {name.strip()} is given twice")
        target[keys[-1]] = value(rest.strip(), f"{path.name}, line {n}")
    found = list(zip(parts[1::2], parts[2::2]))
    for name, _ in found:
        if name not in sections:
            raise ValueError(f"{path.name}: unknown section === {name} ===; allowed: {', '.join(sections)}")
    return fields, found


def slots():
    out = {}
    for m in MEMBERS:
        path = TEAM / "assignments" / f"{m}.csv"
        if path.exists():
            out |= {x["slot"]: {**x, "member": m} for x in csv.DictReader(path.open(encoding="utf-8"))}
    return out


SLOTS = slots()
with (TEAM / "assignments/reviews.csv").open(encoding="utf-8") as f:
    routes = list(csv.DictReader(f))
REVIEWER = {x["slot"]: x["reviewer"] for x in routes}
if (len(routes) != len(SLOTS) or REVIEWER.keys() != SLOTS.keys()
        or any(x["author"] != SLOTS[x["slot"]]["member"] or x["reviewer"] == x["author"]
               or x["reviewer"] not in REVIEWERS for x in routes)):
    sys.exit("assignments/reviews.csv needs exactly one independent reviewer per slot")
with (TEAM / "assignments/readings.csv").open(encoding="utf-8") as f:
    reading_rows = list(csv.DictReader(f))
READER = {x["id"]: x["reader"] for x in reading_rows}
if len(READER) != len(reading_rows) or any(x["reader"] not in MEMBERS or x["reader"] == x["author_of_the_model"] for x in reading_rows):
    sys.exit("Each follow-up reading needs one independent reader")


def wave_open(member, wave):
    return wave in RELEASE["waves"] or wave in RELEASE.get("member_waves", {}).get(member, [])


def refused(slot):
    """Why this slot must not be written yet, or an empty string. The dataset lead opens waves and slots in assignments/release.json."""
    if slot in RELEASE["hold"]:
        return RELEASE["hold"][slot]
    wave = int(SLOTS[slot]["wave"])
    return "" if wave_open(SLOTS[slot]["member"], wave) else f"wave {wave} has not been opened by the dataset lead"


def v31_program(row):
    """The program shown in a V3.1 question. A review question also shows a test, which belongs to the program."""
    blocks = re.findall(r"```python\n(.*?)```", row["messages"][1]["content"], re.S)
    return "\n".join(blocks if row["task_type"] == "code_review" else blocks[:1])


def resolve(row, v31):
    """Contributions never hold the text of V3.1, only @v31_question and @v31_program. Put the text in, on this computer."""
    o = row.get("original")
    old = v31.get(o.get("id")) if isinstance(o, dict) else None
    if old and isinstance(row.get("messages"), list):
        for m in row["messages"]:
            if isinstance(m, dict) and m.get("content") == "@v31_question":
                m["content"] = old["messages"][1]["content"]
        c = row.get("code_check")
        if isinstance(c, dict) and isinstance(c.get("program"), str):
            c["program"] = c["program"].replace("@v31_program", v31_program(old))
    return row


# A corrected learning objective is a proposal until the dataset lead has put a name into confirmed_by.
LABEL_FIX = {x["id"]: x["lo_ids"].split() for x in csv.DictReader((TEAM / "audit/v31_metadata_corrections.csv").open(encoding="utf-8")) if x["confirmed_by"].strip()}
QUARANTINE = list(csv.DictReader((TEAM / "audit/v31_quarantine.csv").open(encoding="utf-8")))
LO_TITLES = {x["lo"]: x["title"] for x in csv.DictReader((TEAM / "audit/learning_objectives.csv").open(encoding="utf-8"))}


def words(text):
    return re.findall(r"[^\W_]+", text.lower())


def numbers(text):
    return collections.Counter(re.findall(r"\d+(?:[.,]\d+)*", text))


def mark(text):
    """A short fingerprint. Questions are compared by these."""
    return hashlib.blake2b(text.encode("utf-8"), digest_size=5).hexdigest()


def entry(text, label):
    w = words(text)
    return {"id": label, "triples": sorted({mark(" ".join(g)) for g in zip(w, w[1:], w[2:])}), "numbers": {mark(label + " " + k): n for k, n in sorted(numbers(text).items())}, "text": mark(" ".join(w))}


class Index:
    """Finds questions with the same wording (rule of the V3.1 builder: at least 78 % shared word triples)."""

    def __init__(self):
        self.items, self.inverted = [], collections.defaultdict(list)

    def add(self, e):
        for g in e["triples"]:
            self.inverted[g].append(len(self.items))
        self.items.append(e)

    def match(self, text):
        grams = entry(text, "")["triples"]
        hits = collections.Counter(i for g in grams for i in self.inverted.get(g, ()))
        for i, n in hits.most_common(3):
            e = self.items[i]
            if 2 * n >= 0.78 * (len(grams) + len(e["triples"])):
                me = entry(text, e["id"])
                mine, nums = collections.Counter(me["numbers"]), collections.Counter(e["numbers"])
                same = me["text"] == e["text"] or not (mine - nums) or not (nums - mine)
                return ("same question" if same else "same wording, other numbers"), e["id"]
        return None, None


@functools.lru_cache(1)
def load_v31():
    return {x["id"]: x for x in map(json.loads, V31_ROWS.read_text(encoding="utf-8").strip().split("\n"))}


@functools.lru_cache(1)
def v31_questions():
    index = Index()
    for i, x in load_v31().items():
        index.add(entry(question(x), i))
    return index


def quarantined(lines=None):
    """V3.1 rows that must not be used. A row leaves only when one person corrected it and ANOTHER one solved it and signed."""
    return {x["id"] for x in (QUARANTINE if lines is None else lines)
            if not (x["status"] == "released" and x["corrected_by"].strip() and x["corrected_in"].strip() and x["verified_by"].strip() and x["verified_by"].strip().lower() != x["corrected_by"].strip().lower() and DATE.fullmatch(x["verified_on"]))}


class Report:
    def __init__(self):
        self.errors, self.warnings, self.notes = [], [], []

    def e(self, where, text):
        self.errors.append(f"ERROR   {where}: {text}")

    def w(self, where, text):
        self.warnings.append(f"warning {where}: {text}")


def question(row):
    return next((m["content"] for m in row["messages"] if m["role"] == "user"), "")


def final_line(text):
    lines = [x for x in text.strip().splitlines() if x.strip()]
    return lines[-1] if lines else ""


def stated(value, text, tolerance=None):
    """Does `text` state `value`, allowing for the rounding that is shown?"""
    text = re.sub(r"(?<=\d)(?:\{,\}|,)(?=\d{3}\b)", "", text)
    for m in re.finditer(r"(-?\d+(?:\.(\d+))?)(?:\s*\\times\s*10\^\{?(-?\d+)\}?)?", text):
        power = 10.0 ** int(m.group(3) or 0)
        unit = 0.51 * 10.0 ** -len(m.group(2) or "") * power
        if abs(float(m.group(1)) * power - value) <= max(tolerance or 0, unit if m.group(2) or m.group(3) else 1e-9):
            return True
    return False


def bare(option):
    """An option without its decoration: `Outputs (0,0) → 0` and `(0,0) → 0` say the same."""
    return re.sub(r"[\s$]|\\approx|≈|\.$", "", re.sub(r"^\s*(?:outputs?|the|an?)\b", "", option.lower()))


def check_row(row, where, member, v31, r, sample=False):
    """`sample`: a sample template of the dataset lead. It has no slot, and its original is only an illustration."""
    missing, unknown = FIELDS - set(row), set(row) - FIELDS - OPTIONAL
    if missing or unknown:
        r.e(where, f"fields missing {sorted(missing)}, unknown {sorted(unknown)}")
        return
    t, msgs = row["task_type"], row["messages"]
    if row["schema_version"] != SCHEMA:
        r.e(where, f"schema_version must be {SCHEMA}")
    m = ID.fullmatch(str(row["id"]))
    if not m and not sample:
        r.e(where, "id must look like team-mohammed-math-001")
    if t not in TASKS:
        r.e(where, f"unknown task_type {t}")
        return
    if row["record_type"] not in KINDS.values():
        r.e(where, "record_type must be correction or extension")
    if row["difficulty"] not in ("beginner", "intermediate", "advanced"):
        r.e(where, "difficulty must be beginner, intermediate or advanced")
    if row["request_style"] not in STYLES:
        r.e(where, f"request_style must be one of {sorted(STYLES)}")
    if not row["lo_ids"] or any(x not in LO_TITLES for x in row["lo_ids"]):
        r.e(where, f"lo_ids {row['lo_ids']} are not all in audit/learning_objectives.csv")
    elif row["lo_ids"][0].split(".")[0] != str(row["chapter"]):
        r.e(where, "the first lo_id must belong to the chapter")
    if not str(row["topic"]).strip() or not str(row["structure"]).strip():
        r.e(where, "topic and structure must be filled in")

    s = SLOTS.get(row["slot"])
    if sample:
        if row["slot"] != "SAMPLE" or row["provenance"].get("author") != "lead":
            r.e(where, "a sample template has slot: SAMPLE and provenance.author: lead")
    elif s is None or (m and s["member"] != m.group(1)):
        r.e(where, f"slot {row['slot']!r} is not in your file assignments/<name>.csv")
    else:
        wrong = [k for k, a, b in (("record_type", s["kind"], row["record_type"]), ("task_type", s["task_type"], t), ("original.id", s["original_id"], (row["original"] or {}).get("id", "")),
                                   ("lo_ids", s["lo"], s["lo"] if s["lo"] in row["lo_ids"] or s["kind"] == "correction" else ""), ("difficulty", s["difficulty"], row["difficulty"]),
                                   ("dialogue.student_state", s["variant"] if t == "tutoring_dialogue" else "", (row.get("dialogue") or {}).get("student_state", ""))) if a != b]
        if wrong:
            r.e(where, f"does not fit slot {row['slot']}: {', '.join(wrong)}")
        if why := refused(row["slot"]):
            r.e(where, f"slot {row['slot']} is closed: {why}")

    # provenance and honesty of the status
    p, v = row["provenance"], row["verification"]
    if not sample and p.get("author") not in MEMBERS or (m and p.get("author") != m.group(1)) or (member and p.get("author") != member):
        r.e(where, "provenance.author must be you, and must match the id and the folder")
    if p.get("method") not in METHODS:
        r.e(where, f"provenance.method must be one of {sorted(METHODS)}")
    if p.get("method") == "ai_draft_human_edited" and not p.get("ai_tool"):
        r.e(where, "name the AI tool in provenance.ai_tool")
    if not DATE.fullmatch(str(p.get("created", ""))):
        r.e(where, "provenance.created must be a date such as 2026-12-28")
    if not p.get("sources") or any(not s.get("doc") or not s.get("pdf_pages") for s in p["sources"]):
        r.e(where, "provenance.sources needs a document and PDF pages, for example {\"doc\": \"ch04\", \"pdf_pages\": [31, 32]}")
    if v.get("status") not in ("draft", "author_checked"):
        r.e(where, "verification.status can only be draft or author_checked; a review is recorded by the reviewer in a review file")
    if v.get("status") == "draft":
        r.w(where, "still a draft: it will not be accepted")
    elif len(str(v.get("author_check", "")).split()) < 5:
        r.e(where, "verification.author_check must say how you checked the content (at least a short sentence)")

    # messages
    roles = [x.get("role") for x in msgs]
    want = ["system"] + ["user", "assistant"] * ((len(msgs) - 1) // 2)
    if roles != want or len(msgs) < 3:
        r.e(where, f"roles must be system, user, assistant (repeated); found {roles}")
        return
    if t == "tutoring_dialogue" and not 5 <= len(msgs) <= 9:
        r.e(where, "a tutoring_dialogue has 2 to 4 student turns")
    if t != "tutoring_dialogue" and len(msgs) != 3:
        r.e(where, "only tutoring_dialogue may have several turns")
    key = msgs[0]["content"]
    if key != "@" + PROMPT_FOR.get(t, "practice_tutor"):
        r.e(where, f"the system message must be exactly \"@{PROMPT_FOR.get(t, 'practice_tutor')}\"")
    for i, x in enumerate(msgs[1:], 1):
        c = x["content"]
        if not c.strip():
            r.e(where, f"message {i} is empty")
        if "@v31_" in c:
            r.e(where, f"message {i}: @v31_question may only stand for the unchanged question of a correction")
        bad = re.findall(r"[\x00-\x08\x0b-\x1f\t]", re.sub(r"```.*?```", "", c, flags=re.S))
        if bad:
            r.e(where, f"message {i} holds a control character: a LaTeX backslash was not doubled in the JSON (\\\\frac, \\\\times). Use pack.py")
        if re.search(r"<\|im_|<\|end|<start_of_turn>|<end_of_turn>|</?think>", c):
            r.e(where, f"message {i} holds a chat token")
        plain = re.sub(r"```.*?```|`[^`\n]*`", "", c, flags=re.S)
        if plain.replace("\\$", "").count("$") % 2:
            r.e(where, f"message {i}: odd number of $ signs")
        if c.count("```") % 2:
            r.e(where, f"message {i}: a code block is not closed")
        outside = re.sub(r"\$\$.*?\$\$|\$[^$]*\$", "", plain, flags=re.S)
        if re.search(r"\\(?:frac|times|sum|log|sigma|sqrt|cdot)\b", outside) and t != "submission_assessment":
            r.e(where, f"message {i}: LaTeX outside $...$")
    answers = [x["content"] for x in msgs if x["role"] == "assistant"]
    full = "\n".join(answers)
    f = FORBIDDEN.search(full + question(row))
    if f:
        r.e(where, f"forbidden phrase: {f.group(0)!r}")
    size = 1.15 * (tokens(PROMPTS.get(key[1:], "")) + sum(5 + tokens(x["content"]) for x in msgs[1:]))
    if size > SEQUENCE_LIMIT:
        r.w(where, f"about {size:.0f} tokens (cautious estimate); the present trainer takes {SEQUENCE_LIMIT}. Shorten or split")

    # mathematics
    for x in M.check_steps(full):
        r.e(where, f"false equality: {x['lhs']} = {x['rhs']} (left side is {x['lhs_value']}). If you computed with unrounded values, show more digits: about four significant ones")
    brief = row["request_style"] == "brief" or (row["request_style"] == "format" and row["record_type"] == "correction")
    if not brief and t in SOLVE | {"tutoring_dialogue", "work_feedback", "derivation"}:
        for n, a, b in M.computed_steps(full):
            if n >= 3:
                r.e(where, f"{n} operations in one step: {a} = {b}. Write the values in between")
        for a, b in M.symbolic_jumps(full):
            r.e(where, f"result straight after a formula: {a} = {b}. Put the numbers in first")
    k = row["answer_key"]
    if t in SOLVE:
        if not re.match(r"\*\*(Result|Correct Answer):\*\*", final_line(full)):
            r.e(where, "the last line must be **Result:** ... or **Correct Answer:** <letter>. ...")
        if not brief and k.get("type") == "number" and not M.computed_steps(full):
            r.w(where, "no written step of the form expression = value was found; is every operation shown between $...$?")
    if k.get("type") not in ("number", "choice", "text", "code"):
        r.e(where, "answer_key.type must be number, choice, text or code")
    elif k["type"] == "text" and len(str(k.get("value", "")).split()) < 2:
        r.e(where, "answer_key.value must give the expected answer or the key idea in a few words")
    if k.get("type") == "number":
        if not isinstance(k.get("value"), (int, float)) or isinstance(k["value"], bool):
            r.e(where, "answer_key.value must be a number")
        elif t in SOLVE and not stated(k["value"], final_line(full), k.get("tolerance")):
            r.e(where, f"the last line does not state answer_key.value = {k['value']}")
    if row["slot"] in pilot.BY_SLOT:
        spec = pilot.BY_SLOT[row["slot"]]
        if row["id"] != pilot.draft_id(row["slot"], "malak"):
            r.e(where, "use the pilot ID generated by pack.py")
        if not pilot.attempt(row["slot"], question(row)):
            r.e(where, "keep the fixed pilot question and include a student submission")
        if t == "work_feedback" and not str(k.get("value", "")).startswith(spec["variant"].split()[1] + ":"):
            r.e(where, "start the key with the assigned verdict followed by a colon and explanation")
    if t in ("calculation_mcq", "concept_mcq"):
        options = dict(re.findall(r"^([A-D])\. (.+)$", question(row), re.M))
        if sorted(options) != list("ABCD") or len(set(map(bare, options.values()))) != 4:
            r.e(where, "a multiple-choice question needs four different options A. to D., one per line")
        got = re.search(r"\*\*Correct Answer:\*\* ([A-D])\b", final_line(full))
        if not got or got.group(1) != k.get("choice"):
            r.e(where, "the last line must be **Correct Answer:** <letter>. <text>, with the letter in answer_key.choice")

    # tutoring
    if t in ("hint", "tutoring_dialogue"):
        hidden = answers if t == "hint" else answers[:-1]
        given = "\n".join(x["content"] for x in msgs if x["role"] == "user")
        if k.get("type") == "number" and isinstance(k.get("value"), (int, float)) and not stated(k["value"], given) and any(stated(k["value"], re.sub(r"\d+\s*$", "", h)) for h in hidden):
            (r.e if t == "hint" or row.get("dialogue", {}).get("student_state") in ("stuck", "wrong_method") else r.w)(where, "the result appears before the last answer: a hint must not reveal it")
    if t == "tutoring_dialogue":
        d = row.get("dialogue") or {}
        if d.get("student_state") not in STATES:
            r.e(where, f"dialogue.student_state must be one of {sorted(STATES)}")
        if d.get("student_state") == "wrong_method" and not d.get("misconception"):
            r.e(where, "dialogue.misconception must name the student's wrong idea")
        if not d.get("depends_on_earlier_turn"):
            r.e(where, "dialogue.depends_on_earlier_turn must quote what a later answer has to remember")

    # answers from course material
    if t == "grounded_answer":
        given, cited = set(re.findall(r"^\[(\d+)\]", question(row), re.M)), set(re.findall(r"\[(\d+)\]", full))
        if "### Course material (numbered):" not in question(row) or "### Student question:" not in question(row) or not given:
            r.e(where, "the question needs ### Course material (numbered):, passages that start with [1], [2], and ### Student question:")
        if not cited or cited - given:
            r.e(where, f"the answer must cite the given passages; given {sorted(given)}, cited {sorted(cited)}")

    # grading
    if t == "submission_assessment":
        try:
            g = json.loads(answers[0])
            parts = g["criteria_breakdown"]
            if set(g) != {"earned_score", "total_score", "criteria_breakdown", "strengths", "weaknesses", "actionable_feedback"}:
                r.e(where, "the grading JSON has missing or extra keys")
            if abs(sum(c["points_awarded"] for c in parts) - g["earned_score"]) > 1e-9 or abs(sum(c["max_points"] for c in parts) - g["total_score"]) > 1e-9:
                r.e(where, "the points of the criteria do not add up to the scores")
            for c in parts:
                status = "passed" if c["points_awarded"] == c["max_points"] else "failed" if c["points_awarded"] == 0 else "partial"
                if c["status"] != status or not 0 <= c["points_awarded"] <= c["max_points"]:
                    r.e(where, f"criterion {c['criterion']!r}: status should be {status}")
                if status != "passed" and len(c["comment"].split()) < 8:
                    r.e(where, f"criterion {c['criterion']!r}: the comment must name the error and its place")
            if row["slot"] in pilot.BY_SLOT:
                expected = int(pilot.BY_SLOT[row["slot"]]["variant"].split()[1][0])
                if (g["earned_score"] != expected or g["total_score"] != 4 or len(parts) != 4
                        or any(c["max_points"] != 1 or c["points_awarded"] not in (0, 1) for c in parts)):
                    r.e(where, "pilot grading requires four one-point criteria and the assigned score")
            band = re.fullmatch(r"(\d+) to (\d+) %", (s or {}).get("variant", ""))
            if band and not int(band[1]) <= 100 * g["earned_score"] / g["total_score"] <= int(band[2]):
                r.e(where, f"the slot asks for a submission that earns {band[0]} of the points")
            if k.get("value") != g["earned_score"]:
                r.e(where, "answer_key.value must be the earned score")
        except (ValueError, KeyError, TypeError, ZeroDivisionError) as x:
            r.e(where, f"the answer is not valid grading JSON: {x!r}")

    # code
    if t in CODE:
        c = row.get("code_check") or {}
        if not c.get("program") or "expected_stdout" not in c:
            r.e(where, "code rows need code_check.program and code_check.expected_stdout")
        else:
            shown = question(row) if t in ("code_output_prediction", "code_review") else answers[0]
            blocks = re.findall(r"```python\n(.*?)```", shown, re.S)
            if not blocks or blocks[0].strip() not in c["program"]:
                r.e(where, "the first Python block shown is not part of code_check.program")
            if t == "code_output_prediction":
                a = answers[0].strip()
                if a.startswith("```"):
                    r.e(where, "trace the code first; the output comes last")
                last = re.findall(r"```text\n(.*?)```\s*$", a, re.S)
                if not last or last[0].strip() != c["expected_stdout"].strip():
                    r.e(where, "the answer must end with a ```text block that equals code_check.expected_stdout")
            if t == "code_debugging" and not c.get("buggy_program"):
                r.e(where, "a debugging row needs code_check.buggy_program")

    # traceability of corrections
    o = row["original"]
    if row["record_type"] == "extension":
        if o is not None:
            r.e(where, "original must be null for an extension")
    elif sample:
        if not isinstance(o, dict) or o.get("id") != "v3-sample" or not o.get("defects") or any(d not in DEFECTS for d in o["defects"]) or len(str(o.get("change", "")).split()) < 4:
            r.e(where, f"a sample correction has original.id: v3-sample, original.defects from {sorted(DEFECTS)}, and original.change (at least four words)")
    elif not isinstance(o, dict) or o.get("id") not in v31:
        r.e(where, "original.id is not a V3.1 row")
    else:
        old = v31[o["id"]]["messages"]
        if o.get("answer_sha256") != sha(old[2]["content"]):
            r.e(where, f"original.answer_sha256 should be {sha(old[2]['content'])}")
        if not o.get("defects") or any(d not in DEFECTS for d in o["defects"]):
            r.e(where, f"original.defects must be taken from {sorted(DEFECTS)}")
        if len(str(o.get("change", "")).split()) < 4:
            r.e(where, "original.change must say what you changed")
        if v31[o["id"]]["task_type"] != t:
            r.e(where, "a correction keeps the task_type of the original")
        if question(row).strip() != old[1]["content"].strip() and not o.get("question_changed"):
            r.e(where, "the question differs from V3.1; copy it exactly, or set original.question_changed to a reason")
        if answers[0].strip() == old[2]["content"].strip():
            r.e(where, "the answer is identical to the original")
        if t in SOLVE | {"concept_mcq"} and not o.get("question_changed") and "wrong_answer" not in (o.get("defects") or []):
            a, b = final_line(full), final_line(old[2]["content"])
            letters = [re.search(r"Correct Answer:\*\* ([A-D])\b", x) for x in (a, b)]
            if all(letters) and letters[0][1] != letters[1][1]:
                r.e(where, f"V3.1 answers {letters[1][1]}. If V3.1 is wrong, add wrong_answer to original.defects and tell the dataset lead")
            elif not any(letters) and set(numbers(a)) != set(numbers(b)):
                r.w(where, f"the last line differs from V3.1 ({b[:80]!r}). If V3.1 is wrong, add wrong_answer to original.defects")


def line_of(row):
    """All texts of the messages, as stored."""
    return "\n".join(str(m.get("content")) for m in row.get("messages") or [] if isinstance(m, dict)) if isinstance(row.get("messages"), list) else ""


def run(program, seconds=60):
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "program.py"
        f.write_text(program, encoding="utf-8", newline="")
        try:
            p = subprocess.run([sys.executable, "-I", "-X", "utf8", str(f)], cwd=d, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=seconds)
        except subprocess.TimeoutExpired:
            return "timeout", ""
    if "ModuleNotFoundError" in p.stderr:
        return "missing", p.stderr.strip().splitlines()[-1]
    if p.returncode and not p.stderr.strip():
        return "failed", p.stdout
    return ("ok" if p.returncode == 0 else "failed"), p.stdout if p.returncode == 0 else p.stdout + "\n" + p.stderr.strip().splitlines()[-1]


def check_code(row, where, r):
    c = row["code_check"]
    if "expected_stdout" not in c:
        return
    state, out = run(c["program"])
    if state == "missing":
        r.w(where, f"NOT EXECUTED here ({out}); run it where the library is installed")
    elif state != "ok" or out.strip() != c["expected_stdout"].strip():
        r.e(where, f"the program does not give expected_stdout ({state}): {out.strip()[-200:]!r}")
    if c.get("buggy_program"):
        state, out = run(c["buggy_program"])
        if state == "ok" and out.strip() == c["expected_stdout"].strip():
            r.e(where, "the buggy program already gives the expected output")


def read(path, r):
    rows = []
    for n, line in enumerate(path.read_text(encoding="utf-8-sig").split("\n"), 1):      # not splitlines(): it also cuts at U+2028
        if line.strip():
            try:
                rows.append((f"{path.name}:{n}", json.loads(line)))
            except ValueError as x:
                r.e(f"{path.name}:{n}", f"not valid JSON: {x}")
    return rows


CHECKS = ("answer_recomputed", "every_step_followed", "question_is_unambiguous", "facts_match_cited_pages", "level_and_tone_fit_a_student", "judged_by_me_not_by_an_ai")
CANDIDATE_CHECKS = ("facts_match_cited_pages", "question_is_unambiguous", "level_and_tone_fit_a_student", "judged_by_me_not_by_an_ai")


def review_files(folder, sections, r):
    for path in sorted((TEAM / "contributions").glob(folder)):
        try:
            fields, found = read_text(path, sections)
        except ValueError as x:
            r.e(path.name, str(x))
            continue
        yield path, fields, dict(found)


def decided(where, x, names, r):
    """Is there a complete decision? An untouched sheet is only counted, not reported."""
    if x.get("decision") in ("", None):
        return False
    if x["decision"] not in ("accept", "fix", "reject"):
        r.e(where, "decision must be accept, fix or reject")
    elif not DATE.fullmatch(str(x.get("date", ""))):
        r.e(where, "date must be a date such as 2026-12-28")
    elif set(x.get("checks") or {}) != set(names) or any(v not in (True, False) for v in x["checks"].values()):
        r.e(where, f"checks must be true or false for each of {', '.join(names)}")
    elif x["decision"] != "accept" and len(str(x.get("notes") or "").split()) < 4:
        r.e(where, "say in notes what is wrong")
    else:
        return True
    return False


def check_reviews(rows, r):
    """{id: review} from contributions/<reviewer>/reviews/*.md. A review counts only for the exact text that was read."""
    by_id, out = {x["id"]: x for _, x in rows}, {}
    for path, x, _ in review_files("*/reviews/*.md", (), r):
        me, where, row = path.parts[-3], f"{path.parts[-3]}/reviews/{path.name}", by_id.get(x.get("id"))
        if x.get("reviewer") != me or path.stem != x.get("id"):
            r.e(where, "reviewer must be the owner of the folder, and the file must have the name of the row")
        elif row is None or not decided(where, x, CHECKS, r):
            continue
        elif REVIEWER.get(row["slot"]) != me or row["provenance"].get("author") == me:
            r.e(where, f"you are not the reviewer of {row['provenance'].get('author')}")
        elif x.get("row_sha256") != row_sha(row):
            r.w(where, "the row was changed after this review; run `pack.py review` and review it again")
        elif x["decision"] == "accept" and (not str(x.get("independent_answer", "")).strip() or not all(x["checks"].values())):
            r.e(where, "accept needs your own independent_answer and every check set to true")
        elif x["decision"] == "accept" and row["verification"].get("status") != "author_checked":
            r.e(where, "the row is still a draft and cannot be accepted")
        else:
            out[x["id"]] = x
    return out


def candidate_rows():
    return {x["id"]: x for x in map(json.loads, CANDIDATES.read_text(encoding="utf-8").strip().split("\n"))}


def check_candidates(r):
    """Decisions of Malak on the waiting concept rows: {id: (review, corrected answer, candidate)}."""
    known, out = candidate_rows(), {}
    for path, x, text in review_files("malak/candidates/*.md", ("corrected_answer",), r):
        where, c, new = f"candidates/{path.name}", known.get(x.get("id")), text.get("corrected_answer", "").strip()
        if not wave_open("malak", 2):
            r.e(where, "candidate decisions require wave 2 for malak")
        elif c is None or path.stem != x["id"] or x.get("reviewer") != "malak":
            r.e(where, "unknown candidate id, wrong file name, or the reviewer is not malak")
        elif x.get("answer_sha256") != sha(c["answer"]):
            r.e(where, "answer_sha256 does not belong to this candidate")
        elif not decided(where, x, CANDIDATE_CHECKS, r):
            continue
        elif x["decision"] != "reject" and not all(x["checks"].values()):
            r.e(where, "accept and fix need every check set to true (for fix: true for your corrected answer)")
        elif not str(x.get("checked_pages") or "").strip() or (x["decision"] == "fix") != bool(new):
            r.e(where, "give checked_pages; the section corrected_answer is filled in for fix, and only for fix")
        elif M.check_steps(new):
            r.e(where, "corrected_answer holds a false equality")
        else:
            out[x["id"]] = (x, new, c)
    return out


def check_exclusions(members, v31, r):
    """Proposals to leave a V3.1 row out. They never change V3.1; the dataset lead decides."""
    out = []
    for me in members:
        path = TEAM / "contributions" / me / "exclusions/exclusions.jsonl"
        for where, x in read(path, r) if path.exists() else []:
            old = v31.get(x.get("original_id"))
            if set(x) != {"schema_version", "original_id", "answer_sha256", "reason", "explanation", "proposed_by", "date", "decision"} or x["schema_version"] != SCHEMA:
                r.e(where, "an exclusion has exactly these fields: schema_version, original_id, answer_sha256, reason, explanation, proposed_by, date, decision")
            elif old is None or x["answer_sha256"] != sha(old["messages"][2]["content"]):
                r.e(where, "original_id is not a V3.1 row, or answer_sha256 does not belong to it")
            elif x["reason"] not in EXCLUSION_REASONS or len(str(x["explanation"]).split()) < 6:
                r.e(where, f"reason must be one of {sorted(EXCLUSION_REASONS)}, with an explanation")
            elif x["proposed_by"] != me or x["decision"] != "proposed":
                r.e(where, "proposed_by must be you, and decision must be proposed")
            else:
                out.append(x)
    return out


def export(folder, rows, reviews, accepted, candidates, exclusions):
    """Separate files, so that a training experiment can add or leave out each kind of change."""
    folder.mkdir(parents=True, exist_ok=True)
    out = {"corrections": [], "extensions": [], "candidates": [], "proposed_exclusions": exclusions}
    for _, x in rows:
        if x["id"] in accepted:
            messages = [{"role": "system", "content": PROMPTS[x["messages"][0]["content"][1:]]}, *x["messages"][1:]]
            line = {"id": x["id"], "category": x["task_type"], "messages": messages, "record_type": x["record_type"], "slot": x["slot"],
                    "review": {"status": "human_reviewed", "human_review": {k: reviews[x["id"]][k] for k in ("reviewer", "date", "row_sha256")}}}
            if x["original"]:
                line["replaces"] = {k: x["original"][k] for k in ("id", "answer_sha256")}
            out[x["record_type"] + "s"].append(line)
    for i, (d, new, c) in candidates.items():
        if d["decision"] != "reject":
            out["candidates"].append({"id": i, "category": c["task_type"], "record_type": "candidate", "review": {"status": "human_reviewed", "human_review": {"reviewer": d["reviewer"], "date": d["date"], "decision": d["decision"]}},
                                      "messages": [{"role": "system", "content": PROMPTS["practice_tutor"]}, {"role": "user", "content": c["question"]}, {"role": "assistant", "content": new or c["answer"]}]})
    # rows that no training set may take from V3.1; an accepted correction (its reviewer solved it independently) replaces the row
    replaced = {x["replaces"]["id"] for x in out["corrections"]}
    out["quarantined_v31_rows"] = [{"id": x["id"], "finding": x["finding"], "use_only": "the accepted correction" if x["id"] in replaced else "nothing"} for x in QUARANTINE if x["id"] in quarantined()]
    for name, lines in out.items():
        (folder / f"{name}.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in lines), encoding="utf-8", newline="\n")
        print(f"{name}: {len(lines)} rows")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("files", nargs="*", type=Path)
    a.add_argument("--member", choices=MEMBERS)
    a.add_argument("--run-code", action="store_true")
    a.add_argument("--frozen", action="store_true")
    a.add_argument("--progress", action="store_true")
    a.add_argument("--export", type=Path, metavar="DIR")
    o = a.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    r = Report()
    for name in published():
        r.e(name, "a private file is in Git. Do not push. Take it out with: git rm --cached, then tell the dataset lead")
    if o.frozen:
        for path, want in FROZEN.items():
            ok = path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == want
            print(("ok      " if ok else "CHANGED ") + path.relative_to(ROOT).as_posix())
            if not ok:
                r.e(path.name, f"differs from the frozen file. Extract the private ZIP again")
    files = o.files or sorted(p for m in ([o.member] if o.member else MEMBERS) for d in KINDS for p in (TEAM / "contributions" / m / d).glob("*.jsonl"))
    if o.export and (o.files or o.member):
        a.error("--export always reads all members")
    v31, old_questions, index = load_v31(), v31_questions(), Index()
    attempts = {}
    rows, seen, used, openings = [], {}, {}, collections.defaultdict(list)
    for path in files:
        folder = path.resolve().parts
        member = next((m for m in MEMBERS if m in folder), None) if "contributions" in folder else None
        for where, row in read(path, r):
            if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not isinstance(row.get("slot"), str):
                r.e(where, "a line must be one JSON object with an id and a slot")
                continue
            old = v31.get((row.get("original") or {}).get("id")) if isinstance(row.get("original"), dict) else None
            if old and old["messages"][1]["content"].strip() in line_of(row):
                r.e(where, "the text of the V3.1 question is written out; build the file with pack.py, which puts @v31_question there")
            resolve(row, v31)
            try:
                check_row(row, where, member, v31, r)
            except (KeyError, TypeError, AttributeError, IndexError) as x:
                r.e(where, f"a field has the wrong shape: {x!r}")
                continue
            if "contributions" in folder and path.parent.name in KINDS and row.get("record_type") != KINDS[path.parent.name]:
                r.e(where, f"a {row.get('record_type')} row is in the folder {path.parent.name}/")
            if row.get("id") in seen:
                r.e(where, f"id already used in {seen[row['id']]}")
            seen[row.get("id")] = where
            if row.get("slot") in used:
                r.e(where, f"slot {row['slot']} is already used in {used[row['slot']]}")
            used[row.get("slot")] = where
            if row.get("record_type") == "extension" and row.get("messages"):
                # Shared frames are deliberate. Compare the actual student submissions inside the pilot.
                prompt = question(row)
                if row["slot"] in pilot.BY_SLOT:
                    prompt = pilot.attempt(row["slot"], prompt)
                    attempts[row["slot"]] = prompt
                kind, other = max((old_questions.match(prompt), index.match(prompt)), key=lambda m: ("same question", "same wording, other numbers", None)[::-1].index(m[0]))
                if kind == "same question":
                    r.e(where, f"the question already exists: {other}")
                elif kind:
                    r.w(where, f"{kind}: {other}")
                index.add(entry(prompt, row["id"]))
            if row.get("task_type") not in ("submission_assessment", "code_debugging", None) and row.get("messages"):
                openings[path.name, " ".join(row["messages"][-1]["content"].split()[:8])].append(where)
            if o.run_code and row.get("task_type") in CODE and (row.get("code_check") or {}).get("program"):
                check_code(row, where, r)
            rows.append((where, row))
    for (name, text), places in openings.items():
        if text and len(places) > 2:
            r.e(name, f"{len(places)} answers open with the same words: {text!r}")
    for slot, text in attempts.items():
        if pilot.BY_SLOT[slot]["variant"].startswith("long"):
            short = slot[:5] + f"{int(slot[5:])-1:02}"
            if short in attempts and len(text.split()) <= len(attempts[short].split()):
                r.e(slot, f"the expanded submission should be longer than {short}")
    reviews = check_reviews(rows, r)
    accepted = {i for i, x in reviews.items() if x["decision"] == "accept"}
    everything = not o.files
    candidates = check_candidates(r) if everything and o.member in (None, "malak") else {}
    exclusions = check_exclusions([o.member] if o.member else MEMBERS, v31, r) if everything else []
    if o.export and r.errors:
        print("nothing exported: correct the errors first")
    elif o.export:
        export(o.export, rows, reviews, accepted, candidates, exclusions)
    if o.progress:
        for m in [o.member] if o.member else MEMBERS:
            for kind in ("correction", "extension"):
                mine = [k for k, x in SLOTS.items() if x["member"] == m and x["kind"] == kind]
                done = [x for _, x in rows if x.get("slot") in mine]
                print(f"{m:9} {kind:10} assigned {len(mine):3}  written {len(done):3}  accepted {sum(x['id'] in accepted for x in done):3}")
            if m == "malak":
                print(f"{m:9} candidates assigned {len(candidate_rows()):3}  decided {len(candidates):3}")
    for line in r.errors + r.warnings:
        print(line)
    count = collections.Counter(x.get("record_type") for _, x in rows)
    print(f"{len(files)} files, {len(rows)} rows ({count['correction']} corrections, {count['extension']} extensions), {len(accepted)} accepted by a reviewer: {len(r.errors)} errors, {len(r.warnings)} warnings")
    return 1 if r.errors else 0


if __name__ == "__main__":
    sys.exit(main())

"""Fill the tables of the task files from assignments/*.csv and build NLP_Dataset_Team_Assignments.pdf.

    python handover/team_dataset_work/tools/build_handbook.py            tables and PDF (needs Google Chrome and pdftotext)
    python handover/team_dataset_work/tools/build_handbook.py --tables   tables only (standard library)

The PDF holds the same Markdown files that are in this folder, so the two cannot drift apart. For the dataset lead.
"""
import csv
import html
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TEAM = HERE.parent
sys.path.insert(0, str(HERE))
import pack as P  # noqa: E402

PDF = TEAM / "NLP_Dataset_Team_Assignments.pdf"
CHAPTERS = ["handbook/01_overview.md", "handbook/02_distribution.md", "AMANI_TASKS.md", "YACINE_TASKS.md", "MOHAMMED_TASKS.md", "MALAK_TASKS.md",
            "DATA_FORMAT.md", "QUALITY_CHECKLIST.md", "CONTRIBUTION_GUIDE.md", "handbook/10_final_checklist.md"]
NAMES = {"amani": "Amani", "yacine": "Yacine", "mohammed": "Mohammed", "malak": "Malak"}
KIND = {"concept_explanation": {"beginner": "beginner", "intermediate": "clear answer, one example", "advanced": "advanced"}, "concept_comparison": "comparison", "claim_check": "claim to judge", "concept_mcq": "multiple choice", "grounded_answer": "from course material"}
REPAIR = {"packed_step": "steps too large", "formula_to_result": "numbers never put into the formula", "no_computed_step": "no computation shown", "table_not_shown": "table missing",
          "output_before_trace": "output before trace", "canned_text": "same sentence everywhere", "unclear_question": "two options are identical"}
COVER = {"amani": ("5 (softmax), 7 to 10, 13, 15; beliefs and dialogues in 2 to 14", "neural models, decoding, parser evaluation", "patient help for students who are stuck or wrong"),
         "yacine": ("2 to 15", "tracing, implementing, repairing code; CKY, parsing, All-Reduce", "marking work that is partly right"),
         "mohammed": ("2 to 6 and 12", "language models, Naive Bayes, logistic regression, vectors, retrieval", "solutions that can be followed line by line"),
         "malak": ("1 to 15", "concepts, sources, decisions on waiting rows", "conversations that continue or change")}


# ------------------------------------------------------------------ tables
def rows(member):
    return sorted(csv.DictReader((TEAM / f"assignments/{member}.csv").open(encoding="utf-8")), key=lambda x: (x["slot"].split("-")[1][0], int(x["slot"].split("-")[1][1:])))


def table(head, lines):
    clean = lambda x: str(x).replace("|", "/")
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(map(clean, x)) + " |" for x in lines])


def short(slots):
    n = [x["slot"] for x in slots]
    return n[0] if len(n) == 1 else f"{n[0]}, {n[-1].split('-')[1]}" if len(n) == 2 else f"{n[0]} to {n[-1].split('-')[1]}"


def star(x):
    return x["slot"] + (" *" if x["wave"] == "1" else "")


def title(lo):
    return P.V.LO_TITLES[lo].replace("|", "/").replace("<UNK>", "`<UNK>`")


def make(kind, member):
    if kind == "distribution":
        s, out = json.loads((TEAM / "assignments/summary.json").read_text(encoding="utf-8")), []
        for m, x in s.items():
            out.append((m.title(), x["corrections"], x["extensions"], x["candidates_to_review"] or "–", ", ".join(f"{n} ({a.title()})" for a, n in x["reviews_work_of"].items()) or "–", x["readings"], f"{x['own_hours']:.1f}", f"{x['review_hours']:.1f}", f"{x['reading_hours']:.1f}", f"**{x['total_hours']:.1f}**"))
        total = lambda k: sum(v[k] for v in s.values())
        out.append(("**Together**", total("corrections"), total("extensions"), total("candidates_to_review"), sum(len(rows(m)) for m in NAMES), total("readings"), f"{total('own_hours'):.1f}", f"{total('review_hours'):.1f}", f"{total('reading_hours'):.1f}", f"**{total('total_hours'):.1f}**"))
        return table(("member", "corrections", "new rows", "decisions", "reviews (of whom)", "follow-up readings", "writing (h)", "reviewing (h)", "reading (h)", "total (h)"), out)
    if kind == "coverage":
        return table(("member", "chapters", "subjects", "special task"), [(NAMES[m], *COVER[m]) for m in NAMES])
    xs = rows(member)
    if kind == "pilot":
        n = [x["slot"] for x in xs if x["wave"] == "1"]
        return f"**Your five pilot slots:** {', '.join(n[:-1])} and {n[-1]}. Check assignments/release.json for open waves."
    if kind == "corrections":
        old, groups = P.v31(), {}
        for x in xs:
            if x["kind"] == "correction" and x["effort"] != "belief_fix":
                key = x["original_id"] if x["effort"] == "review_fix" else re.search(r"\(family (.+?)\)", x["task"])[1]
                groups.setdefault((x["effort"], key), []).append(x)
        out = []
        for (effort, key), g in groups.items():
            seen = dict.fromkeys(d for x in g for d in x["defects"].split("+"))
            what = f"output: {key.replace('-', ' ')}" if effort == "trace_fix" else ("review: " if effort == "review_fix" else "") + old[g[0]["original_id"]]["topic"]
            held = [x["slot"].split("-")[1] for x in g if x["slot"] in P.V.RELEASE["hold"]]
            unsure = effort == "review_fix" and any("Not confirmed yet" in x["task"] for x in g)
            out.append((short(g) + (" *" if any(x["wave"] == "1" for x in g) else "") + (" †" if held else ""), g[0]["chapter"] + (" ‡" if unsure else ""), what, "; ".join(REPAIR[d] for d in seen)))
        note = " † comes from a past exam or quiz and stays closed until the dataset lead opens it." if any("†" in x[0] for x in out) else ""
        note += " ‡ V3.1 probably files this row under the wrong chapter. A correction is proposed, but not confirmed; keep the given one." if any("‡" in x[1] for x in out) else ""
        return table(("slots", "ch.", "topic", "problem in V3.1"), out) + "\n\n\\* belongs to the pilot." + note + " The worklist names the exact V3.1 row for each slot."
    if kind == "readings":
        old, by = P.v31(), {}
        for x in csv.DictReader((TEAM / "assignments/readings.csv").open(encoding="utf-8")):
            if x["reader"] == member:
                by.setdefault((x["author_of_the_model"], x["group"], x["chapter"]), []).append(x)
        slot = {x["original_id"]: x["slot"] for m in NAMES for x in rows(m) if x["original_id"]}
        merged = {}                                  # one line per author and chapter
        for (author, g, ch), xs in by.items():
            topic = g.replace("-", " ") if author == "yacine" else old[xs[0]["id"]]["topic"].replace(" (further structures)", "")
            line = merged.setdefault((author, ch), [{}, []])
            line[0][topic] = line[0].get(topic, 0) + len(xs)
            line[1] += [slot[i] for i in xs[0]["model_rows"].split()]
        return table(("ch.", "families (rows)", "models to follow", "rows"), [(ch, ("programs: " if author == "yacine" else "") + "; ".join(f"{k} ({n})" for k, n in topics.items()), ", ".join(s if n == 0 else s.split("-")[1] for n, s in enumerate(sorted(slots))), sum(topics.values()))
                                                                                 for (author, ch), (topics, slots) in merged.items()])
    if kind == "beliefs":
        old = P.v31()
        return table(("slot", "obj.", "the belief is about"), [(star(x), x["lo"], old[x["original_id"]]["topic"]) for x in xs if x["effort"] == "belief_fix"]) + "\n\n\\* belongs to the pilot. `pack.py start` shows you the exact belief."
    if kind == "candidates":
        by = {}
        for c in P.V.candidate_rows().values():
            by.setdefault(c["lo"], []).append(c["id"])
        return table(("obj.", "topic", "rows"), [(lo, title(lo), len(v)) for lo, v in by.items()])
    if kind == "dialogue":
        return table(("slot", "obj.", "topic", "student", "level"), [(star(x), x["lo"], title(x["lo"]), x["variant"].replace("_", " "), x["difficulty"]) for x in xs if x["effort"] == "dialogue"]) + "\n\n\\* belongs to the pilot."
    if kind == "concept":
        def form(x):
            k = KIND[x["task_type"]]
            return k if isinstance(k, str) else k[x["difficulty"]]
        by = {}
        for x in xs:
            if x["effort"] == "concept_new":
                by.setdefault(x["lo"], []).append(x)
        return table(("slots", "obj.", "topic", "forms, in the order of the slots"), [(short(g) + (" *" if any(x["wave"] == "1" for x in g) else ""), lo, title(lo), ", ".join(form(x) for x in g)) for lo, g in by.items()]) + "\n\n\\* holds pilot slots."
    if kind == "grading":
        g = [x for x in xs if x["effort"] == "grading"]
        return table(("slots", "obj.", "topic", "what the student hands in"), [(short(g[i:i + 2]), g[i]["lo"], title(g[i]["lo"]), re.search(r"hands in (.+?)\. This", g[i]["task"])[1]) for i in range(0, len(g), 2)]) + "\n\nThe first slot of each pair deserves 35 to 65 %, the second 65 to 95 %."
    effort = {"math": "math_new", "implement": "implement", "debug": "debug"}[kind]
    return table(("slot", "obj.", "level", "exercise"), [(star(x), x["lo"], x["difficulty"], x["task"] + (" *(derivation)*" if x["task_type"] == "derivation" else "")) for x in xs if x["effort"] == effort]) + "\n\n\\* belongs to the pilot."


def fill(path):
    text = path.read_text(encoding="utf-8")
    new = re.sub(r"(<!-- table (\w+) ?(\w*) -->\n).*?(<!-- end -->)", lambda m: m[1] + make(m[2], m[3]) + "\n" + m[4], text, flags=re.S)
    if new != text:
        path.write_text(new, encoding="utf-8", newline="\n")


# ------------------------------------------------------------------ Markdown (only what these files use) to HTML
def inline(text):
    kept = []

    def keep(m):
        kept.append(f"<code>{html.escape(m[1])}</code>")
        return f"\0{len(kept) - 1}\0"
    text = html.escape(re.sub(r"`([^`]+)`", keep, text), quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\\*])\*([^*]+?)\*", r"<em>\1</em>", text).replace("\\*", "*")
    return re.sub(r"\0(\d+)\0", lambda m: kept[int(m[1])], text)


def convert(text, prefix):
    out, lines, i, heads = [], re.sub(r"<!--.*?-->\n?", "", text).split("\n"), 0, []
    block = re.compile(r"#|\||```|- |\d+\. |\s*$")
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            j = next(k for k in range(i + 1, len(lines)) if lines[k].startswith("```"))
            out.append("<pre>" + html.escape("\n".join(lines[i + 1:j])) + "</pre>")
            i = j + 1
        elif line.startswith("#"):
            level, name = len(line) - len(line.lstrip("#")), line.lstrip("# ")
            heads.append((level, name, f"{prefix}-{len(heads)}"))
            out.append(f'<h{level} id="{heads[-1][2]}">{(prefix + ". ") if level == 1 else ""}{inline(name)}</h{level}>')
            i += 1
        elif line.startswith("|"):
            cells = []
            while i < len(lines) and lines[i].startswith("|"):
                if set(lines[i]) - set("|- "):
                    cells.append([c.strip() for c in lines[i].strip()[1:-1].split("|")])
                i += 1
            width = len(cells[0])
            assert all(len(x) == width for x in cells), cells
            numeric = [all(re.fullmatch(r"[*\d.,–%]*|\d+(\.\d+)? h", x[c]) for x in cells[1:]) and c > 0 for c in range(width)]
            narrow = [max(len(x[c]) for x in cells) <= (34 if all(x[c].startswith("`") for x in cells[1:]) else 22) for c in range(width)]
            cls = [" ".join(k for k, on in (("n", numeric[c]), ("s", narrow[c])) if on) for c in range(width)]
            head = "".join(f'<th class="{cls[c]}">{inline(x)}</th>' for c, x in enumerate(cells[0]))
            body = "".join("<tr>" + "".join(f'<td class="{cls[c]}">{inline(v)}</td>' for c, v in enumerate(x)) + "</tr>" for x in cells[1:])
            out.append(f"<table>{'<thead><tr>' + head + '</tr></thead>' if any(cells[0]) else ''}<tbody>{body}</tbody></table>")
        elif re.match(r"- |\d+\. ", line):
            tag, items = ("ul" if line.startswith("- ") else "ol"), []
            while i < len(lines) and re.match(r"- |\d+\. ", lines[i]):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[i]))
                i += 1
            box = items[0].startswith("[ ] ")
            out.append(f'<{tag}{" class=box" if box else ""}>' + "".join(f"<li>{inline(x.removeprefix('[ ] '))}</li>" for x in items) + f"</{tag}>")
        elif line.strip():
            j = i + 1
            while j < len(lines) and not block.match(lines[j]):
                j += 1
            out.append(f"<p>{inline(' '.join(lines[i:j]))}</p>")
            i = j
        else:
            i += 1
    return "\n".join(out), heads


CSS = """
@page { size: A4; margin: 18mm 19mm 17mm 19mm; @bottom-center { content: counter(page); font: 9pt 'Liberation Serif', serif; color: #444 }
        @top-right { content: 'NLP Dataset: Team Assignments'; font: italic 8.5pt 'Liberation Serif', serif; color: #666 } }
@page :first { @bottom-center { content: '' } @top-right { content: '' } }
* { box-sizing: border-box } html { -webkit-print-color-adjust: exact }
body { font: 10.4pt/1.38 'Liberation Serif', 'Times New Roman', serif; color: #1a1a1a; margin: 0 }
h1, h2, h3, .title { font-family: 'Liberation Sans', Arial, sans-serif; color: #17365d; line-height: 1.22; break-after: avoid }
h1 { font-size: 19pt; break-before: page; margin: 0 0 3.5mm; padding-bottom: 1.5mm; border-bottom: 1.2pt solid #17365d }
h2 { font-size: 12.5pt; margin: 4.3mm 0 1.4mm } h3 { font-size: 11pt; margin: 4.5mm 0 1.5mm }
p { margin: 0 0 2mm; orphans: 3; widows: 3 } p:has(+ pre), p:has(+ table), p:has(+ ul), p:has(+ ol) { break-after: avoid } ul, ol { margin: 0 0 3mm; padding-left: 6mm } li { margin-bottom: 1mm; break-inside: avoid }
ul.box { list-style: none; padding-left: 0 } ul.box li { padding-left: 6.5mm; position: relative }
ul.box li::before { content: ''; position: absolute; left: 0.5mm; top: 1mm; width: 3mm; height: 3mm; border: 0.8pt solid #444 }
table { border-collapse: collapse; width: 100%; margin: 1.2mm 0 3mm; font-size: 9.2pt; line-height: 1.27 }
thead { display: table-header-group } tr { break-inside: avoid } th, td { text-align: left; vertical-align: top; padding: 0.9mm 2mm; overflow-wrap: anywhere }
th { font-family: 'Liberation Sans', Arial, sans-serif; font-size: 8.6pt; border-bottom: 0.9pt solid #17365d; color: #17365d; overflow-wrap: normal }
td { border-bottom: 0.35pt solid #c4c9d0 } .n { text-align: right } .s { white-space: nowrap } th.n.s, th.s { white-space: normal }
code { font: 0.86em 'DejaVu Sans Mono', monospace; background: #f1f3f6; padding: 0 0.6mm; border-radius: 0.6mm; overflow-wrap: anywhere }
pre { font: 7.9pt/1.42 'DejaVu Sans Mono', monospace; background: #f5f6f8; border-left: 1.4pt solid #8aa0bd; padding: 2.4mm 3mm; margin: 1mm 0 3.5mm; white-space: pre-wrap; overflow-wrap: anywhere; break-inside: avoid }
.cover { height: 250mm; display: flex; flex-direction: column; justify-content: center } .cover .title { font-size: 28pt; font-weight: bold; margin-bottom: 5mm }
.cover .sub { font-size: 14pt; color: #444; margin-bottom: 16mm } .cover p { font-size: 11pt; max-width: 135mm }
.toc { break-before: page } .toc .title { font-size: 19pt; font-weight: bold; margin-bottom: 3mm } .toc a { color: inherit; text-decoration: none; display: flex }
.toc a.h1 { font-weight: bold; margin-top: 0.7mm; font-size: 9.3pt; line-height: 1.2 } .toc a.h2 { padding-left: 6mm; font-size: 8.4pt; line-height: 1.1 } .toc .dots { flex: 1; border-bottom: 0.6pt dotted #999; margin: 0 2mm 1.2mm }
"""


def page_of(heads, pdf):
    """The page of every heading: search the text of the pages, in order."""
    flat = lambda s: re.sub(r"\W+", "", s.replace("`", ""))
    pages = [flat(x) for x in subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout.split("\f")]
    start = next(i for i, x in enumerate(pages) if x.startswith("NLPDatasetTeamAssignments1Projectoverview") or "1ProjectoverviewWhatwearebuilding" in x)
    out, at, offset = {}, start, 0
    for level, name, key in heads:
        want = flat((key.split("-")[0] + name) if level == 1 else name)
        while (k := pages[at].find(want, offset)) < 0:
            at, offset = at + 1, 0
        out[key], offset = at + 1, k + len(want)
    return out


def build():
    parts, heads = [], []
    for n, name in enumerate(CHAPTERS, 1):
        body, h = convert((TEAM / name).read_text(encoding="utf-8"), str(n))
        parts.append(body)
        heads += h
    pages = {}
    with tempfile.TemporaryDirectory() as d:
        for _ in range(2):
            toc = "".join(f'<a class="h{l}" href="#{k}"><span>{k.split("-")[0] + ". " if l == 1 else ""}{inline(name)}</span><span class="dots"></span><span>{pages.get(k, "00")}</span></a>' for l, name, k in heads if l < 3)
            page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>NLP Dataset: Team Assignments</title><style>{CSS}</style></head><body>
<div class="cover"><div class="title">NLP Dataset<br>Team Assignments</div><div class="sub">Handbook for Amani, Yacine, Mohammed and Malak</div>
<p>Adaptive Learning System, ENSIA<br>December 2026</p><p>This handbook contains everything you need to improve our training data: what the project is about, your own tasks, the format, the quality rules and the way to hand in your work.</p>
<p>Repository: <code>https://github.com/Ameddah-Mohamed/Adaptive-Learning-System</code><br>Branch: <code>feat/dataset-v3.2-collaboration</code></p>
<p>You received this handbook together with <code>nlp_team_private_v31.zip</code>. The ZIP holds our dataset and is private: do not pass it on, and never put it on GitHub.</p>
<p>To begin, follow the setup in chapter 9, then open your five pilot slots.</p>
<p>Read chapters 1 and 2, your own chapter (3 to 6), and chapters 7 to 10. You can skip the chapters of the others.</p></div>
<div class="toc"><div class="title">Contents</div>{toc}</div>{"".join(parts)}</body></html>"""
            source = Path(d) / "handbook.html"
            source.write_text(page, encoding="utf-8")
            subprocess.run(["google-chrome", "--headless", "--disable-gpu", f"--user-data-dir={d}/profile", "--no-pdf-header-footer", "--generate-pdf-document-outline", f"--print-to-pdf={d}/out.pdf", source.as_uri()], check=True, capture_output=True, timeout=100)
            pages = page_of(heads, f"{d}/out.pdf")
        PDF.write_bytes((Path(d) / "out.pdf").read_bytes())
    print(f"{PDF.name}: {len(heads)} headings, the last on page {max(pages.values())}")


if __name__ == "__main__":
    for name in CHAPTERS + ["TEAM_DATASET_PLAN.md"]:
        fill(TEAM / name)
    if "--tables" not in sys.argv:
        build()

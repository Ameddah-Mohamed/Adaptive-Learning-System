"""
Structure-aware chunking for every knowledge source of the NLP course.

Each source gets a chunker that respects its natural unit, so that a chunk is
both a good retrieval unit and a precise citation:

    slides    -> one chunk per slide (tiny divider slides merged into the next one)
    textbook  -> section-aware chunks (~1200 chars, paragraph overlap), with chapter,
                 section number and page; stops before the bibliography/index
    papers    -> paragraph chunks per page, with paper/section/page
    labs      -> per notebook section (markdown + code kept together); the student
                 version goes to the student collection, the solution version to the
                 instructor collection
    exams     -> one chunk per question (with its exercise statement as context);
                 questions only for students, question + solution + marks for instructors

Every chunk carries a ready-made `citation` string and a `visibility` flag
("student" / "instructor") that the retriever uses as a last line of defence.
Display math ($$...$$), code fences and tables are never split in the middle.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

from src.rag.config import (
    EVAL_COLLECTION, LECTURE_COLLECTION, REFERENCE_COLLECTION,
    LAB_TO_COURSE_CHAPTER, TEXTBOOK_TO_COURSE_CHAPTER, RAGConfig, course_chapter_for_slides, get_config,
)

# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------


@dataclass
class Chunk:
    id: str
    text: str                      # what is embedded and shown to the LLM (header + body)
    collection: str
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {"id": self.id, "text": self.text, "collection": self.collection, "metadata": self.metadata}


def _clean_meta(meta: Dict[str, Any]) -> Dict[str, Any]:
    """Chroma only accepts str/int/float/bool metadata values (no None, no lists)."""
    out = {}
    for k, v in meta.items():
        if v is None:
            continue
        if isinstance(v, (list, tuple, set)):
            v = ",".join(str(x) for x in v)
        if isinstance(v, (str, int, float, bool)):
            out[k] = v
        else:
            out[k] = str(v)
    return out


def _make_id(*parts: Any) -> str:
    raw = "|".join(str(p) for p in parts)
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", raw)[:80].strip("-").lower()
    return f"{slug}-{hashlib.sha1(raw.encode('utf-8')).hexdigest()[:8]}"


def _new_chunk(collection: str, header: str, body: str, meta: Dict[str, Any], *id_parts: Any) -> Chunk:
    text = f"{header}\n\n{body.strip()}" if header else body.strip()
    meta = dict(meta)
    meta.setdefault("char_len", len(body))
    return Chunk(id=_make_id(collection, *id_parts), text=text, collection=collection, metadata=_clean_meta(meta))


# ---------------------------------------------------------------------------
# Markdown helpers
# ---------------------------------------------------------------------------

FRONT_MATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.S)


def read_front_matter(text: str) -> Tuple[Dict[str, str], str]:
    m = FRONT_MATTER_RE.match(text)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, text[m.end():]


def strip_md(s: str) -> str:
    """Plain-text version of a heading/title."""
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"[#*_`]+", "", s)
    return re.sub(r"\s+", " ", s).strip()


def split_blocks(text: str) -> List[str]:
    """Split markdown into blocks (paragraphs) without breaking display math,
    code fences or tables."""
    blocks, cur, in_code, in_math = [], [], False, False
    lines = text.split("\n")
    for line in lines:
        st = line.strip()
        if st.startswith("```"):
            in_code = not in_code
            cur.append(line)
            if not in_code:                       # fence closed → end of block
                blocks.append("\n".join(cur)); cur = []
            continue
        if in_code:
            cur.append(line); continue
        if st.count("$$") % 2 == 1:               # opening/closing a multi-line $$ block
            in_math = not in_math
            cur.append(line)
            if not in_math:
                blocks.append("\n".join(cur)); cur = []
            continue
        if in_math:
            cur.append(line); continue
        if not st:
            if cur:
                blocks.append("\n".join(cur)); cur = []
            continue
        # a table is one block: keep consecutive | lines together
        if cur and st.startswith("|") != cur[-1].strip().startswith("|"):
            blocks.append("\n".join(cur)); cur = []
        cur.append(line)
    if cur:
        blocks.append("\n".join(cur))
    return [b for b in (b.strip("\n") for b in blocks) if b.strip()]


def _hard_split(block: str, max_chars: int) -> List[str]:
    """Split one oversized block (long code cell, huge table) on line boundaries,
    preferring blank lines / top-level definitions. Re-opens code fences."""
    lines = block.split("\n")
    fence = lines[0].strip() if lines and lines[0].strip().startswith("```") else None
    body = lines[1:-1] if fence and lines[-1].strip().startswith("```") else lines
    pieces, cur, size = [], [], 0
    for ln in body:
        if cur and size + len(ln) + 1 > max_chars and (not ln.strip() or not ln.startswith((" ", "\t"))):
            pieces.append(cur); cur, size = [], 0
        cur.append(ln); size += len(ln) + 1
        if size > max_chars * 1.5:                # no good break point: cut anyway
            pieces.append(cur); cur, size = [], 0
    if cur:
        pieces.append(cur)
    out = []
    for p in pieces:
        txt = "\n".join(p).strip("\n")
        if not txt.strip():
            continue
        out.append(f"{fence}\n{txt}\n```" if fence else txt)
    return out


def pack_blocks(blocks: List[Any], target: int, max_chars: int, overlap: int,
                get_text=lambda b: b) -> List[List[Any]]:
    """Greedy packing of blocks into groups of ~target chars (never above max_chars
    unless a single block is bigger), repeating the last block(s) of a group at the
    start of the next one as overlap."""
    groups, cur, size = [], [], 0
    for b in blocks:
        t = get_text(b)
        if cur and size + len(t) > max_chars or (cur and size >= target):
            groups.append(cur)
            tail, tail_size = [], 0
            for prev in reversed(cur):
                pt = get_text(prev)
                if tail_size + len(pt) > overlap:
                    break
                tail.insert(0, prev); tail_size += len(pt)
            cur, size = list(tail), tail_size
        cur.append(b); size += len(t) + 2
    if cur and (not groups or any(x not in groups[-1] for x in cur)):
        groups.append(cur)
    return groups


def chunk_body(text: str, cfg: RAGConfig) -> List[str]:
    blocks = []
    for b in split_blocks(text):
        blocks.extend(_hard_split(b, cfg.chunk_max_chars) if len(b) > cfg.chunk_max_chars else [b])
    pieces = ["\n\n".join(g) for g in pack_blocks(blocks, cfg.chunk_target_chars, cfg.chunk_max_chars,
                                                   cfg.chunk_overlap_chars)]
    out: List[str] = []
    for p in pieces:                                  # fold fragments like ")\n```" into the previous piece
        content = re.sub(r"```\w*|\[cell \d+[^\]]*\]", "", p)
        if out and len(strip_md(content)) < 40:
            out[-1] = out[-1] + "\n\n" + p
        elif len(strip_md(content)) >= 15:
            out.append(p)
    return out


# ---------------------------------------------------------------------------
# 1. Lecture slides
# ---------------------------------------------------------------------------

PAGE_RE = re.compile(r"<!--\s*Page\s+(\d+)\s*-->")


def _slide_title(body: str) -> str:
    for line in body.split("\n"):
        if line.strip().startswith("#"):
            t = strip_md(line)
            if t and not t.lower().startswith("prof."):
                return t[:120]
    for line in body.split("\n"):
        t = strip_md(line)
        if t:
            return t[:120]
    return ""


def chunk_slides(path: Path, cfg: Optional[RAGConfig] = None) -> List[Chunk]:
    cfg = cfg or get_config()
    raw = path.read_text(encoding="utf-8")
    fm, body = read_front_matter(raw)
    m = re.search(r"Chapter\s*(\d+)", path.name)
    topic = re.sub(r"^Chapter\s*\d+[_\s]*", "", path.stem.replace("_extracted", "")).strip()
    chapter = course_chapter_for_slides(int(fm.get("Chapter") or (m.group(1) if m else 0)), topic)
    pdf = fm.get("Linked_File", path.name)

    parts = PAGE_RE.split(body)                    # ["", "1", text1, "2", text2, ...]
    slides = [(int(parts[i]), parts[i + 1].strip()) for i in range(1, len(parts) - 1, 2)]
    if not slides and body.strip():
        slides = [(1, body.strip())]

    # merge tiny slides (title / section-divider slides) into the next slide
    merged: List[Tuple[int, int, str]] = []
    carry: Optional[Tuple[int, str]] = None
    for num, txt in slides:
        if carry:
            num0, ctext = carry
            txt = (ctext + "\n\n" + txt).strip()
            carry = None
        else:
            num0 = num
        if len(strip_md(txt)) < 90 and num != slides[-1][0]:
            carry = (num0, txt)
            continue
        if txt:
            merged.append((num0, num, txt))
    if carry and carry[1]:
        merged.append((carry[0], carry[0], carry[1]))

    chunks = []
    for start, end, txt in merged:
        title = _slide_title(txt)
        slide_label = f"Slide {start}" if start == end else f"Slides {start}-{end}"
        citation = f"Chapter {chapter:02d} – {topic}, {slide_label}"
        header = f"[Lecture slides] Chapter {chapter:02d} – {topic} | {slide_label}: {title}"
        pieces = [txt] if len(txt) <= cfg.chunk_max_chars else chunk_body(txt, cfg)
        for i, piece in enumerate(pieces):
            meta = dict(source_type="slides", category="lectures", visibility="student",
                        chapter=chapter, course_chapter=chapter, topic=topic,
                        slide_num=start, slide_end=end, title=title, document=pdf,
                        source_file=path.name, citation=citation, part=i)
            chunks.append(_new_chunk(LECTURE_COLLECTION, header, piece, meta, "slides", chapter, start, i))
    return chunks


# ---------------------------------------------------------------------------
# 2. Textbook (Jurafsky & Martin, SLP3)
# ---------------------------------------------------------------------------

SLP3_CHAPTERS = {
    1: "Introduction", 2: "Words and Tokens", 3: "N-gram Language Models", 4: "Logistic Regression",
    5: "Embeddings", 6: "Neural Networks", 7: "Large Language Models", 8: "Transformers",
    9: "Masked Language Models", 10: "Post-training: Instruction Tuning, Alignment, and Test-Time Compute",
    11: "Retrieval-based Models", 12: "Machine Translation", 13: "RNNs and LSTMs",
    14: "Phonetics and Speech Feature Extraction", 15: "Automatic Speech Recognition", 16: "Text-to-Speech",
    17: "Sequence Labeling for Parts of Speech and Named Entities",
    18: "Context-Free Grammars and Constituency Parsing", 19: "Dependency Parsing",
    20: "Information Extraction: Relations, Events, and Time", 21: "Semantic Role Labeling",
    22: "Lexicons for Sentiment, Affect, and Connotation", 23: "Coreference Resolution",
    24: "Discourse Coherence", 25: "Conversation and its Structure",
}

SEC_RE = re.compile(r"^(\d{1,2})\.(\d{1,2}(?:\.\d{1,2})*)\s+(.{2,})$")       # "3.6.1 Laplace Smoothing"
SEC_TRAIL_RE = re.compile(r"^(.{2,}?)\s+(\d{1,2})\.(\d{1,2}(?:\.\d{1,2})*)$")  # "Dialog Acts 25.2"
CHAP_RE = re.compile(r"^(\d{1,2})\s+([A-Z].{2,})$")                             # "24 Discourse Coherence"
NAMED_SECTIONS = ("summary", "historical notes", "exercises")


def chunk_textbook(path: Path, cfg: Optional[RAGConfig] = None) -> List[Chunk]:
    cfg = cfg or get_config()
    _, body = read_front_matter(path.read_text(encoding="utf-8"))
    lines = body.split("\n")

    chapter: Optional[int] = None
    section, section_title = "", ""
    page = 1
    started = False
    sections: List[Dict[str, Any]] = []             # {chapter, section, title, lines:[(text, page)]}

    def new_section(ch, sec, title):
        sections.append(dict(chapter=ch, section=sec, title=title, lines=[]))

    def add_line(line: str):
        if line.strip() in ("CHAPTER", "**CHAPTER**") or re.fullmatch(r"\s*\d{1,3}\s*", line):
            return                                    # chapter-opening artefacts / stray page numbers
        if sections:
            sections[-1]["lines"].append((line, page))

    for line in lines:
        st = line.strip()
        pm = PAGE_RE.match(st)
        if pm:
            page = int(pm.group(1)); continue
        if st.startswith("<!-- Pages"):
            continue
        if st.startswith("#"):
            h = strip_md(st)
            low = h.lower()
            if not started:
                if re.match(r"^1\s+introduction$", low) or low == "volume i":
                    started = True
                    chapter = 1 if re.match(r"^1\s+introduction$", low) else None
                    if chapter:
                        new_section(1, "1", SLP3_CHAPTERS[1])
                continue
            if low.startswith("bibliography") or low.startswith("subject index"):
                break
            m = SEC_RE.match(h) or None
            mt = SEC_TRAIL_RE.match(h) if not m else None
            if m or mt:
                major = int(m.group(1) if m else mt.group(2))
                minor = m.group(2) if m else mt.group(3)
                title = (m.group(3) if m else mt.group(1)).strip()
                if chapter is None or major in (chapter, chapter + 1):
                    chapter = major
                    new_section(chapter, f"{major}.{minor}", title)
                    continue
            mc = CHAP_RE.match(h)
            if mc and chapter is not None and int(mc.group(1)) == chapter + 1:
                chapter += 1
                new_section(chapter, str(chapter), mc.group(2).strip())
                continue
            if re.fullmatch(r"\d{1,2}", h) and chapter is not None and int(h) == chapter + 1:
                chapter += 1
                new_section(chapter, str(chapter), SLP3_CHAPTERS.get(chapter, ""))
                continue
            if low in NAMED_SECTIONS and chapter is not None:
                new_section(chapter, f"{chapter}", h.title())
                continue
            add_line(f"**{h}**" if h else "")       # other headings stay as bold text
            continue
        if started:
            add_line(line)

    chunks: List[Chunk] = []
    for sec in sections:
        if not sec["lines"]:
            continue
        # build blocks with the page each block starts on
        blocks: List[Tuple[str, int]] = []
        joined = "\n".join(l for l, _ in sec["lines"])
        pages_by_line = [p for _, p in sec["lines"]]
        idx = 0
        for b in split_blocks(joined):
            first_line = b.split("\n", 1)[0].strip()
            j = idx
            while j < len(sec["lines"]) and sec["lines"][j][0].strip() != first_line:
                j += 1
            if j < len(sec["lines"]):
                idx = j
            bpage = pages_by_line[min(idx, len(pages_by_line) - 1)]
            if len(b) > cfg.chunk_max_chars:
                blocks.extend((p, bpage) for p in _hard_split(b, cfg.chunk_max_chars))
            else:
                blocks.append((b, bpage))
        if not blocks or sum(len(t) for t, _ in blocks) < 60:
            continue
        groups = pack_blocks(blocks, cfg.chunk_target_chars, cfg.chunk_max_chars,
                             cfg.chunk_overlap_chars, get_text=lambda x: x[0])
        # a small tail is folded into the previous chunk of the SAME section (keeps citations exact)
        if len(groups) > 1 and sum(len(t) for t, _ in groups[-1]) < 300:
            tail = [b for b in groups[-1] if b not in groups[-2]]
            groups[-2] = groups[-2] + tail
            groups.pop()
        for g in groups:
            body_txt = "\n\n".join(t for t, _ in g)
            chunks.append(_textbook_chunk(sec["chapter"], sec, body_txt, g[0][1], g[-1][1], len(chunks), path))
    return chunks


def _textbook_chunk(ch: int, sec: Dict[str, Any], body: str, p0: int, p1: int, n: int, path: Path) -> Chunk:
    ctitle = SLP3_CHAPTERS.get(ch, "")
    sec_label = f"§{sec['section']} {sec['title']}".strip() if "." in sec["section"] else sec["title"]
    citation = f"Jurafsky & Martin (SLP3), Ch. {ch} {ctitle}, {sec_label}, p. {p0}"
    header = f"[Textbook] Jurafsky & Martin, Speech and Language Processing – Ch. {ch} {ctitle} – {sec_label} (p. {p0})"
    meta = dict(source_type="textbook", category="textbook", visibility="student",
                textbook_chapter=ch, chapter_title=ctitle,
                course_chapter=TEXTBOOK_TO_COURSE_CHAPTER.get(ch, -1),
                section=sec["section"], section_title=sec["title"], page=p0, page_end=p1,
                title=sec["title"], document="jurafsky_martin_slp3.pdf", source_file=path.name,
                citation=citation)
    return _new_chunk(REFERENCE_COLLECTION, header, body, meta, "textbook", ch, sec["section"], p0, n)


# ---------------------------------------------------------------------------
# 3. Research papers (plain text with "### Page N" markers, hard-wrapped lines)
# ---------------------------------------------------------------------------

PAPER_PAGE_RE = re.compile(r"^#{1,4}\s*Page\s+(\d+)\s*$")
PAPER_SEC_RE = re.compile(r"^(\d{1,2}(?:\.\d{1,2})*)\s+([A-Z][A-Za-z][^.]{1,70})$")


def chunk_paper(path: Path, cfg: Optional[RAGConfig] = None) -> List[Chunk]:
    cfg = cfg or get_config()
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    title = strip_md(next((l for l in lines if l.startswith("# ")), path.stem))
    m = re.match(r"([a-z]+)(\d{4})", path.stem)
    author, year = (m.group(1).capitalize(), m.group(2)) if m else (path.stem, "")
    short = f"{author} et al. ({year})" if year else author
    title_clean = re.sub(r"\s*\([^)]*\d{4}\)\s*$", "", title)

    paras: List[Tuple[str, int, str]] = []          # (text, page, section)
    page, section, cur = 1, "", []
    cur_page = 1

    def flush():
        nonlocal cur
        if cur:
            paras.append((" ".join(cur).strip(), cur_page, section))
            cur = []

    for raw in lines:
        st = raw.strip()
        pm = PAPER_PAGE_RE.match(st)
        if pm:
            page = int(pm.group(1)); continue
        if not st or st == "---" or st.startswith("# ") or st.startswith("- **"):
            flush(); continue
        if re.fullmatch(r"references|bibliography", st.lower()):
            flush(); break
        sm = PAPER_SEC_RE.match(st)
        if sm and len(st) < 60:
            flush(); section = f"{sm.group(1)} {sm.group(2)}"
            continue
        if not cur:
            cur_page = page
        if cur and cur[-1].endswith("-") and st[:1].islower():
            cur[-1] = cur[-1][:-1] + st
        else:
            cur.append(st)
        if st.endswith((".", ":", "?")) and len(st) < 65:      # short line ending a sentence: paragraph end
            flush()
    flush()

    blocks = [(t, p, s) for t, p, s in paras if len(t) > 30]
    groups = pack_blocks(blocks, cfg.chunk_target_chars, cfg.chunk_max_chars, cfg.chunk_overlap_chars,
                         get_text=lambda x: x[0])
    chunks = []
    for i, g in enumerate(groups):
        body = "\n\n".join(t for t, _, _ in g)
        p0, sec = g[0][1], next((s for _, _, s in g if s), "")
        sec_part = f", §{sec}" if sec else ""
        citation = f"{short}, {title_clean}{sec_part}, p. {p0}"
        header = f"[Research paper] {short} – {title_clean}{sec_part} (p. {p0})"
        meta = dict(source_type="paper", category="papers", visibility="student", course_chapter=-1,
                    paper=short, title=title_clean, section=sec, page=p0, document=path.stem + ".pdf",
                    source_file=path.name, citation=citation)
        chunks.append(_new_chunk(REFERENCE_COLLECTION, header, body, meta, "paper", path.stem, i))
    return chunks


# ---------------------------------------------------------------------------
# 4. Labs (structured JSON produced by the notebook extractor)
# ---------------------------------------------------------------------------

CELL_MARK_RE = re.compile(r"<!--\s*cell\s+(\d+)\s*\|\s*code\s*-->")
CELL_HIDDEN_RE = re.compile(r"<!--\s*cell\s+(\d+):\s*solution code removed[^>]*-->")


def chunk_lab(path: Path, cfg: Optional[RAGConfig] = None) -> List[Chunk]:
    cfg = cfg or get_config()
    data = json.loads(path.read_text(encoding="utf-8"))
    meta0 = data.get("metadata", {})
    lab = int(meta0.get("Lab", 0) or 0)
    title = strip_md(meta0.get("Title", path.stem))
    notebook = meta0.get("Notebook", "")
    lab_name = re.sub(r"_structured$", "", path.stem)
    chunks: List[Chunk] = []
    for key, collection, category, visibility in (
            ("student_sections", LECTURE_COLLECTION, "labs", "student"),
            ("instructor_sections", EVAL_COLLECTION, "lab_solutions", "instructor")):
        for si, sec in enumerate(data.get(key, [])):
            text = sec.get("text", "")
            text = CELL_HIDDEN_RE.sub(lambda m: f"[cell {m.group(1)}: solution hidden]", text)
            text = CELL_MARK_RE.sub(lambda m: f"[cell {m.group(1)}]", text)
            if len(strip_md(text)) < 40:
                continue
            section = re.sub(r"\s*\(part \d+\)$", "", sec.get("section", ""))
            for pi, piece in enumerate(chunk_body(text, cfg)):
                cells = [int(c) for c in re.findall(r"\[cell (\d+)", piece)] or sec.get("cells", [])
                cell_part = ""
                if cells:
                    cell_part = f", cell {cells[0]}" if len(set(cells)) == 1 else f", cells {min(cells)}-{max(cells)}"
                citation = f"Lab {lab:02d} – {title} ({lab_name.split('_', 1)[-1]}), {section}{cell_part}"
                header = f"[Lab {lab:02d}{' – SOLUTION' if visibility == 'instructor' else ''}] {title} – {section}"
                meta = dict(source_type="lab", category=category, visibility=visibility, lab=lab,
                            course_chapter=LAB_TO_COURSE_CHAPTER.get(lab, -1), title=title, section=section,
                            notebook=notebook, cells=sorted(set(cells)), has_code="```" in piece,
                            document=Path(notebook).name or lab_name, source_file=path.name, citation=citation)
                chunks.append(_new_chunk(collection, header, piece, meta, "lab", visibility, lab_name, si, pi))
    return chunks


# ---------------------------------------------------------------------------
# 5. Past exams & quizzes (structured JSON produced by the exam extractor)
# ---------------------------------------------------------------------------

def _short(s: str, n: int) -> str:
    s = (s or "").strip()
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + " …"


def chunk_exam(path: Path, cfg: Optional[RAGConfig] = None) -> List[Chunk]:
    cfg = cfg or get_config()
    data = json.loads(path.read_text(encoding="utf-8"))
    meta0 = data.get("metadata", {})
    exam_title = meta0.get("Title", path.stem)
    items = {it["item_id"]: it for it in data.get("items", [])}
    chunks: List[Chunk] = []
    for it in data.get("items", []):
        if it.get("level") in ("preamble", None):
            continue
        q = (it.get("question_md") or "").strip()
        a = (it.get("answer_md") or "").strip()
        is_question = it.get("level") in ("question", "subquestion")
        if not is_question and len(q) < 120 and not a:
            continue                                   # bare "Exercise 1" headings
        # parent statements (exercise / part) give the data the question refers to
        ctx = []
        parts = it["item_id"].split("/")
        for depth in range(1, len(parts)):
            parent = items.get("/".join(parts[:depth]))
            if parent and (parent.get("question_md") or "").strip():
                ctx.append(_short(parent["question_md"], 700))
        context = "\n\n".join(ctx)
        pts = it.get("points")
        pts_txt = f" ({pts:g} pts)" if isinstance(pts, (int, float)) else ""
        label = it.get("label", it["item_id"])
        citation = f"{exam_title} – {label}"
        base_meta = dict(exam=exam_title, exam_type=meta0.get("Exam_Type", ""),
                         academic_year=meta0.get("Academic_Year", ""), item_id=it["item_id"],
                         label=label, points=pts if isinstance(pts, (int, float)) else -1.0,
                         course_chapter=-1, document=meta0.get("Linked_File", path.name),
                         source_file=path.name, citation=citation)
        if q and len(strip_md(q)) >= 40:
            body = (f"Context:\n{context}\n\nQuestion:\n{q}" if context else q)
            for pi, piece in enumerate(chunk_body(body, cfg)):
                chunks.append(_new_chunk(
                    LECTURE_COLLECTION, f"[Past exam question] {exam_title} – {label}{pts_txt}", piece,
                    dict(base_meta, source_type="exam_question", category="exam_questions", visibility="student"),
                    "examq", path.stem, it["item_id"], pi))
        if len(strip_md(q)) + len(strip_md(a)) >= 60:
            rubric = "\n".join(f"- {r.get('text', '')}" for r in it.get("rubric", []) if r.get("text"))
            body = "\n\n".join(x for x in (
                f"Context:\n{context}" if context else "",
                f"Question:\n{q}" if q else "",
                f"Solution:\n{a}" if a else "",
                f"Marking scheme:\n{rubric}" if rubric else "") if x)
            for pi, piece in enumerate(chunk_body(body, cfg)):
                chunks.append(_new_chunk(
                    EVAL_COLLECTION, f"[Exam solution – INSTRUCTOR ONLY] {exam_title} – {label}{pts_txt}", piece,
                    dict(base_meta, source_type="exam_solution", category="exam_solutions", visibility="instructor"),
                    "exams", path.stem, it["item_id"], pi))
    return chunks


# ---------------------------------------------------------------------------
# Corpus-level entry points
# ---------------------------------------------------------------------------

def _find(markdown_dir: Path, *names: str) -> Optional[Path]:
    for n in names:
        for p in markdown_dir.glob(n):
            if p.is_dir():
                return p
    return None


def build_all_chunks(cfg: Optional[RAGConfig] = None, verbose: bool = True) -> List[Chunk]:
    """Chunk every source found under data/processed/markdown/."""
    cfg = cfg or get_config()
    md = cfg.markdown_dir
    found: List[Chunk] = []
    report = []

    slides_dir = _find(md, "Data_Extracted_Slides", "slides", "lectures")
    if slides_dir:
        for p in sorted(slides_dir.glob("*.md")):
            found.extend(c := chunk_slides(p, cfg)); report.append(("slides", p.name, len(c)))
    book_dir = _find(md, "Data_Extracted_Textbook", "textbook")
    if book_dir:
        for p in sorted(book_dir.glob("*.md")):
            found.extend(c := chunk_textbook(p, cfg)); report.append(("textbook", p.name, len(c)))
    papers_dir = _find(md, "Data_Extracted_Papers", "papers")
    if papers_dir:
        for p in sorted(papers_dir.glob("*.md")):
            found.extend(c := chunk_paper(p, cfg)); report.append(("paper", p.name, len(c)))
    labs_dir = _find(md, "Data_Extracted_Labs", "labs")
    if labs_dir:
        for p in sorted(labs_dir.glob("*_structured.json")):
            found.extend(c := chunk_lab(p, cfg)); report.append(("lab", p.name, len(c)))
    exams_dir = _find(md, "Data_Extracted_Exams", "exams", "exams_and_quizzes")
    if exams_dir:
        for p in sorted(exams_dir.glob("*_structured.json")):
            found.extend(c := chunk_exam(p, cfg)); report.append(("exam", p.name, len(c)))

    # ids must be unique inside a collection
    seen: Dict[str, int] = {}
    for c in found:
        if c.id in seen:
            seen[c.id] += 1
            c.id = f"{c.id}-{seen[c.id]}"
        else:
            seen[c.id] = 0

    if verbose:
        by_coll: Dict[str, int] = {}
        by_type: Dict[str, int] = {}
        for c in found:
            by_coll[c.collection] = by_coll.get(c.collection, 0) + 1
            by_type[c.metadata.get("category", "?")] = by_type.get(c.metadata.get("category", "?"), 0) + 1
        print(f"Chunked {len(report)} files → {len(found)} chunks")
        for k, v in sorted(by_coll.items()):
            print(f"  {k:20s} {v:6d}")
        print("  by category: " + ", ".join(f"{k}={v}" for k, v in sorted(by_type.items())))
    return found


def save_chunks(chunks: Iterable[Chunk], cfg: Optional[RAGConfig] = None) -> Dict[str, Path]:
    """Write one JSONL file per collection to data/processed/chunks/ (easy to inspect)."""
    cfg = cfg or get_config()
    cfg.chunks_dir.mkdir(parents=True, exist_ok=True)
    files: Dict[str, Any] = {}
    paths = {}
    for c in chunks:
        if c.collection not in files:
            paths[c.collection] = cfg.chunks_dir / f"{c.collection}.jsonl"
            files[c.collection] = open(paths[c.collection], "w", encoding="utf-8")
        files[c.collection].write(json.dumps(c.to_dict(), ensure_ascii=False) + "\n")
    for f in files.values():
        f.close()
    return paths


def load_chunks(cfg: Optional[RAGConfig] = None) -> List[Chunk]:
    cfg = cfg or get_config()
    out = []
    for p in sorted(cfg.chunks_dir.glob("*.jsonl")):
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.strip():
                d = json.loads(line)
                out.append(Chunk(d["id"], d["text"], d["collection"], d.get("metadata", {})))
    return out


if __name__ == "__main__":
    chunks = build_all_chunks()
    for coll, p in save_chunks(chunks).items():
        print(f"saved {coll} → {p}")

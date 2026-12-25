"""
Exercise bank cleaner (data/sft/exercise_bank.jsonl).

Fixes found in the December data-quality review:

1. Final exam 2024-25 MCQs (EX-FIN24-*): the original extraction copied the
   first option into all four slots and dropped the shared data some questions
   refer to ("for this data"). They are rebuilt from the structured exam
   extraction: real options, the official answer letter (checked against the
   bank), the answer text as explanation, and the Part I training data as
   context. Questions whose options cannot be recovered are flagged
   needs_review instead of guessed.
2. Generated calculation items always had the correct value in slot A
   (225/225). Their options are shuffled with a seed derived from the item id,
   so letters are balanced and the result is reproducible. Official exam and
   quiz MCQs keep their original order: they must match the real paper.
3. Quiz 1 questions ending in a stray "s" left by the PDF extraction.
4. Phase 2: Q7's regex options copied from the original PDF; distinct
   distractors for 5 calculation items whose options repeated a value; the
   6 PP-attachment items corrected from C_n to C_(n+1) parse trees.
5. The 8 BPE items (EX-BPE-*) treated whole words as single symbols, so the
   "first merge" was just the most frequent word. They now split words into
   characters and ask for the most frequent character pair (or tied pairs).

The script is idempotent: running it again on its own output changes nothing.

    python -m src.data_processing.clean_exercise_bank          # clean in place
    python -m src.data_processing.clean_exercise_bank --check  # report only
"""

import argparse
import ast
import hashlib
import json
import math
import random
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[2]
BANK_PATH = PROJECT_ROOT / "data" / "sft" / "exercise_bank.jsonl"
FINAL_2024_PATH = (PROJECT_ROOT / "data" / "processed" / "markdown" / "Data_Extracted_Exams"
                   / "NLP final exam with answers 2024-2025_structured.json")

# Option markers "A. " / "B) ". An uppercase letter right before the marker
# means it is part of a word ("PhD. "), not a marker; a lowercase one does not
# ("princessC. king" is two options run together by the PDF extraction).
_OPTION_MARK = re.compile(r"(?<![A-Z])([A-D])[.)]\s+")

# Options the extraction mangled beyond automatic repair, transcribed from the
# structured exam's question_md (the text is there, only the markers are lost).
MANUAL_OPTIONS: Dict[str, Dict[str, str]] = {
    # "B." marker lost and "words" pushed to the end of the question block.
    "EX-FIN24-Q11": {
        "A": "Replacing the rare words with a zero vector to reduce noise",
        "B": "Using random word pairs from the corpus to speed up training",
        "C": "Using the most frequent words in the corpus as negative examples to reduce the impact of rare words",
        "D": "Using a set of randomly selected words as negative examples to improve training efficiency",
    },
    # The OCR turned the regexes into LaTeX; copied from the PDF's text layer
    # (data/raw/exams_and_quizzes/NLP  final exam - with answers - 22Jan2024.pdf, p. 3).
    "EX-FIN24-Q07": {
        "A": r"\w+|\'\w+",
        "B": r"\w+|\S+",
        "C": r"[a-zA-Z]+(-[a-zA-Z]+)?",
        "D": r"\w+|\S+|\'\w+",
    },
}

# Explanations the extraction garbled, from the same PDF text layer.
MANUAL_EXPLANATIONS: Dict[str, str] = {
    # Official key. Note: \w+|\'\w+ splits "don't" into "don" + "'t", so the
    # key is debatable; it is kept because the bank must match the paper.
    "EX-FIN24-Q07": r"\w+|\'\w+ (official answer key)",
}

# Generated calculation items whose distractor generator repeated a value.
# Full option set per item: the correct value (checked by hand) plus distinct
# wrong values that model a real mistake. Letters are assigned by the shuffle.
MANUAL_OPTION_VALUES: Dict[str, Dict[str, Any]] = {
    # F1 = 2PR/(P+R) = 0.8182. Wrong: recall, precision, arithmetic mean of
    # P and R (accuracy is 0.9000 here too, so it cannot be a distinct option).
    "EX-MET-03": {"correct": "0.8182", "values": ["0.8182", "0.7500", "0.9000", "0.8250"]},
    "EX-MET-05": {"correct": "0.8182", "values": ["0.8182", "0.7500", "0.9000", "0.8250"]},
    # n(n+1)/2 = 10 cells. Wrong: n^2, n(n-1)/2, n(n+1) (forgot to halve).
    "EX-CKY-CELLS-02": {"correct": "10", "values": ["10", "16", "6", "20"]},
    # PMI = log2(0.005) = -7.6439, PPMI = 0. Wrong: PMI without the max,
    # sign error, natural log.
    "EX-PPMI-06": {"correct": "0.0000", "values": ["0.0000", "-7.6439", "7.6439", "-5.2983"]},
    # sin(0) = 0. Wrong: cos(0) (odd dimension), sin(1) and cos(1) (pos = 1).
    "EX-PE-01": {"correct": "0.000000", "values": ["0.000000", "1.000000", "0.841471", "0.540302"]},
}

# Items that cannot be repaired from the data we have. They stay in the file
# (so nobody re-adds them) but the quiz generator and the SFT builder skip them.
NEEDS_REVIEW: Dict[str, str] = {}


# --------------------------------------------------------------------------- helpers

def _flatten(md: str) -> str:
    """Markdown block -> one line: drop code fences and list bullets, squeeze spaces."""
    text = md.replace("```", " ")
    text = re.sub(r"(^|\n)\s*-\s+", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_mcq(question_md: str) -> Tuple[Optional[str], Optional[Dict[str, str]]]:
    """
    Split an extracted exam question into (stem, {letter: option}).
    Uses the first occurrence of each letter, so options printed out of
    order (D before A) are still found. Returns (None, None) unless the
    letters are exactly A-C or A-D.
    """
    text = _flatten(question_md)
    first: Dict[str, Tuple[int, int]] = {}
    for m in _OPTION_MARK.finditer(text):
        first.setdefault(m.group(1), (m.start(), m.end()))
    if sorted(first) not in (list("ABC"), list("ABCD")):
        return None, None
    marks = sorted((pos, letter) for letter, pos in first.items())
    stem = text[:marks[0][0][0]].strip()
    stem = re.sub(r"^\(\d+\)\s*", "", stem)
    options = {}
    for i, ((_, end), letter) in enumerate(marks):
        stop = marks[i + 1][0][0] if i + 1 < len(marks) else len(text)
        options[letter] = text[end:stop].strip()
    return stem, dict(sorted(options.items()))


def parse_answer_letter(answer_md: str) -> Optional[str]:
    m = re.search(r"Answer:\s*\**\s*([A-D])\b", answer_md)
    return m.group(1) if m else None


def clean_answer_text(answer_md: str) -> str:
    """Official answer block -> explanation: no bold, no 'Answer: X', no point counts."""
    # Only the bold markers around "Answer: ..." go: "**" inside formulas is
    # Python's power operator (1**2) and must stay.
    text = re.sub(r"^\*\*|\*\*$", "", _flatten(answer_md).strip())
    text = re.sub(r"\s*\*\*\s*$", "", text)
    text = re.sub(r"^\s*Answer:\s*[A-D]\s*[.,)]?\s*", "", text)
    text = re.sub(r"\s*points\*\*", " points", text)
    text = re.sub(r"\b\d+(\.\d+)?\s*points?\b", "", text)
    text = re.sub(r"\s+", " ", text).strip(" ,.")
    return text


def _seed(item_id: str) -> int:
    return int(hashlib.sha256(item_id.encode("utf-8")).hexdigest()[:16], 16)


def _value_key(v: str) -> Tuple[int, float, str]:
    """Canonical sort key for option values: numbers by value, then text."""
    try:
        return (0, float(v), v)
    except ValueError:
        return (1, 0.0, v)


# --------------------------------------------------------------------------- fixes

def rebuild_final_2024(rows: List[Dict[str, Any]], exam_path: Path = FINAL_2024_PATH) -> List[str]:
    """Rebuild EX-FIN24-Qnn from the structured exam. Returns a log of changes."""
    items = json.loads(exam_path.read_text(encoding="utf-8"))["items"]
    questions = {it["question"]: it for it in items
                 if it["level"] == "question" and it["exercise"] == "1"}
    # Keep the part intro's line breaks: it lists one training sentence per line.
    part_context = {it["part"]: re.sub(r"\n\s*\n+", "\n", it["question_md"]).strip()
                    for it in items if it["level"] == "part" and it["exercise"] == "1"}
    log = []
    for row in rows:
        m = re.fullmatch(r"EX-FIN24-Q(\d+)", row["id"])
        if not m:
            continue
        src = questions.get(str(int(m.group(1))))
        if src is None:
            log.append(f"{row['id']}: not found in the exam extraction, left unchanged")
            continue
        stem, options = parse_mcq(src["question_md"])
        options = MANUAL_OPTIONS.get(row["id"], options)
        if stem is None:
            stem = _flatten(src["question_md"].split("A.")[0])
            stem = re.sub(r"^\(\d+\)\s*", "", stem)
        letter = parse_answer_letter(src["answer_md"])
        if letter and letter != row["correct_answer"]:
            log.append(f"{row['id']}: exam answer {letter} differs from bank {row['correct_answer']}, using exam")
        # Part I questions all use the training data given once for the part;
        # Part II questions are self-contained.
        context = part_context.get(src["part"], "") if src["part"] == "I" else ""
        context = re.sub(r"^Part I\.\s*", "", context)
        question = f"{context}\n\n{stem}" if context else stem

        if options and len(set(options.values())) == len(options):
            row["options"] = options
        row["question"] = question
        row["correct_answer"] = letter or row["correct_answer"]
        row["explanation"] = MANUAL_EXPLANATIONS.get(row["id"]) or clean_answer_text(src["answer_md"])
        row["source"] = f"{src['source_file']} :: {src['item_id']}"
        log.append(f"{row['id']}: rebuilt from {src['item_id']}")
    return log


def strip_stray_s(rows: List[Dict[str, Any]]) -> List[str]:
    log = []
    for row in rows:
        fixed = re.sub(r"\s+s\s*$", "", row["question"])
        if fixed != row["question"]:
            row["question"] = fixed
            log.append(f"{row['id']}: removed stray trailing 's'")
    return log


def apply_manual_option_values(rows: List[Dict[str, Any]]) -> List[str]:
    log = []
    for row in rows:
        fix = MANUAL_OPTION_VALUES.get(row["id"])
        if not fix:
            continue
        if sorted(row["options"].values()) != sorted(fix["values"]):
            row["options"] = dict(zip("ABCD", fix["values"]))
            row["correct_answer"] = "ABCD"[fix["values"].index(fix["correct"])]
            log.append(f"{row['id']}: distinct distractors")
    return log


def _catalan(n: int) -> int:
    return math.comb(2 * n, n) // (n + 1)


def fix_pp_attachment_catalan(rows: List[Dict[str, Any]]) -> List[str]:
    """
    EX-AMB-CAT-0n claimed n PPs give C_n parse trees, so one PP gave a single
    tree. A verb phrase "V NP" followed by n PPs has C_(n+1) trees (Church &
    Patil 1982): "saw the man with the telescope" has 2 (the PP attaches to
    "man" or to "saw"). Question, answer, explanation and distractors are
    regenerated from n; the old answer C_n is kept as a distractor.
    """
    log = []
    for row in rows:
        m = re.fullmatch(r"EX-AMB-CAT-(\d+)", row["id"])
        if not m:
            continue
        n = int(m.group(1))
        correct = _catalan(n + 1)
        wrong = []
        for v in (_catalan(n), 2 ** n, n + 1, math.factorial(n + 1), _catalan(n + 2), 2 ** (n + 1), 3 ** n):
            if v != correct and v not in wrong:
                wrong.append(v)
        values = [str(correct)] + [str(v) for v in wrong[:3]]
        question = (
            f"Consider a verb phrase of the form V NP followed by n = {n} prepositional phrase"
            f"{'s (PPs)' if n > 1 else ' (PP)'}, e.g. \"saw the man with the telescope\" for n = 1. "
            f"Each PP may attach to the verb or to any noun phrase before it, without crossing. "
            f"How many distinct parse trees are possible due to this attachment ambiguity "
            f"(Catalan number C_{n + 1})?")
        explanation = (
            "The number of non-crossing attachments of n PPs after V NP is the Catalan number "
            "C_{n+1} (Church & Patil, 1982):\n"
            f"$$C_{{{n + 1}}} = \\frac{{1}}{{{n + 2}}} \\binom{{{2 * n + 2}}}{{{n + 1}}} = {correct}$$\n"
            "For n = 1, \"saw the man with the telescope\" has 2 trees: the PP modifies \"man\" "
            "or \"saw\".")
        if row["question"] != question or row["explanation"] != explanation \
                or sorted(row["options"].values()) != sorted(values):
            row["question"], row["explanation"] = question, explanation
            row["options"] = dict(zip("ABCD", values))
            row["correct_answer"] = "A"
            log.append(f"{row['id']}: answer corrected to C_{n + 1} = {correct}")
    return log


def _bpe_corpus(question: str) -> Dict[str, int]:
    """Word -> frequency from the corpus dict in a BPE question, in either the
    old whole-word form ('low </w>') or the fixed character form ('l o w </w>')."""
    corpus = ast.literal_eval(re.search(r"\{[^{}]*\}", question).group(0))
    return {key.replace("</w>", "").replace(" ", ""): freq for key, freq in corpus.items()}


def _pair_str(pairs: List[Tuple[str, str]]) -> str:
    return " and ".join(f"('{a}', '{b}')" for a, b in pairs)


def fix_bpe_first_merge(rows: List[Dict[str, Any]]) -> List[str]:
    """
    EX-BPE-0n treated whole words as single symbols, so the "first merge" was
    just (most frequent word, </w>): that is not BPE, which starts from single
    characters. The corpus is kept; each word is split into characters + </w>,
    adjacent pairs are counted weighted by word frequency, and the answer is the
    most frequent pair. Four corpora have a tie for the top count, so the
    question asks for every pair reaching it. Options list pairs only (showing
    the counts would give the answer away); one distractor is the old
    whole-word answer, the misconception the broken items taught.
    """
    log = []
    for row in rows:
        if not re.fullmatch(r"EX-BPE-\d+", row["id"]):
            continue
        corpus = _bpe_corpus(row["question"])
        counts: Dict[Tuple[str, str], int] = {}
        sources: Dict[Tuple[str, str], List[str]] = {}
        for word, freq in corpus.items():
            symbols = list(word) + ["</w>"]
            pairs = list(zip(symbols, symbols[1:]))
            for pair in dict.fromkeys(pairs):
                n = pairs.count(pair)
                counts[pair] = counts.get(pair, 0) + n * freq
                sources.setdefault(pair, []).append(f"{word} {freq}" if n == 1 else f"{word} {n}×{freq}")
        tiers = sorted(set(counts.values()), reverse=True)
        tier = [sorted(p for p, c in counts.items() if c == t) for t in tiers[:3]]
        top_word = max(corpus, key=corpus.get)
        values = [_pair_str(tier[0]), _pair_str(tier[1][:2]), _pair_str(tier[2][:2]),
                  f"('{top_word}', '</w>')"]
        split = "{" + ", ".join(f"'{' '.join(w)} </w>': {f}" for w, f in corpus.items()) + "}"
        question = (
            "In BPE, every word starts as a sequence of single characters followed by the "
            f"end-of-word marker </w>. Given the corpus with word frequencies {split}, which "
            "adjacent symbol pair has the highest frequency and is merged first? If several "
            "pairs tie, choose the option that lists all of them.")
        lines = [f"- {_pair_str([p])}: {' + '.join(sources[p])} = {counts[p]}"
                 for t in tier[:2] for p in t]
        best = tier[0]
        if len(best) == 1:
            verdict = (f"The highest count is {tiers[0]}, reached only by {_pair_str(best)}, so the "
                       f"first merge creates the new symbol '{best[0][0]}{best[0][1]}'.")
        else:
            verdict = (f"The highest count is {tiers[0]}, reached by {_pair_str(best)}. They tie, so "
                       "either could be merged first; an implementation breaks the tie with a "
                       "fixed rule, such as taking the first pair it found.")
        explanation = (
            f"BPE starts from single characters, so the corpus is {split}. Count every adjacent "
            "pair, weighted by the frequency of the words it appears in (twice if it appears "
            "twice in a word):\n" + "\n".join(lines) + f"\n\n{verdict} Answering "
            f"('{top_word}', '</w>') treats a whole word as one symbol, which BPE never does "
            "at the start.")
        if row["question"] != question or row["explanation"] != explanation \
                or sorted(row["options"].values()) != sorted(values):
            row["question"], row["explanation"] = question, explanation
            row["options"] = dict(zip("ABCD", values))
            row["correct_answer"] = "A"
            log.append(f"{row['id']}: first merge corrected to {_pair_str(best)} = {tiers[0]}")
    return log


def balance_calculation_options(rows: List[Dict[str, Any]]) -> List[str]:
    """
    Shuffle generated calculation items' options with a per-id seed.
    Options are first put in a canonical order, so the result depends only on
    the id and the set of values: running it twice gives the same file.
    """
    log = []
    for row in rows:
        if row.get("type") != "calculation" or not isinstance(row.get("options"), dict):
            continue
        correct_value = row["options"][row["correct_answer"]]
        values = sorted(row["options"].values(), key=_value_key)
        random.Random(_seed(row["id"])).shuffle(values)
        letters = sorted(row["options"])
        new_options = dict(zip(letters, values))
        new_letter = next(k for k, v in new_options.items() if v == correct_value)
        if new_options != row["options"]:
            log.append(f"{row['id']}: answer {row['correct_answer']} -> {new_letter}")
        row["options"], row["correct_answer"] = new_options, new_letter
    return log


DUPLICATE_OPTIONS_REASON = ("Two or more options have the same value, so the question is "
                            "ambiguous; replace the duplicated distractors.")


def flag_needs_review(rows: List[Dict[str, Any]]) -> List[str]:
    """
    Set needs_review on the items in NEEDS_REVIEW and on any item whose options
    repeat a value; clear it everywhere else. This function owns the flag: to
    flag an item by hand, add it to NEEDS_REVIEW rather than editing the JSONL.
    """
    log = []
    for row in rows:
        reason = NEEDS_REVIEW.get(row["id"])
        options = row.get("options")
        if not reason and isinstance(options, dict) and len(set(map(str, options.values()))) < len(options):
            reason = DUPLICATE_OPTIONS_REASON
        if reason and row.get("needs_review") != reason:
            row["needs_review"] = reason
            log.append(f"{row['id']}: flagged needs_review")
        elif not reason and "needs_review" in row:
            del row["needs_review"]
            log.append(f"{row['id']}: needs_review cleared")
    return log


def clean_bank(rows: List[Dict[str, Any]], exam_path: Path = FINAL_2024_PATH) -> Dict[str, List[str]]:
    """Apply every fix in place; returns the change log per fix."""
    return {
        "final_2024_rebuilt": rebuild_final_2024(rows, exam_path),
        "stray_s_removed": strip_stray_s(rows),
        "distinct_distractors": apply_manual_option_values(rows),
        "pp_attachment_corrected": fix_pp_attachment_catalan(rows),
        "bpe_first_merge_corrected": fix_bpe_first_merge(rows),
        "calculation_options_shuffled": balance_calculation_options(rows),
        "needs_review": flag_needs_review(rows),
    }


def load_bank(path: Path = BANK_PATH) -> List[Dict[str, Any]]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def write_bank(rows: List[Dict[str, Any]], path: Path = BANK_PATH) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="report changes without writing")
    args = parser.parse_args()

    rows = load_bank()
    log = clean_bank(rows)
    for fix, entries in log.items():
        print(f"{fix}: {len(entries)}")
        for e in entries[:5]:
            print("   ", e)
        if len(entries) > 5:
            print(f"    ... {len(entries) - 5} more")
    if args.check:
        print("\n--check: nothing written.")
    else:
        write_bank(rows)
        print(f"\nWrote {len(rows)} items to {BANK_PATH.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    main()

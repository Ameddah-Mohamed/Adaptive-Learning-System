"""
Safety Layer (Yacine's module: Grader, Sandbox & Safety).

Two responsibilities:

1. **Plagiarism detection** — token-similarity between student submissions,
   pairwise batch checking with verdicts (identical / highly_similar /
   suspicious), shared-phrase evidence for the UI, and reference-answer
   comparison (students copying the model answer). Flagged pairs are persisted
   to the SQLite table ``plagiarism_flags`` with the exact schema agreed with
   the Instructor Dashboard:

       CREATE TABLE IF NOT EXISTS plagiarism_flags (
           id                 INTEGER PRIMARY KEY AUTOINCREMENT,
           student_id         TEXT NOT NULL,
           matched_student_id TEXT,
           task_id_or_problem TEXT,
           similarity_score   REAL,
           acknowledged       INTEGER DEFAULT 0,
           created_at         TEXT DEFAULT (datetime('now'))
       );

2. **Code review** — security + best-practice linting of tutor-suggested code
   before it is shown to students (and of student code in the code-review
   endpoint): reuses the sandbox AST rules for security, and adds best
   practice checks (mutable defaults, bare ``except``, TODO/FIXME leftovers…).
"""

from __future__ import annotations

import ast
import re
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional

from src.evaluator.sandbox_runner import find_security_violations

# Verdict thresholds on the 0..1 similarity scale.
IDENTICAL_AT = 0.97
HIGHLY_SIMILAR_AT = 0.88

_TOKEN_RE = re.compile(r"[a-z0-9_]+")


# --------------------------------------------------------------------------- #
# Text similarity
# --------------------------------------------------------------------------- #

def _normalize_text(text: str) -> str:
    """Lowercase, keep word characters and math-ish tokens, collapse repeats."""
    lowered = (text or "").lower()
    lowered = re.sub(r"[$\\{}]|\\[a-zA-Z]+", " ", lowered)
    lowered = re.sub(r"√", " sqrt ", lowered)
    return lowered


def _tokens(text: str) -> List[str]:
    return _TOKEN_RE.findall(_normalize_text(text))


def _token_frequencies(tokens: List[str]) -> Dict[str, int]:
    freq: Dict[str, int] = {}
    for tok in tokens:
        freq[tok] = freq.get(tok, 0) + 1
    return freq


def _cosine(freq_a: Dict[str, int], freq_b: Dict[str, int]) -> float:
    if not freq_a or not freq_b:
        return 0.0
    common = set(freq_a) & set(freq_b)
    dot = sum(freq_a[t] * freq_b[t] for t in common)
    norm_a = sum(v * v for v in freq_a.values()) ** 0.5
    norm_b = sum(v * v for v in freq_b.values()) ** 0.5
    return dot / (norm_a * norm_b) if norm_a and norm_b else 0.0


def _jaccard(set_a: set, set_b: set) -> float:
    union = set_a | set_b
    return len(set_a & set_b) / len(union) if union else 0.0


def _lcs_ratio(tokens_a: List[str], tokens_b: List[str]) -> float:
    """Longest-common-subsequence length relative to the shorter text."""
    if not tokens_a or not tokens_b:
        return 0.0
    prev = [0] * (len(tokens_b) + 1)
    for i in range(1, len(tokens_a) + 1):
        cur = [0] * (len(tokens_b) + 1)
        for j in range(1, len(tokens_b) + 1):
            if tokens_a[i - 1] == tokens_b[j - 1]:
                cur[j] = prev[j - 1] + 1
            else:
                cur[j] = max(prev[j], cur[j - 1])
        prev = cur
    return prev[len(tokens_b)] / min(len(tokens_a), len(tokens_b))


def similarity_score(text_a: str, text_b: str) -> float:
    """Blended token similarity in [0, 1]: cosine (50%), Jaccard (25%),
    longest-common-subsequence ratio (25%). Identical texts -> 1.0."""
    toks_a, toks_b = _tokens(text_a), _tokens(text_b)
    if not toks_a or not toks_b:
        return 0.0
    if toks_a == toks_b:
        return 1.0
    cosine = _cosine(_token_frequencies(toks_a), _token_frequencies(toks_b))
    jaccard = _jaccard(set(toks_a), set(toks_b))
    lcs = _lcs_ratio(toks_a, toks_b)
    return round(0.5 * cosine + 0.25 * jaccard + 0.25 * lcs, 4)


def shared_phrases(text_a: str, text_b: str, min_words: int = 4) -> List[str]:
    """Contiguous word sequences (>= ``min_words``) present in both texts.

    Used as plagiarism *evidence*: shows the verbatim chunks a pair of
    submissions has in common, longest first.
    """
    toks_a = _tokens(text_a)
    toks_b_set = _tokens(text_b)
    if len(toks_a) < min_words or len(toks_b_set) < min_words:
        return []

    ngrams_b = {
        " ".join(toks_b_set[i:i + n])
        for n in range(min_words, min(len(toks_b_set), 14) + 1)
        for i in range(len(toks_b_set) - n + 1)
    }
    found: List[str] = []
    for n in range(min_words, min(len(toks_a), 14) + 1):
        for i in range(len(toks_a) - n + 1):
            phrase = " ".join(toks_a[i:i + n])
            if phrase in ngrams_b:
                found.append(phrase)
    # Keep only maximal phrases (drop phrases contained in a longer one).
    maximal: List[str] = []
    for phrase in sorted(set(found), key=len, reverse=True):
        if not any(phrase in longer for longer in maximal):
            maximal.append(phrase)
    return maximal[:8]


# --------------------------------------------------------------------------- #
# Persistence (Instructor Dashboard schema)
# --------------------------------------------------------------------------- #

PLAGIARISM_FLAGS_SCHEMA = """
CREATE TABLE IF NOT EXISTS plagiarism_flags (
    id                 INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id         TEXT NOT NULL,
    matched_student_id TEXT,
    task_id_or_problem TEXT,
    similarity_score   REAL,
    acknowledged       INTEGER DEFAULT 0,
    created_at         TEXT DEFAULT (datetime('now'))
);
"""


def save_plagiarism_flags(flagged_pairs: List[Dict[str, Any]],
                          db_path: Optional[str | Path],
                          task_id_or_problem: str = "") -> int:
    """Persist flagged pairs to ``plagiarism_flags`` (dashboard schema).

    Returns the number of rows written. Safe no-op when ``db_path`` is None.
    """
    if not db_path or not flagged_pairs:
        return 0
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path, timeout=10)
    try:
        conn.execute(PLAGIARISM_FLAGS_SCHEMA)
        written = 0
        for pair in flagged_pairs:
            conn.execute(
                "INSERT INTO plagiarism_flags (student_id, matched_student_id, "
                "task_id_or_problem, similarity_score) VALUES (?, ?, ?, ?)",
                (
                    pair.get("student_a"),
                    pair.get("student_b"),
                    task_id_or_problem or pair.get("task_id_or_problem", ""),
                    float(pair.get("similarity", 0.0)),
                ),
            )
            written += 1
        conn.commit()
        return written
    finally:
        conn.close()


# --------------------------------------------------------------------------- #
# Batch plagiarism check
# --------------------------------------------------------------------------- #

def check_plagiarism(submissions: List[Dict[str, Any]], threshold: float = 0.8,
                     db_path: Optional[str | Path] = None,
                     task_id_or_problem: str = "") -> Dict[str, Any]:
    """Pairwise plagiarism check over ``[{"student_id", "text"}, ...]``.

    Returns::

        {
          "checked_pairs": int,
          "flagged_pairs": [{"student_a", "student_b", "similarity",
                             "verdict", "shared_phrases"}, ...],
          "flagged_students": [student_id, ...],   # order of first appearance
          "max_similarity": float,
          "threshold": float,
        }

    When ``db_path`` is given, flagged pairs are also written to the
    ``plagiarism_flags`` table (Instructor Dashboard schema).
    """
    entries = [(str(s.get("student_id", f"student_{i}")), str(s.get("text", "")))
               for i, s in enumerate(submissions or [])]

    flagged_pairs: List[Dict[str, Any]] = []
    max_similarity = 0.0
    checked = 0
    for i in range(len(entries)):
        for j in range(i + 1, len(entries)):
            checked += 1
            sid_a, text_a = entries[i]
            sid_b, text_b = entries[j]
            sim = similarity_score(text_a, text_b)
            max_similarity = max(max_similarity, sim)
            if sim >= threshold:
                if sim >= IDENTICAL_AT:
                    verdict = "identical"
                elif sim >= HIGHLY_SIMILAR_AT:
                    verdict = "highly_similar"
                else:
                    verdict = "suspicious"
                flagged_pairs.append({
                    "student_a": sid_a,
                    "student_b": sid_b,
                    "similarity": sim,
                    "verdict": verdict,
                    "shared_phrases": shared_phrases(text_a, text_b, min_words=4),
                })

    flagged_students: List[str] = []
    for pair in flagged_pairs:
        for sid in (pair["student_a"], pair["student_b"]):
            if sid not in flagged_students:
                flagged_students.append(sid)

    rows_written = save_plagiarism_flags(flagged_pairs, db_path, task_id_or_problem)
    return {
        "checked_pairs": checked,
        "flagged_pairs": flagged_pairs,
        "flagged_students": flagged_students,
        "max_similarity": round(max_similarity, 4),
        "threshold": threshold,
        "saved_flags": rows_written,
    }


def compare_with_reference(text: str, reference: str, threshold: float = 0.85
                           ) -> Dict[str, Any]:
    """Flag an answer that closely reproduces the instructor reference."""
    sim = similarity_score(text, reference)
    flagged = sim >= threshold
    return {
        "flagged": flagged,
        "similarity": sim,
        "threshold": threshold,
        "shared_phrases": shared_phrases(text, reference, min_words=4) if flagged else [],
        "reason": (
            "Submission closely reproduces the instructor reference answer."
            if flagged else "No significant overlap with the reference answer."
        ),
    }


# --------------------------------------------------------------------------- #
# Code review (security + best practices)
# --------------------------------------------------------------------------- #

_SECURITY_DEDUCTION = 30.0   # per security issue
_BEST_PRACTICE_DEDUCTION = 12.0

# AST pattern -> best-practice issue id
_MUTABLE_SENTINELS = (ast.List, ast.Dict, ast.Set)
_MUTABLE_CALLS = {"list", "dict", "set"}
_COMMENT_TODO = re.compile(r"\b(?:TODO|FIXME|XXX|HACK)\b", re.IGNORECASE)


def _best_practice_issues(code: str) -> List[Dict[str, Any]]:
    issues: List[Dict[str, Any]] = []
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        return [{"line": exc.lineno or 1, "issue": "syntax_error",
                 "message": f"SyntaxError: {exc.msg}"}]

    for node in ast.walk(tree):
        # Mutable default arguments:  def f(x=[], d={})  /  def f(x=list())
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            defaults = list(node.args.defaults) + [
                d for d in (node.args.kw_defaults or []) if d is not None
            ]
            for default in defaults:
                mutable = isinstance(default, _MUTABLE_SENTINELS) or (
                    isinstance(default, ast.Call)
                    and isinstance(default.func, ast.Name)
                    and default.func.id in _MUTABLE_CALLS
                )
                if mutable:
                    issues.append({
                        "line": getattr(node, "lineno", 1),
                        "issue": "mutable_default",
                        "message": "Default argument is mutable (list/dict/set); "
                                   "use None and create it inside the function.",
                    })
                    break
        # Bare except:  except:
        if isinstance(node, ast.ExceptHandler) and node.type is None:
            issues.append({
                "line": getattr(node, "lineno", 1),
                "issue": "bare_except",
                "message": "Bare `except:` swallows every error; catch specific exceptions.",
            })
        # Overly broad except Exception (without re-raise) — flagged lighter.
    # TODO/FIXME comments.
    for lineno, line in enumerate(code.splitlines(), start=1):
        if _COMMENT_TODO.search(line):
            issues.append({
                "line": lineno,
                "issue": "todo_comment",
                "message": "Leftover TODO/FIXME comment; resolve it before sharing code.",
            })
    return issues


def review_code(code: str) -> Dict[str, Any]:
    """Security + best-practice review of a code snippet (tutor or student).

    Returns::

        {
          "is_safe": bool,
          "security_issues":  [{"line", "kind", "target", "message"}, ...],
          "best_practice_issues": [{"line", "issue", "message"}, ...],
          "quality_score": int (0..100),
          "summary": str,
        }
    """
    violations = find_security_violations(code or "")
    security_issues = [
        {
            "line": v.get("line") or 1,
            "kind": v.get("kind"),
            "target": v.get("target", ""),
            "message": v.get("message", ""),
        }
        for v in violations
        if v.get("kind") not in ("syntax_error",)
    ]
    # Extra rule for reviewed/tutor code: ANY attribute call on a risky module
    # is flagged (subprocess.run(...), os.getenv(...), socket.create_connection…),
    # not just the classic system/popen/remove list used by the sandbox.
    security_issues.extend(_module_attribute_calls(code or ""))
    security_issues.sort(key=lambda item: item["line"] or 1)
    practice_issues = _best_practice_issues(code or "")
    quality = 100.0
    quality -= _SECURITY_DEDUCTION * len(security_issues)
    quality -= _BEST_PRACTICE_DEDUCTION * len(practice_issues)
    quality_score = int(max(0.0, min(100.0, round(quality))))
    is_safe = not security_issues

    summary = "Code is safe and follows best practices." if is_safe else (
        f"Blocked: {len(security_issues)} security issue(s) found "
        f"(line {security_issues[0]['line']}: {security_issues[0]['message']})."
    ) if security_issues else "Code is safe but has style issues."

    return {
        "is_safe": is_safe,
        "security_issues": security_issues,
        "best_practice_issues": practice_issues,
        "quality_score": quality_score,
        "summary": summary,
    }


_RISKY_MODULES = {"os", "subprocess", "shutil", "sys", "socket", "requests",
                  "urllib", "http", "ctypes", "multiprocessing", "pty"}


def _module_attribute_calls(code: str) -> List[Dict[str, Any]]:
    """Flag ``risky_module.anything(...)`` calls (line numbers included)."""
    issues: List[Dict[str, Any]] = []
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return issues
    for node in ast.walk(tree):
        if (isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id in _RISKY_MODULES):
            target = f"{node.func.value.id}.{node.func.attr}"
            issues.append({
                "line": getattr(node, "lineno", 1),
                "kind": "forbidden_method",
                "target": target,
                "message": f"Call to {target}() is not allowed in reviewed code.",
            })
    return issues

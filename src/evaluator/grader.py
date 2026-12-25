"""
Submission Evaluator — Rubric Grader (Yacine's module: Deliverable 2).

Grades open answers (math derivations, exam questions) against the official
marking rubrics in ``data/sft/grading_rubrics.jsonl`` and returns a structured
evaluation that matches the frontend contract byte-for-byte:

    evaluation = {
        "earned_score": float,                     # sum of points_awarded
        "total_score": float,                      # sum of max_points
        "criteria_breakdown": [                    # one item per rubric criterion
            {
                "criterion": str,
                "points_awarded": float,
                "max_points": float,
                "status": "passed" | "partial" | "failed",
                "comment": str,
            }, ...
        ],
        "strengths": [str, ...],
        "weaknesses": [str, ...],
        "actionable_feedback": str,
        "percentage": float,                       # convenience for the UI
        "passed": bool,                            # earned >= PASS_RATIO*total
        "graded_by": str,                          # "rubric_heuristic" | "ollama:<model>" | "parse_error"
    }

Two grading backends share the same output schema:
1. ``use_llm=True``  — the local LLM (Ollama) is prompted with the rubric and
   forced to answer in the exact JSON schema above; the reply is validated and
   arithmetically repaired by :meth:`SubmissionEvaluator._parse_and_validate_output`
   (``earned_score`` is always recomputed as the sum of ``points_awarded``).
2. ``use_llm=False`` (default) — a deterministic rubric heuristic: every rubric
   criterion is compiled into weighted keyword/math probes and the submission
   coverage of each criterion is scored. This keeps the platform functional
   without a running Ollama server and is used by the unit tests.

The consistency of the heuristic vs. instructor scores is measured in
``src/evaluator/consistency.py`` on ``data/sft/grading_eval_set.jsonl``.
"""

from __future__ import annotations

import json
import logging
import math
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RUBRICS_PATH = PROJECT_ROOT / "data" / "sft" / "grading_rubrics.jsonl"

PASS_RATIO = 0.6  # earned/total ratio considered a "pass" for the UI badge


# --------------------------------------------------------------------------- #
# Output schema (mirrors frontend/src/lib/types.ts -> RubricCriterion)
# --------------------------------------------------------------------------- #

VALID_STATUSES = ("passed", "partial", "failed")


@dataclass
class CriterionBreakdown:
    """One row of the rubric grid — exact field names the frontend expects."""

    criterion: str
    points_awarded: float
    max_points: float
    status: str = "failed"
    comment: str = ""

    def __post_init__(self) -> None:
        self.points_awarded = round(float(self.points_awarded), 2)
        self.max_points = round(float(self.max_points), 2)
        # Clamp awarded points to the legal range [0, max_points].
        if self.points_awarded < 0.0:
            self.points_awarded = 0.0
        if self.max_points > 0 and self.points_awarded > self.max_points:
            self.points_awarded = self.max_points
        self.status = normalize_status(self.status, self.points_awarded, self.max_points)

    @property
    def fraction(self) -> float:
        return 0.0 if self.max_points <= 0 else self.points_awarded / self.max_points

    def to_dict(self) -> Dict[str, Any]:
        return {
            "criterion": self.criterion,
            "points_awarded": self.points_awarded,
            "max_points": self.max_points,
            "status": self.status,
            "comment": self.comment,
        }


def normalize_status(raw: Any, awarded: float, max_points: float) -> str:
    """Map any status spelling to the lowercase contract values."""
    text = str(raw or "").strip().lower()
    if text in VALID_STATUSES:
        return text
    # Infer from the awarded points when the status is missing / invalid.
    if max_points <= 0 or awarded <= 0:
        return "failed"
    if awarded >= max_points - 1e-9:
        return "passed"
    return "partial"


@dataclass
class EvaluationSchema:
    """Full evaluation payload; ``earned_score`` is kept consistent with the
    criteria sum by construction (the frontend and the learner engine both
    rely on that invariant)."""

    earned_score: float
    total_score: float
    criteria_breakdown: List[CriterionBreakdown] = field(default_factory=list)
    strengths: List[str] = field(default_factory=list)
    weaknesses: List[str] = field(default_factory=list)
    actionable_feedback: str = ""
    graded_by: str = "rubric_heuristic"

    def __post_init__(self) -> None:
        self.criteria_breakdown = [
            c if isinstance(c, CriterionBreakdown) else CriterionBreakdown(**c)
            for c in self.criteria_breakdown
        ]
        # Arithmetic consistency: earned == sum(points_awarded), always.
        computed = round(sum(c.points_awarded for c in self.criteria_breakdown), 2)
        self.earned_score = round(float(computed), 2)
        declared_total = round(float(self.total_score or 0.0), 2)
        grid_total = round(sum(c.max_points for c in self.criteria_breakdown), 2)
        self.total_score = declared_total if declared_total > 0 else grid_total

    @property
    def percentage(self) -> float:
        return round(100.0 * self.earned_score / self.total_score, 1) if self.total_score else 0.0

    @property
    def passed(self) -> bool:
        return self.total_score > 0 and self.earned_score >= PASS_RATIO * self.total_score

    def to_dict(self) -> Dict[str, Any]:
        return {
            "earned_score": self.earned_score,
            "total_score": self.total_score,
            "criteria_breakdown": [c.to_dict() for c in self.criteria_breakdown],
            "strengths": list(self.strengths),
            "weaknesses": list(self.weaknesses),
            "actionable_feedback": self.actionable_feedback,
            "percentage": self.percentage,
            "passed": self.passed,
            "graded_by": self.graded_by,
        }


# --------------------------------------------------------------------------- #
# Marking-scheme parsing (free-text rubrics, e.g. from the tutor or exam PDFs)
# --------------------------------------------------------------------------- #

_POINTS_PATTERNS = [
    re.compile(r"\[(\d+(?:\.\d+)?)\s*(?:pts?|points?)\]", re.IGNORECASE),
    re.compile(r"\((\d+(?:\.\d+)?)\s*(?:pts?|points?)\)", re.IGNORECASE),
    re.compile(r"(\d+(?:\.\d+)?)\s*(?:pts?|points?)\s*$", re.IGNORECASE),
]
_LEADING_NUMBER = re.compile(r"^\s*(?:\d+\s*[.)]\s*|[-*•]\s*)")


def parse_marking_scheme(scheme: str) -> List[Dict[str, Any]]:
    """Parse a free-text marking scheme into criteria with optional points.

    ``(1.0 pt)``, ``[2 pts]``, ``3 points`` … are extracted; a criterion
    without an explicit weight gets ``points=None`` so the caller decides the
    default share of the total.
    """
    criteria: List[Dict[str, Any]] = []
    for raw_line in (scheme or "").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        points: Optional[float] = None
        for pattern in _POINTS_PATTERNS:
            m = pattern.search(line)
            if m:
                try:
                    points = float(m.group(1))
                except ValueError:
                    points = None
                break
        text = line
        if points is not None:
            # Remove the points annotation from the criterion wording.
            text = re.sub(
                r"[\[(]\s*\d+(?:\.\d+)?\s*(?:pts?|points?)\s*[\])]|"
                r"\d+(?:\.\d+)?\s*(?:pts?|points?)\s*$",
                "",
                line,
                flags=re.IGNORECASE,
            ).strip(" \t-:,")
        text = _LEADING_NUMBER.sub("", text).strip()
        if not text:
            continue
        criteria.append({"criterion": text, "points": points})
    return criteria


# --------------------------------------------------------------------------- #
# Rubric store (normalises both formats found in grading_rubrics.jsonl)
# --------------------------------------------------------------------------- #

class RubricStore:
    """Loads and normalises the 8 official rubrics.

    Two source formats are supported:
    * university format: ``marking_grid`` [{item, points, criteria}] + ``total_points``
    * exam format:       ``criteria`` [{name, points, description}] + ``max_score``

    Normalised rubric dict: ``{"id", "title", "total", "criteria": [{"criterion",
    "points", "description"}]}``.
    """

    def __init__(self, path: Optional[Path] = None):
        path = Path(path) if path else RUBRICS_PATH
        self.rubrics: List[Dict[str, Any]] = []
        if path.exists():
            with open(path, encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if not line:
                        continue
                    raw = json.loads(line)
                    rubric = self._normalize(raw)
                    if rubric:
                        self.rubrics.append(rubric)
        self._by_id = {r["id"]: r for r in self.rubrics}

    @staticmethod
    def _normalize(raw: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        rubric_id = raw.get("id")
        if not rubric_id:
            return None
        grid = raw.get("marking_grid") or raw.get("criteria") or []
        criteria: List[Dict[str, Any]] = []
        for item in grid:
            name = item.get("item") or item.get("name") or ""
            description = item.get("criteria") or item.get("description") or ""
            points = item.get("points", 0.0)
            if not name and not description:
                continue
            criteria.append({
                "criterion": name or description[:60],
                "points": float(points or 0.0),
                "description": description,
            })
        total = raw.get("total_points") or raw.get("max_score")
        if total is None:
            total = sum(c["points"] for c in criteria)
        total = float(total)
        if not criteria or total <= 0:
            return None
        title = raw.get("exercise") or raw.get("topic") or rubric_id
        return {"id": rubric_id, "title": title, "total": round(total, 2), "criteria": criteria}

    def get(self, rubric_id: str) -> Optional[Dict[str, Any]]:
        return self._by_id.get(rubric_id)

    def infer_from_problem(self, problem_statement: str, min_score: float = 2.0) -> Optional[Dict[str, Any]]:
        """Best rubric match for a problem statement (token overlap on titles)."""
        tokens = _content_tokens(problem_statement)
        best, best_score = None, 0.0
        for rubric in self.rubrics:
            rubric_tokens = _content_tokens(rubric["title"] + " " + rubric["id"])
            overlap = len(tokens & rubric_tokens)
            if overlap > best_score:
                best, best_score = rubric, overlap
        return best if best_score >= min_score else None


# --------------------------------------------------------------------------- #
# Heuristic rubric matching (deterministic grading without an LLM)
# --------------------------------------------------------------------------- #

_STOPWORDS = {
    "the", "a", "an", "of", "to", "and", "or", "with", "for", "in", "on", "is",
    "are", "be", "that", "this", "it", "as", "by", "from", "at", "into", "then",
    "when", "where", "which", "what", "how", "why", "not", "no", "any", "all",
    "each", "per", "uses", "use", "using", "used", "show", "shows", "correct",
    "correctly", "apply", "applies", "give", "given", "state", "states", "step",
    "part", "must", "should", "their", "its", "if", "so", "such", "can", "will",
    "student", "answer", "submission", "points", "pt", "pts", "mark", "marks",
    # grader-instruction wording, not answer content:
    "accurate", "detailed", "showing", "valid", "exact", "clearly", "properly",
    "fully", "based", "without", "across", "distinct", "way", "costs",
    "relation", "etc", "matching", "handling", "sign", "new",
}

# Synonym groups: a probe token matches when ANY member of its group appears.
_SYNONYM_GROUPS = [
    {"sqrt", "square", "root"},
    {"transposed", "transpose", "^t"},
    {"variance", "var"},
    {"softmax", "soft-max"},
    {"product", "prod", "multiply", "multiplication", "dot"},
    {"sum", "summation"},
    {"probability", "probabilities", "prob"},
    {"vocabulary", "vocab"},
    {"smoothing", "smoothed", "smooth"},
    {"initialization", "initialise", "initialize", "init", "initial"},
    {"recurrence", "recursive", "recursion"},
    {"backtrace", "backtrack", "traceback", "backpointer"},
    {"gradient", "derivatives", "derivative"},
    {"normalize", "normalizes", "normalised", "normalization", "normalisation"},
    {"parameter", "parameters", "param", "params"},
    {"perplexity", "pp"},
    {"log", "logarithm", "ln", "logarithms"},
    {"bigram", "bigrams"},
    {"unigram", "unigrams"},
    {"token", "tokens", "tokenization", "tokenizer"},
    {"merge", "merges", "merged", "merging"},
    {"attention", "self-attention"},
    {"matrix", "matrices"},
    {"hidden", "latent"},
    {"value", "values"},
    {"key", "keys"},
    {"query", "queries"},
    {"grammar", "grammars"},
    {"table", "chart"},
    {"mask", "masks", "masking", "masked"},
    {"count", "counts", "counting", "counter", "counted"},
    {"transposition", "transposed", "transpose", "^t"},
    {"maximal", "max", "maximum"},
    {"tie", "ties"},
    {"breaking", "break", "breaks", "broken"},
    {"insert", "insertion", "insertions", "inserting"},
    {"delete", "deletion", "deletions", "deleting", "deleted"},
    {"substitute", "substitution", "substitutions", "substituting"},
    {"calculate", "calculation", "calculations", "calculates", "calculating"},
    {"preprocess", "preprocessing", "preprocessed", "pre-process"},
    {"lemmatize", "lemmatization", "lemmatise", "lemmatization", "lemmatiz"},
    {"sparsity", "sparse"},
    {"reflect", "reflection"},
    {"frequency", "frequencies", "frequent", "frequencies"},
    {"aggregation", "aggregate", "aggregating"},
    {"extract", "extraction", "extracting"},
    {"select", "selection", "selecting", "selects"},
    {"update", "updating", "updated"},
    {"replace", "replacement", "replacing", "replaced"},
    {"estimate", "estimation"},
    {"compute", "computation", "computations", "computing", "computes"},
    {"conversion", "convert", "converting", "converts", "converted"},
    {"identify", "identification", "identifies", "identifying"},
    {"justify", "justification", "justifies"},
    {"formulate", "formulation", "formulas", "formula"},
    {"evaluat", "evaluation", "evaluates", "evaluating"},
    {"fill", "filling", "filled"},
    {"adjacent", "adjacency"},
    {"maximum", "maximal", "max"},
    {"minimum", "minimal", "min"},
    {"unit", "units"},
    {"terminal", "terminals"},
    {"nonterminals", "non-terminals", "nonterminal"},
    {"dimension", "dimensions", "dimensionality"},
]

_SYNONYM_LOOKUP: Dict[str, str] = {}
for _group in _SYNONYM_GROUPS:
    _key = sorted(_group)[0]
    for _member in _group:
        _SYNONYM_LOOKUP.setdefault(_member, _key)


def _tokens_match(probe: str, candidate: str) -> bool:
    """Exact / synonym / shared-prefix matching between a probe token and a
    submission token. The prefix rule (common prefix >= max(3, min_len - 2))
    bridges morphological variants (del~deletion, min~minimum, transpose~
    transposition); pure numbers must match exactly."""
    if probe == candidate:
        return True
    if _SYNONYM_LOOKUP.get(probe) is not None and \
            _SYNONYM_LOOKUP.get(probe) == _SYNONYM_LOOKUP.get(candidate):
        return True
    if probe.isdigit() or candidate.isdigit():
        return False
    shorter, longer = (probe, candidate) if len(probe) <= len(candidate) else (candidate, probe)
    if len(shorter) < 3:
        return False
    common = 0
    for a, b in zip(shorter, longer):
        if a != b:
            break
        common += 1
    return common >= max(3, len(shorter) - 2)

_MATH_CANON = [
    # sqrt / √ d_k variants -> sqrt(d_k)
    (re.compile(r"\\sqrt\s*\{?\s*d\s*_?\s*\{?k\}?\s*\}?"), " sqrt(d_k) "),
    (re.compile(r"√\s*\(?\s*d\s*_?\s*\{?k\}?\s*\)?"), " sqrt(d_k) "),
    (re.compile(r"sqrt\s*\(\s*d\s*_?\s*\{?k\}?\s*\)"), " sqrt(d_k) "),
    (re.compile(r"sqrt\s*d\s*_?\s*k"), " sqrt(d_k) "),
    # QK^T / k.transpose / \top variants
    (re.compile(r"\\top|ᵀ"), " ^t "),
    (re.compile(r"\^\s*\{?\s*t\s*\}?"), " ^t "),
    (re.compile(r"\.transpose\s*\(\s*-2\s*,\s*-1\s*\)"), " transpose(-2,-1) "),
    # LaTeX decorations
    (re.compile(r"\\(?:left|right|mathrm|text|mathbb|frac)[a-z]*"), " "),
    (re.compile(r"\$+|\\[a-zA-Z]+"), " "),
    (re.compile(r"[×·∙]"), " * "),
    (re.compile(r"∏"), " prod "),
    (re.compile(r"Σ|∑"), " sum "),
    (re.compile(r"√"), " sqrt "),
    (re.compile(r"\["), " ("),
    (re.compile(r"\]"), " ") ,
    # collapse spaces inside parentheses so  d(i, 0) == d(i,0)
    (re.compile(r"\(\s+"), "("),
    (re.compile(r"\s+\)"), ")"),
    (re.compile(r"\s+,\s+"), ","),
    (re.compile(r"≥"), " >= "),
    (re.compile(r"≤"), " <= "),
    (re.compile(r"≠"), " != "),
    (re.compile(r"𝔼|𝔼|ℝ"), " "),
    (re.compile(r"1[,.]048[,.]576"), " 1048576 "),
]

_TOKEN_RE = re.compile(r"[a-z0-9_]+(?:\^[a-z0-9]+)?(?:\([a-z0-9_,.\-]*\))?")


def _canonicalize(text: str) -> str:
    lowered = text.lower()
    for pattern, replacement in _MATH_CANON:
        lowered = pattern.sub(replacement, lowered)
    return lowered


def _tokens(text: str) -> List[str]:
    return _TOKEN_RE.findall(_canonicalize(text))


def _content_tokens(text: str) -> set:
    return {t for t in _tokens(text) if t not in _STOPWORDS and len(t) > 1}


def _synonym_of(token: str) -> str:
    return _SYNONYM_LOOKUP.get(token, token)


# --------------------------------------------------------------------------- #
# Evidence hints: literal code / math markers that demonstrate a criterion.
# The rubric criteria describe *intent* ("frequency counting of adjacent symbol
# bigrams") while student submissions show *code* ("pairs[(a, b)] += 1"). The
# hints bridge that gap with rubric-specific literal probes (weight 2 each).
# --------------------------------------------------------------------------- #

_EVIDENCE_HINTS: Dict[str, Dict[str, List[str]]] = {
    "RUBRIC-MIDTERM24-NB-BIGRAM": {
        "General Naive Bayes formula": ["p(class|text)", "prod", "p(word|class)"],
        "Bigram Naive Bayes formula": ["p(word_i", "word_{i-1}", "previous word"],
        "Preprocessing and Special Tokens": ["<s>", "</s>", "lowercase", "lemmatiz",
                                             "punctuation"],
        "Laplace Smoothing Equation": ["count(", "|v|", "+ 1", "smoothing"],
        "Test Sentence 1 Calculation": ["p(pos|s1)", "p(neg|s1)", "0.000174",
                                        "0.000027", "predict", "positive",
                                        "0.5"],
        "Reflection on Lemmatization": ["lemmatiz", "sparsity", "4-gram", "sparse"],
    },
    "RUBRIC-FINAL24-MHA-PARAMS": {
        "Projection Matrices Identification": ["w_q", "w_k", "w_v", "w_o",
                                               "output projection"],
        "Matrix Dimensions Justification": ["512", "d_model", "maps"],
        "Total Calculation": ["1048576", "4 * (512", "parameters"],
    },
    "RUBRIC-FINAL24-CKY-ALGO": {
        "Unit Productions": ["np -> n", "unit", "terminal"],
        "2 RHS symbols": ["x1", "x2", "det n", "v np"],
        "CKY Dynamic Programming Table": ["(0, 8)", "cell (0, 8)", "cell", "cky",
                                          "triangular", "table", "chat", "chien",
                                          "parc", "contains s"],
    },
    "RUBRIC-EXAM-EDITDIST-01": {
        "Base Condition": ["d(i,0)", "d(0,j)", "initialization", "i*del", "j*ins"],
        "Recurrence Relation": ["min(", "d(i-1,j)", "d(i,j-1)", "d(i-1,j-1)",
                                "recurrence"],
        "Table Execution": ["d(4,4)", "backtrace", "table", "alignment",
                            "traceback", "->", "(substitution"],
    },
    "RUBRIC-EXAM-PERP-01": {
        "Smoothed Probability": ["|v|", "add-1", "laplace", "p(w|v)", "c(v",
                                 "smoothing", "p(i|<s>)", "p(like|i)",
                                 "p(nlp|like)"],
        "Cross-Entropy Computation": ["ln", "sum", "h =", "nats", "entropy",
                                      "cross-entropy"],
        "Perplexity Exponentiation": ["pp", "e^", "exp", "^h", "perplexity",
                                      "2^"],
    },
    "RUBRIC-EXAM-MHA-CODE-01": {
        "Tensor Transposition": ["transpose(-2,-1)", "transpose", "matmul",
                                 "torch.matmul"],
        "Variance Scaling": ["sqrt(d_k)", "sqrt", "d_k"],
        "Masking & Softmax": ["masked_fill", "-1e9", "softmax", "dim=-1"],
    },
    "RUBRIC-EXAM-BPE-01": {
        "Symbol Pair Frequency": ["zip(", "pairs[", "counter", "+= 1", "pair"],
        "Greedy Merge Selection": ["max(", "min(", "most_common", "best",
                                   "merges.append"],
        "Corpus Vocabulary Update": ["vocab", "replace", "i += 2", "new_vocab",
                                     "</w>"],
    },
    "RUBRIC-EXAM-SGNS-01": {
        "Sigmoid Log-Derivative": ["1 - sigma(z)", "ln sigma", "d/dz"],
        "Positive Target Component": ["sigma(u_o . v_c) - 1", "sigma(u_o . v_c)",
                                      "u_o", "d/dv_c", "dv_c", "positive"],
        "Negative Sample Component": ["sum_k", "sigma(u_k . v_c)", "u_k",
                                      "negative"],
    },
}


def _hints_for(rubric: Optional[Dict[str, Any]], criterion_name: str) -> List[str]:
    if not rubric:
        return []
    table = _EVIDENCE_HINTS.get(rubric["id"], {})
    lowered = criterion_name.lower()
    for key, hints in table.items():
        if key.lower() in lowered:
            return hints
    return []


def build_probes(criterion_text: str, extra_literals: Optional[List[str]] = None
                 ) -> List[Dict[str, Any]]:
    """Compile one rubric criterion into weighted match probes.

    Probe weights (evidence-first):
    - literal code/math signatures found in the criterion (``d(i,0)``,
      ``sqrt(d_k)``, ``transpose(-2,-1)`` …): weight 2-3,
    - rubric-specific evidence hints: weight 2,
    - significant numbers (>= 2 digits): weight 1.5,
    - content-word unigrams: weight 0.5.
    Probes are de-duplicated; a probe is hit when its tokens (via synonym
    groups / prefix matching) appear in the submission, or — for literal
    probes — when the canonical substring occurs.
    """
    canon = _canonicalize(criterion_text)
    tokens = _tokens(criterion_text)
    content = [t for t in tokens if t not in _STOPWORDS and len(t) > 1]

    probes: List[Dict[str, Any]] = []
    # Significant numbers are strong evidence (e.g. "512", "1048576"); single
    # digits hit too trivially and are ignored.
    for tok in tokens:
        if re.fullmatch(r"-?\d+(?:\.\d+)?", tok) and len(tok.lstrip("-")) >= 2 \
                and tok not in {"2", "3"}:
            probes.append({"tokens": [tok], "weight": 1.5})
    # Math signatures from the canonicalised text (e.g. sqrt(d_k), qk^t).
    for match in re.findall(r"sqrt\(d_k\)|[a-z]\s?\^t|transpose\([\-0-9,]*\)", canon):
        probes.append({"tokens": [match.strip()], "weight": 3.0, "literal": True})
    # Literal math/code signatures:  d(i-1,j),  sigma(u_o . v_c),  exp(loss) …
    for match in re.findall(r"[a-z][a-z0-9_]*\([^()]*\)", canon):
        probes.append({"tokens": [match], "weight": 2.0, "literal": True})
    # Content unigrams.
    for tok in content:
        probes.append({"tokens": [tok], "weight": 0.5})
    # Rubric-specific literal evidence hints (code / math markers).
    for hint in extra_literals or []:
        probes.append({"tokens": [_canonicalize(hint).strip()], "weight": 2.0,
                       "literal": True})
    # De-duplicate identical probes, keeping the first (heaviest) occurrence.
    dedup: Dict[Any, Dict[str, Any]] = {}
    for probe in probes:
        key = (probe.get("literal", False), tuple(probe["tokens"]))
        if key not in dedup:
            dedup[key] = probe
    return list(dedup.values())


def _submission_index(submission: str) -> Dict[str, Any]:
    """Canonicalised token multiset + raw canonical text for substring probes."""
    canon = _canonicalize(submission)
    toks = _tokens(submission)
    lit_list = sorted(set(toks))
    return {"canon": canon, "lit_set": set(toks), "lit_list": lit_list}


def _token_in_submission(tok: str, index: Dict[str, Any]) -> bool:
    if tok in index["lit_set"]:
        return True
    # Cheap membership shortcut before the prefix scan.
    for candidate in index["lit_list"]:
        if _tokens_match(tok, candidate):
            return True
    return False


def _probe_hit(probe: Dict[str, Any], index: Dict[str, Any]) -> bool:
    toks = probe["tokens"]
    if probe.get("literal"):
        return any(t in index["canon"] for t in toks)
    hits = sum(1 for t in toks if _token_in_submission(t, index))
    return hits >= max(1, math.ceil(0.6 * len(toks)))


def _score_criterion(probes: List[Dict[str, Any]],
                     index: Dict[str, Any]) -> tuple:
    """Return (fraction_covered, matched_words, missing_words, signature_missed).

    ``signature_missed`` is True when an explicit formula signature that the
    criterion names (weight >= 3 literal probe, e.g. ``sqrt(d_k)``) is absent
    from the submission — such a criterion must never count as fully passed.
    """
    if not probes:
        return 0.0, [], [], False
    total_w = sum(p["weight"] for p in probes)
    hit_w, matched, missing = 0.0, [], []
    signature_missed = False
    for probe in probes:
        if _probe_hit(probe, index):
            hit_w += probe["weight"]
            matched.extend(probe["tokens"])
        else:
            missing.extend(probe["tokens"])
            if probe.get("literal") and probe["weight"] >= 3.0:
                signature_missed = True
    fraction = hit_w / total_w if total_w else 0.0
    return fraction, matched, missing, signature_missed


FULL_THRESHOLD = 0.5    # coverage needed for full marks on a criterion
ZERO_THRESHOLD = 0.12   # below this a criterion earns nothing


# --------------------------------------------------------------------------- #
# The evaluator
# --------------------------------------------------------------------------- #

class SubmissionEvaluator:
    """Rubric grading engine (heuristic + optional local LLM)."""

    def __init__(self, model_name: str = "qwen3.5:latest", use_llm: bool = False,
                 rubrics_path: Optional[Path] = None):
        self.model_name = model_name
        self.use_llm = bool(use_llm)
        self.store = RubricStore(rubrics_path)
        logger.info("SubmissionEvaluator ready (%d rubrics, llm=%s)",
                    len(self.store.rubrics), self.use_llm)

    # ----------------------------- public API ----------------------------- #

    def grade(
        self,
        problem_statement: str,
        marking_scheme: str,
        student_submission: str,
        rubric_id: Optional[str] = None,
        **kwargs,
    ) -> Dict[str, Any]:
        """Grade ``student_submission`` and return ``{"evaluation": {...}}`` in
        the exact frontend schema (see module docstring)."""
        rubric = self._resolve_rubric(problem_statement, marking_scheme, rubric_id)

        if not (student_submission or "").strip():
            criteria = self._criteria_from_sources(rubric, marking_scheme, problem_statement)
            breakdown = [
                CriterionBreakdown(
                    criterion=c["criterion"], points_awarded=0.0,
                    max_points=float(c["points"]),
                    status="failed",
                    comment="No answer content found for this criterion.",
                )
                for c in criteria
            ]
            evaluation = EvaluationSchema(
                earned_score=0.0,
                total_score=round(sum(c["points"] for c in criteria), 2) or 1.0,
                criteria_breakdown=breakdown,
                strengths=[],
                weaknesses=["The submission is empty — nothing could be credited."],
                actionable_feedback=(
                    "The submission is empty. Write an answer that addresses each rubric "
                    "criterion, showing formulas, intermediate steps and the final result."
                ),
                graded_by="rubric_heuristic",
            )
            return {"evaluation": evaluation.to_dict()}

        if self.use_llm:
            try:
                raw = self._call_llm(problem_statement, rubric, marking_scheme,
                                     student_submission)
                validated = self._parse_and_validate_output(raw)
                validated["graded_by"] = f"ollama:{self.model_name}"
                if validated.get("total_score", 0) <= 0:
                    validated["total_score"] = rubric["total"] if rubric else validated.get("total_score", 0)
                return {"evaluation": validated}
            except Exception as exc:  # fall back to the heuristic grader
                logger.warning("LLM grading failed (%s); using rubric heuristic.", exc)

        evaluation = self._heuristic_grade(problem_statement, marking_scheme,
                                           student_submission, rubric)
        return {"evaluation": evaluation.to_dict()}

    # --------------------------- rubric resolution ------------------------- #

    def _resolve_rubric(self, problem_statement: str, marking_scheme: str,
                        rubric_id: Optional[str]) -> Optional[Dict[str, Any]]:
        if rubric_id:
            rubric = self.store.get(rubric_id)
            if rubric:
                return rubric
            logger.warning("Unknown rubric_id %r; falling back to scheme/problem.", rubric_id)
        if (marking_scheme or "").strip():
            return None  # caller supplied an explicit scheme
        return self.store.infer_from_problem(problem_statement or "")

    @staticmethod
    def _criteria_from_sources(rubric: Optional[Dict[str, Any]], marking_scheme: str,
                               problem_statement: str) -> List[Dict[str, Any]]:
        """Unified criterion list: [{"criterion", "points"}] from any source."""
        if rubric:
            return [{"criterion": c["criterion"] + (" — " + c["description"] if c["description"] else ""),
                     "points": c["points"], "description": c["description"]}
                    for c in rubric["criteria"]]
        parsed = parse_marking_scheme(marking_scheme or "")
        if parsed:
            explicit = [c["points"] for c in parsed if c["points"] is not None]
            if len(explicit) == len(parsed) and sum(explicit) > 0:
                points_list = explicit
            elif explicit:
                # Mixed: give unweighted criteria an equal share of the remainder.
                rest = max(0.0, 5.0 - sum(explicit))
                n_free = sum(1 for p in (c["points"] for c in parsed) if p is None)
                per_free = rest / n_free if n_free else 0.0
                points_list = [p if p is not None else round(per_free, 2) for p in
                               (c["points"] for c in parsed)]
            else:
                share = round(5.0 / len(parsed), 2)
                points_list = [share] * len(parsed)
            return [{"criterion": c["criterion"], "points": p, "description": ""}
                    for c, p in zip(parsed, points_list)]
        # Last resort: one generic criterion worth 5 points.
        topic = (problem_statement or "submission").strip()[:80] or "submission"
        return [{"criterion": f"Overall quality of the answer to: {topic}",
                 "points": 5.0, "description": ""}]

    # ----------------------------- heuristic core -------------------------- #

    def _heuristic_grade(self, problem_statement: str, marking_scheme: str,
                         student_submission: str,
                         rubric: Optional[Dict[str, Any]]) -> EvaluationSchema:
        criteria = self._criteria_from_sources(rubric, marking_scheme, problem_statement)
        index = _submission_index(student_submission)
        total = round(sum(float(c["points"]) for c in criteria), 2) or 1.0

        breakdown: List[CriterionBreakdown] = []
        for c in criteria:
            max_points = float(c["points"])
            probes = build_probes(
                c["criterion"] + " " + c.get("description", ""),
                extra_literals=_hints_for(rubric, c["criterion"]),
            )
            fraction, matched, missing, signature_missed = _score_criterion(
                probes, index)
            if signature_missed:
                # The criterion spells out a formula (e.g. softmax(QK^T /
                # sqrt(d_k))) that the submission omits -> never "passed".
                fraction = min(fraction, FULL_THRESHOLD - 0.01)
            if max_points <= 0:
                awarded, status = 0.0, "failed"
            elif fraction >= FULL_THRESHOLD:
                awarded, status = max_points, "passed"
            elif fraction <= ZERO_THRESHOLD:
                awarded, status = 0.0, "failed"
            else:
                awarded = round(max_points * fraction, 2)
                status = "partial"
            comment = self._criterion_comment(status, fraction, matched, missing)
            breakdown.append(CriterionBreakdown(
                criterion=c["criterion"].split(" — ")[0],
                points_awarded=awarded,
                max_points=max_points,
                status=status,
                comment=comment,
            ))

        strengths, weaknesses, advice = self._feedback_from_breakdown(breakdown)
        return EvaluationSchema(
            earned_score=0.0,  # recomputed from the breakdown
            total_score=total,
            criteria_breakdown=breakdown,
            strengths=strengths,
            weaknesses=weaknesses,
            actionable_feedback=advice,
            graded_by="rubric_heuristic",
        )

    @staticmethod
    def _criterion_comment(status: str, fraction: float, matched: List[str],
                           missing: List[str]) -> str:
        matched = list(dict.fromkeys(matched))[:6]
        missing = list(dict.fromkeys(missing))[:6]
        if status == "passed":
            return (f"Fully covered ({fraction:.0%} of the expected points): "
                    f"found {', '.join(matched) if matched else 'the required content'}.")
        if status == "partial":
            parts = [f"partial coverage ({fraction:.0%})"]
            if matched:
                parts.append(f"present: {', '.join(matched)}")
            if missing:
                parts.append(f"missing: {', '.join(missing)}")
            return "; ".join(parts) + "."
        expected = ", ".join(missing) if missing else "the required content"
        return f"Not addressed — expected {expected}."

    @staticmethod
    def _feedback_from_breakdown(breakdown: List[CriterionBreakdown]
                                 ) -> tuple[List[str], List[str], str]:
        strengths = [
            f"{c.criterion}: {c.comment}" for c in breakdown if c.status == "passed"
        ]
        weaknesses = [
            f"{c.criterion}: {c.comment}"
            for c in breakdown if c.status in ("partial", "failed")
        ]
        gaps = [c for c in breakdown if c.status in ("partial", "failed")]
        if gaps:
            advice = "To improve your score: " + " ".join(
                f"({i}) strengthen “{c.criterion}” — {c.comment}" for i, c in enumerate(gaps, 1)
            )
        else:
            advice = ("Excellent work: every rubric criterion is fully satisfied. "
                      "Review the per-criterion comments to confirm the reasoning steps.")
        return strengths, weaknesses, advice

    # ------------------------------ LLM backend ---------------------------- #

    def _build_llm_prompt(self, problem_statement: str, rubric: Optional[Dict[str, Any]],
                          marking_scheme: str, student_submission: str) -> str:
        if rubric:
            grid_lines = "\n".join(
                f"- {c['criterion']} ({c['points']} pts): {c['description']}"
                for c in rubric["criteria"]
            )
            total = rubric["total"]
        else:
            parsed = parse_marking_scheme(marking_scheme or "")
            if parsed:
                grid_lines = "\n".join(
                    f"- {c['criterion']} ({c['points'] if c['points'] is not None else '?'} pts)"
                    for c in parsed
                )
                total = sum(p for p in (c["points"] for c in parsed) if p is not None) or 5.0
            else:
                grid_lines = "- Overall correctness and completeness (5 pts)"
                total = 5.0
        return (
            "You are a strict exam grader. Grade the student submission against the "
            "rubric below. Respond with ONLY a JSON object, no prose, using exactly "
            "this schema:\n"
            '{"earned_score": number, "total_score": number, "criteria_breakdown": '
            '[{"criterion": str, "points_awarded": number, "max_points": number, '
            '"status": "passed"|"partial"|"failed", "comment": str}], "strengths": [str], '
            '"weaknesses": [str], "actionable_feedback": str}\n'
            "Rules: points_awarded must be between 0 and max_points; earned_score must "
            "equal the sum of points_awarded; status must be lowercase.\n\n"
            f"Rubric (total {total} pts):\n{grid_lines}\n\n"
            f"Problem:\n{problem_statement}\n\n"
            f"Student submission:\n{student_submission}\n"
        )

    def _call_llm(self, problem_statement: str, rubric: Optional[Dict[str, Any]],
                  marking_scheme: str, student_submission: str) -> str:
        import ollama  # imported lazily: only needed in LLM mode

        response = ollama.chat(
            model=self.model_name,
            messages=[{"role": "user",
                       "content": self._build_llm_prompt(problem_statement, rubric,
                                                         marking_scheme, student_submission)}],
            options={"temperature": 0.0},
        )
        return response.get("message", {}).get("content", "")

    # --------------------- LLM output validation / repair ------------------- #

    def _parse_and_validate_output(self, raw: str) -> Dict[str, Any]:
        """Parse the model reply into the frontend schema and repair it.

        * strips code fences / prose and extracts the first JSON object,
        * accepts ``criteria_breakdown`` or ``criteria`` as the list key,
        * lowercases and normalises ``status`` to passed/partial/failed,
        * clamps ``points_awarded`` to [0, max_points],
        * recomputes ``earned_score`` as the exact sum of awarded points so the
          arithmetic the frontend and learner engine rely on always holds.
        """
        payload = self._extract_json(raw)
        if payload is None:
            return {
                "earned_score": 0.0,
                "total_score": 0.0,
                "criteria_breakdown": [],
                "strengths": [],
                "weaknesses": ["The grader reply could not be parsed."],
                "actionable_feedback": "Please resubmit — the grader returned an unreadable answer.",
                "percentage": 0.0,
                "passed": False,
                "graded_by": "parse_error",
            }

        raw_criteria = payload.get("criteria_breakdown")
        if raw_criteria is None:
            raw_criteria = payload.get("criteria")
        criteria: List[Dict[str, Any]] = []
        for item in raw_criteria or []:
            if not isinstance(item, dict):
                continue
            try:
                max_points = float(item.get("max_points", item.get("max", 0)) or 0)
                awarded = float(item.get("points_awarded", item.get("earned", 0)) or 0)
                if max_points <= 0:
                    max_points = max(max_points, awarded, 0.0)
                criteria.append({
                    "criterion": str(item.get("criterion", item.get("name", "criterion"))),
                    "points_awarded": max(0.0, min(awarded, max_points)),
                    "max_points": max_points,
                    "status": normalize_status(item.get("status"), awarded, max_points),
                    "comment": str(item.get("comment", "")),
                })
            except (TypeError, ValueError):
                continue

        earned = round(sum(c["points_awarded"] for c in criteria), 2)
        total = float(payload.get("total_score", 0) or 0)
        if total <= 0:
            total = round(sum(c["max_points"] for c in criteria), 2)

        evaluation = {
            "earned_score": earned,
            "total_score": round(total, 2),
            "criteria_breakdown": criteria,
            "strengths": [str(s) for s in payload.get("strengths", []) if str(s).strip()],
            "weaknesses": [str(w) for w in payload.get("weaknesses", []) if str(w).strip()],
            "actionable_feedback": str(payload.get("actionable_feedback", "")),
            "graded_by": "llm",
        }
        evaluation["percentage"] = (
            round(100.0 * earned / evaluation["total_score"], 1) if evaluation["total_score"] else 0.0
        )
        evaluation["passed"] = (
            evaluation["total_score"] > 0 and earned >= PASS_RATIO * evaluation["total_score"]
        )
        return evaluation

    @staticmethod
    def _extract_json(raw: str) -> Optional[Dict[str, Any]]:
        if not raw:
            return None
        text = raw.strip()
        # Strip ```json ... ``` fences if present.
        fence = re.search(r"```(?:json)?\s*(.*?)```", text, re.DOTALL)
        if fence:
            text = fence.group(1).strip()
        start = text.find("{")
        if start < 0:
            return None
        depth = 0
        for pos in range(start, len(text)):
            if text[pos] == "{":
                depth += 1
            elif text[pos] == "}":
                depth -= 1
                if depth == 0:
                    candidate = text[start:pos + 1]
                    try:
                        parsed = json.loads(candidate)
                        return parsed if isinstance(parsed, dict) else None
                    except json.JSONDecodeError:
                        return None
        return None

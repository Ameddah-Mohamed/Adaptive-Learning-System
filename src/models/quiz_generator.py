"""
Adaptive quiz generator.

Serves verified exercises from data/sft/exercise_bank.jsonl (271 items: official quiz/exam MCQs
and generated calculation items) and the authored rubric exercises in grading_rubrics.jsonl,
chosen by course chapter, difficulty and format. A local LLM (Ollama) writes a new exercise only
when the bank has nothing for the request; such items are marked "verified": False.

Selection, in order:
  1. chapter: the explicit chapter, else src.learner.curriculum.resolve_chapter(topic)
  2. format: mcq prefers official MCQs, calculation prefers calculation items (both have four
     options, so either is graded instantly); derivation and coding use rubric exercises
  3. difficulty: the requested level if the chapter has it, else the nearest level
     (the bank is mostly intermediate); the returned "difficulty" is the item's real level
  4. no repeats: a student does not get the same question template (numbers masked) again
     until every template that fits the request has been shown

Return shape (what the React QuizView, the Streamlit app and /quiz/submit read):
  {id, chapter, topic, difficulty, requested_difficulty, question_type, source, verified,
   question, options, correct_answer, points, explanation,
   exercise: {topic, difficulty, question, options, solution, marking_rubric, total_points,
              explanation},
   grounding_sources}
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import random
import re
import threading
from collections import defaultdict, deque
from functools import lru_cache
from pathlib import Path
from typing import Any, Deque, Dict, List, Optional

from pydantic import BaseModel, Field, ValidationError, field_validator, model_validator

from src.data_processing.validate_sft_dataset import template_key
from src.learner.curriculum import CHAPTERS, resolve_chapter

logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
EXERCISE_BANK_PATH = PROJECT_ROOT / "data" / "sft" / "exercise_bank.jsonl"
RUBRICS_PATH = PROJECT_ROOT / "data" / "sft" / "grading_rubrics.jsonl"

LEVELS = ("beginner", "intermediate", "advanced")
FORMATS = ("mcq", "calculation", "derivation", "coding")
LETTERS = ("A", "B", "C", "D")
RECENT_PER_STUDENT = 120         # templates and item ids remembered per student
_THINK_RE = re.compile(r"<think>.*?</think>", re.S)
_FENCE_RE = re.compile(r"```(?:json)?\s*(\{.*\})\s*```", re.S)
_LETTER_RE = re.compile(r"^\s*(?:(?:the\s+)?(?:correct\s+)?(?:answer|option)\s*(?:is)?\s*[:=]?\s*)?"
                        r"\(?([A-D])\)?(?=$|[\s.:)\-,])", re.I)


# ------------------------------------------------------------------ schema

class RubricItem(BaseModel):
    criterion: str = Field(min_length=3)
    points: float = Field(gt=0)


class QuizExerciseSchema(BaseModel):
    """One exercise as the LLM must return it (and as the frontend reads `exercise`)."""
    question: str = Field(min_length=10)
    options: Optional[Dict[str, str]] = None
    solution: str = Field(min_length=1)
    marking_rubric: List[RubricItem] = Field(default_factory=list)
    total_points: float = Field(default=1.0, gt=0, le=20)
    explanation: str = ""

    @field_validator("options")
    @classmethod
    def _four_distinct_options(cls, v):
        if v is None or len(v) == 0:
            return None
        keys = sorted(k.strip().upper() for k in v)
        if keys != list(LETTERS):
            raise ValueError(f"options must be exactly A-D, got {keys}")
        values = {k.strip().upper(): str(t).strip() for k, t in v.items()}
        if any(not t for t in values.values()):
            raise ValueError("empty option text")
        if len({t.lower() for t in values.values()}) != 4:
            raise ValueError("options are not distinct")
        return {k: values[k] for k in LETTERS}

    @model_validator(mode="after")
    def _solution_names_an_option(self):
        if self.options:
            m = _LETTER_RE.match(self.solution)
            if not m:
                raise ValueError("MCQ solution must name the correct letter A-D")
            self.solution = m.group(1).upper()
        return self


# ------------------------------------------------------------------ data

def _load_jsonl(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        logger.warning("Missing %s", path)
        return []
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


@lru_cache(maxsize=4)
def _bank(path: str) -> tuple:
    items = []
    for row in _load_jsonl(Path(path)):
        if row.get("needs_review") or not row.get("options") or row.get("correct_answer") not in LETTERS:
            continue
        items.append({**row, "chapter": resolve_chapter(row.get("topic", ""), row.get("chapter")),
                      "template": template_key(row["question"])})
    return tuple(items)


@lru_cache(maxsize=4)
def _rubric_exercises(path: str) -> tuple:
    """Rubrics with a full written exercise and criteria (the 3 older ones only hold a title)."""
    out = []
    for r in _load_jsonl(Path(path)):
        exercise, criteria = r.get("exercise") or "", r.get("criteria") or []
        if len(exercise) < 80 or not criteria:
            continue
        approved = [s for s in r.get("sample_submissions", [])
                    if s.get("review") != "pending" and s.get("score") == r.get("max_score")]
        kind = "coding" if re.search(r"\bimplement\b|def \w+\(", exercise, re.I) else "derivation"
        out.append({
            "id": r["id"], "topic": r.get("topic") or r["id"], "exercise": exercise, "kind": kind,
            "chapter": resolve_chapter(f"{r.get('topic', '')} {exercise[:200]}", None),
            "criteria": criteria, "max_score": float(r.get("max_score") or sum(c["points"] for c in criteria)),
            "reference": approved[0]["text"] if approved else None,
            "template": template_key(exercise),
        })
    return tuple(out)


@lru_cache(maxsize=4)
def _holdout(path: str) -> frozenset:
    if not path:
        return frozenset()
    ids = json.loads(Path(path).read_text(encoding="utf-8"))     # a missing file is an error, not silence
    logger.info("Holding out %d exercise ids listed in %s", len(ids), path)
    return frozenset(ids)


# Process-wide memory of what each student has seen (the backend builds a new
# QuizGenerator per request, so this cannot live on the instance).
_RECENT: Dict[str, Deque[str]] = defaultdict(lambda: deque(maxlen=RECENT_PER_STUDENT))
_RECENT_LOCK = threading.Lock()


def reset_history(student_id: Optional[str] = None) -> None:
    with _RECENT_LOCK:
        if student_id is None:
            _RECENT.clear()
        else:
            _RECENT.pop(student_id, None)


# ------------------------------------------------------------------ generator

class QuizGenerator:
    """Picks (or, as a last resort, writes) one exercise for a chapter, difficulty and format."""

    def __init__(self, model_name: str = "qwen3.5:latest", use_llm: Optional[bool] = None,
                 bank_path: Path = EXERCISE_BANK_PATH, rubrics_path: Path = RUBRICS_PATH,
                 seed: Optional[int] = None, ollama_host: Optional[str] = None,
                 holdout_path: Optional[Path] = None):
        self.model_name = model_name
        self.use_llm = (os.environ.get("QUIZ_USE_LLM", "1") != "0") if use_llm is None else use_llm
        self.bank = list(_bank(str(bank_path)))
        self.rubrics = list(_rubric_exercises(str(rubrics_path)))
        self.rng = random.Random(seed)
        self._host = ollama_host or os.environ.get("OLLAMA_HOST")
        self._llm = None
        # Item ids never served (e.g. the pilot study's quiz forms): QUIZ_HOLDOUT_FILE is a JSON list.
        self.holdout = _holdout(str(holdout_path or os.environ.get("QUIZ_HOLDOUT_FILE") or ""))

    # -------------------------------------------------------------- public API
    def generate_exercise(self, topic: Optional[str] = None, difficulty: str = "intermediate",
                          question_type: str = "mcq", chapter: Optional[int] = None,
                          student_id: Optional[str] = None, exclude_ids: Optional[List[str]] = None,
                          **kwargs) -> Dict[str, Any]:
        difficulty = difficulty if difficulty in LEVELS else "intermediate"
        question_type = question_type if question_type in FORMATS else "mcq"
        ch = resolve_chapter(topic or "", chapter)
        exclude = set(exclude_ids or []) | self.holdout
        seen = self._seen(student_id)

        if question_type in ("derivation", "coding"):
            item, fresh = self._pick_rubric(ch, topic, question_type, seen, exclude)
            if item and fresh:
                return self._remember(student_id, self._package_rubric(item, topic, difficulty, question_type))
            if self.use_llm:
                generated = self._generate_with_llm(topic, ch, difficulty, question_type)
                if generated:
                    return generated
            if item:
                return self._remember(student_id, self._package_rubric(item, topic, difficulty, question_type))

        item, fresh = self._pick_bank(ch, topic, difficulty, question_type, seen, exclude)
        if not fresh and self.use_llm:      # every fitting question was already shown to this student
            generated = self._generate_with_llm(topic, ch, difficulty, question_type)
            if generated:
                return generated
        if item:
            return self._remember(student_id, self._package_bank(item, topic, difficulty, question_type))
        raise LookupError(f"No exercise available for topic={topic!r} chapter={ch} ({question_type}).")

    def generate_quiz(self, n: int = 5, topic: Optional[str] = None, chapter: Optional[int] = None,
                      difficulty: str = "intermediate", question_type: str = "mcq",
                      student_id: Optional[str] = None, chapters: Optional[List[int]] = None) -> List[Dict[str, Any]]:
        """n exercises without repeated templates; `chapters` spreads them round-robin
        (e.g. a pre/post test for the pilot study)."""
        sid = student_id or f"_quiz_{self.rng.random()}"
        targets = chapters or [None]
        out, ids = [], []
        for i in range(n):
            ch = targets[i % len(targets)] if chapters else chapter
            try:
                ex = self.generate_exercise(topic=topic if not chapters else None, chapter=ch,
                                            difficulty=difficulty, question_type=question_type,
                                            student_id=sid, exclude_ids=ids)
            except LookupError:
                continue
            ids.append(ex["id"])
            out.append(ex)
        if not student_id:
            reset_history(sid)
        return out

    # -------------------------------------------------------------- selection
    @staticmethod
    def _seen(student_id: Optional[str]) -> List[str]:
        if not student_id:
            return []
        with _RECENT_LOCK:
            return list(_RECENT[student_id])

    @staticmethod
    def _remember(student_id: Optional[str], result: Dict[str, Any]) -> Dict[str, Any]:
        if student_id and result.get("_template"):
            with _RECENT_LOCK:
                _RECENT[student_id].extend((result["_template"], result["id"]))
        result.pop("_template", None)
        return result

    def _least_recent(self, candidates: List[Dict[str, Any]], seen: List[str]) -> Dict[str, Any]:
        """Unseen templates first (random among them), else the one seen longest ago."""
        unseen = [c for c in candidates if c["template"] not in seen]
        if unseen:
            return self.rng.choice(unseen)
        order = {t: i for i, t in enumerate(seen)}
        oldest = min(order.get(c["template"], -1) for c in candidates)
        return self.rng.choice([c for c in candidates if order.get(c["template"], -1) == oldest])

    def _pick_tiered(self, tiers: List[List[Dict[str, Any]]], seen: List[str]):
        """1. the first tier holding an unseen template; 2. an unseen number-swapped variant of a
        seen template (any tier); 3. the least recent of the best tier. Returns (item, fresh)."""
        tiers = [t for t in tiers if t]
        if not tiers:
            return None, False
        for tier in tiers:
            if any(c["template"] not in seen for c in tier):
                return self._least_recent(tier, seen), True
        for tier in tiers:
            variants = [c for c in tier if c["id"] not in seen]
            if variants:
                return self._least_recent(variants, seen), True
        return self._least_recent(tiers[0], seen), False

    @staticmethod
    def _topic_match(items: List[Dict[str, Any]], topic: Optional[str]) -> List[Dict[str, Any]]:
        words = set(re.findall(r"[a-z]{4,}", (topic or "").lower())) - {"with", "and", "from", "model", "models"}
        if not words:                      # no chapter and no topic: anything goes
            return items
        return [i for i in items if words & set(re.findall(r"[a-z]{4,}", i["topic"].lower()))]

    def _pick_bank(self, ch, topic, difficulty, question_type, seen, exclude):
        pool = [b for b in self.bank if b["id"] not in exclude]
        pool = [b for b in pool if b["chapter"] == ch] if ch is not None else self._topic_match(pool, topic)
        preferred = "calculation" if question_type == "calculation" else "mcq"
        want = LEVELS.index(difficulty)

        def rank(b):   # format first, then distance in level; on a tie the easier level
            d = LEVELS.index(b["difficulty"]) - want
            return (b["type"] != preferred, abs(d), d > 0)

        keys = sorted({rank(b) for b in pool})
        return self._pick_tiered([[b for b in pool if rank(b) == k] for k in keys], seen)

    def _pick_rubric(self, ch, topic, question_type, seen, exclude):
        pool = [r for r in self.rubrics if r["kind"] == question_type and r["id"] not in exclude]
        pool = [r for r in pool if r["chapter"] == ch] if ch is not None else self._topic_match(pool, topic)
        return self._pick_tiered([pool], seen)

    # -------------------------------------------------------------- packaging
    @staticmethod
    def _chapter_title(ch: Optional[int]) -> Optional[str]:
        return CHAPTERS.get(ch) if ch is not None else None

    def _package_bank(self, b, topic, requested, question_type) -> Dict[str, Any]:
        letter, points = b["correct_answer"], float(b.get("points") or 1.0)
        solution = f"Correct answer: {letter}. {b['options'][letter]}"
        exercise = {
            "topic": b["topic"], "difficulty": b["difficulty"], "question": b["question"],
            "options": b["options"], "solution": solution,
            "marking_rubric": [{"criterion": "Selects the correct option", "points": points}],
            "total_points": points, "explanation": b.get("explanation") or "",
        }
        if question_type in ("derivation", "coding"):     # nothing open-ended for this chapter
            question_type = b["type"]
        return self._result(b["id"], b["chapter"], topic or b["topic"], b["difficulty"], requested,
                            question_type, "exercise_bank", True, exercise, letter,
                            [b["source"]] if b.get("source") else [], b["template"])

    def _package_rubric(self, r, topic, requested, question_type) -> Dict[str, Any]:
        exercise = {
            "topic": r["topic"], "difficulty": "advanced", "question": r["exercise"], "options": None,
            "solution": r["reference"] or "Reference solution not available; see the marking rubric.",
            "marking_rubric": [{"criterion": f"{c['name']}: {c.get('description', '')}".strip(": "),
                                "points": float(c["points"])} for c in r["criteria"]],
            "total_points": r["max_score"],
            "explanation": "Self-assess against the rubric, or submit the answer to the grader.",
        }
        return self._result(r["id"], r["chapter"], topic or r["topic"], "advanced", requested,
                            question_type, "grading_rubrics", True, exercise, None, [], r["template"])

    def _result(self, item_id, ch, topic, actual, requested, question_type, source, verified,
                exercise, letter, grounding, template) -> Dict[str, Any]:
        return {
            "id": item_id, "chapter": ch, "chapter_title": self._chapter_title(ch), "topic": topic,
            "difficulty": actual, "requested_difficulty": requested, "question_type": question_type,
            "type": question_type, "source": source, "verified": verified,
            # flat copies for /quiz/submit and older callers
            "question": exercise["question"], "options": exercise["options"], "correct_answer": letter,
            "points": exercise["total_points"], "explanation": exercise["explanation"],
            "exercise": exercise, "grounding_sources": grounding, "_template": template,
        }

    # -------------------------------------------------------------- LLM fallback
    @property
    def llm(self):
        if self._llm is None:
            import ollama  # lazy: the bank path needs no Ollama
            self._llm = ollama.Client(host=self._host) if self._host else ollama.Client()
        return self._llm

    def _prompt(self, topic, ch, difficulty, question_type) -> List[Dict[str, str]]:
        title = self._chapter_title(ch) or topic or "NLP"
        examples = [b for b in self.bank if b["chapter"] == ch][:2]
        shots = "\n\n".join(json.dumps({"question": b["question"], "options": b["options"],
                                        "solution": b["correct_answer"]}, ensure_ascii=False)
                            for b in examples)
        fmt = {
            "mcq": 'four options "A"-"D" with exactly one correct; "solution" is that letter',
            "calculation": 'a numeric problem with four options "A"-"D"; "solution" is the correct letter',
            "derivation": '"options": null; "solution" is the full worked derivation',
            "coding": '"options": null; "solution" is a correct Python reference implementation',
        }[question_type]
        system = ("You write exam exercises for a university NLP course (Jurafsky & Martin, 3rd ed.). "
                  "Return one JSON object only, with keys question, options, solution, marking_rubric "
                  "(list of {criterion, points}), total_points, explanation. Use LaTeX in $...$ for math. "
                  "Check every number before answering.")
        user = (f"Chapter {ch}: {title}. Topic: {topic or title}. Difficulty: {difficulty}. "
                f"Format: {question_type} ({fmt}).")
        if shots:
            user += f"\n\nStyle examples from the course bank:\n{shots}"
        return [{"role": "system", "content": system}, {"role": "user", "content": user}]

    def _generate_with_llm(self, topic, ch, difficulty, question_type, attempts: int = 2) -> Optional[Dict[str, Any]]:
        messages = self._prompt(topic, ch, difficulty, question_type)
        for _ in range(attempts):
            try:
                kwargs = dict(model=self.model_name, messages=messages, format="json",
                              options={"temperature": 0.7, "num_predict": 1500})
                try:
                    resp = self.llm.chat(think=False, **kwargs)
                except TypeError:
                    resp = self.llm.chat(**kwargs)
                raw = resp["message"]["content"]
                ex = self._validate_exercise(raw, topic or self._chapter_title(ch) or "NLP", difficulty,
                                             question_type)
            except (ValueError, KeyError) as e:
                logger.warning("LLM exercise rejected: %s", e)
                continue
            except Exception as e:  # Ollama not running, model missing, ...
                logger.warning("LLM generation unavailable: %s", e)
                return None
            letter = ex["solution"] if ex.get("options") else None
            item_id = f"GEN-{ch or 0}-{hashlib.sha1(ex['question'].encode()).hexdigest()[:8]}"
            ex["explanation"] = (ex.get("explanation") or "") + "\n\n_Generated by the local model; not verified._"
            return self._result(item_id, ch, ex["topic"], difficulty, difficulty, question_type,
                                f"llm:{self.model_name}", False, ex, letter, [], None)
        return None

    def _validate_exercise(self, raw: str, topic: str, difficulty: str,
                           question_type: str = "mcq") -> Dict[str, Any]:
        """Parse model output (bare JSON, fenced JSON, or JSON inside prose) into a checked exercise."""
        text = _THINK_RE.sub("", raw or "").strip()
        m = _FENCE_RE.search(text)
        if m:
            text = m.group(1)
        else:
            start, end = text.find("{"), text.rfind("}")
            if start == -1 or end <= start:
                raise ValueError("no JSON object in model output")
            text = text[start:end + 1]
        try:
            data = json.loads(text)
        except json.JSONDecodeError as e:
            raise ValueError(f"invalid JSON: {e}") from e
        try:
            ex = QuizExerciseSchema.model_validate(data)
        except ValidationError as e:
            raise ValueError(f"exercise failed validation: {e.errors()[0]['msg']}") from e
        if question_type in ("mcq", "calculation") and not ex.options:
            raise ValueError(f"{question_type} exercise needs four options")
        out = ex.model_dump()
        out.update(topic=topic, difficulty=difficulty if difficulty in LEVELS else "intermediate")
        if not out["marking_rubric"]:
            out["marking_rubric"] = [{"criterion": "Correct final answer", "points": out["total_points"]}]
        return out

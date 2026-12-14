"""
Adaptive learner engine.

Tracks how well a student knows each course chapter with Bayesian Knowledge
Tracing (src/learner/bkt.py), stores it in SQLite (src/learner/db.py), and
recommends what to practise next by walking the prerequisite graph
(src/learner/curriculum.py).

Evidence comes from three places, all mapped to a course chapter:
    quiz answers     correct / wrong, or partial points
    code runs        fraction of the task's tests that passed
    rubric grading   earned / total points

Recommendation rule: a chapter is unlocked when every direct prerequisite
has P(known) >= UNLOCK. Among unlocked chapters not yet mastered, the one
with the lowest P(known) is recommended, ties going to the earlier chapter
in course order. Difficulty follows the recommended chapter's mastery.
"""

import logging
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

from src.learner import bkt
from src.learner.curriculum import (
    CHAPTERS,
    CODING_TASK_CHAPTER,
    PREREQUISITES,
    resolve_chapter,
    topological_order,
)
from src.learner.db import LearningDatabase

logger = logging.getLogger(__name__)

_COURSE_ORDER = {ch: i for i, ch in enumerate(topological_order())}

# Sandbox error types (src/evaluator/sandbox_runner.py) where the tests never
# ran, so the run is no evidence about the student's knowledge of the topic.
_NO_EVIDENCE_ERRORS = {"SyntaxError", "SecurityViolation", "Timeout"}


def _pct(p: float) -> str:
    return f"{p:.0%}"


class LearnerEngine:
    """Bayesian Knowledge Tracing learner model over the course chapters."""

    def __init__(self, db_path: Optional[Union[str, Path, LearningDatabase]] = None):
        if isinstance(db_path, LearningDatabase):
            self.db = db_path
        else:
            self.db = LearningDatabase(db_path) if db_path else LearningDatabase()

    # ------------------------------------------------------------------ updates

    def _apply_evidence(
        self,
        student_id: str,
        chapter: Optional[int],
        credit: Optional[float],
        difficulty: str,
        kind: str,
        details: Dict[str, Any],
        topic: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Run one BKT update for `chapter` and log the event. `credit` None means
        the activity carried no evidence (logged, mastery unchanged).
        """
        self.db.ensure_student_profile(student_id)
        difficulty = (difficulty or bkt.DEFAULT_DIFFICULTY).lower()
        if difficulty not in bkt.SLIP_GUESS:
            difficulty = bkt.DEFAULT_DIFFICULTY

        if chapter is None or credit is None:
            reason = ("No course chapter matches this activity." if chapter is None
                      else "No test outcome to learn from (e.g. the code did not run).")
            self.db.record_learning_event(student_id, kind, {**details, "chapter": chapter,
                                                              "topic": topic, "tracked": False})
            return {
                "tracked": False,
                "chapter": chapter,
                "topic": CHAPTERS.get(chapter, topic),
                "prior_mastery": None,
                "new_mastery": None,
                "reason": reason,
            }

        prior = self.db.get_chapter_mastery(student_id, chapter)
        new = bkt.update(prior, credit, bkt.params_for(difficulty))
        self.db.save_chapter_mastery(student_id, chapter, new, correct=credit >= 0.5)
        self.db.record_learning_event(student_id, kind, {
            **details,
            "chapter": chapter,
            "topic": topic or CHAPTERS[chapter],
            "difficulty": difficulty,
            "credit": round(credit, 3),
            "prior_mastery": round(prior, 4),
            "new_mastery": round(new, 4),
        })
        return {
            "tracked": True,
            "chapter": chapter,
            "topic": CHAPTERS[chapter],
            "difficulty": difficulty,
            "credit": round(credit, 3),
            "prior_mastery": round(prior, 4),
            "new_mastery": round(new, 4),
            "delta": round(new - prior, 4),
            "mastered": new >= bkt.MASTERED,
        }

    def update_from_quiz_attempt(
        self,
        student_id: str,
        topic: str,
        is_correct: bool,
        chapter: Optional[int] = None,
        score: Optional[float] = None,
        max_score: Optional[float] = 1.0,
        **kwargs,
    ) -> Dict[str, Any]:
        """BKT update from one quiz answer. Partial points count as partial credit."""
        if score is not None and max_score:
            credit = float(score) / float(max_score)
        else:
            credit = 1.0 if is_correct else 0.0
        details = {"is_correct": bool(is_correct), "score": score, "max_score": max_score}
        details.update(kwargs.get("details") or {})
        return self._apply_evidence(
            student_id, resolve_chapter(topic, chapter), credit,
            kwargs.get("difficulty") or bkt.DEFAULT_DIFFICULTY, "quiz", details, topic=topic,
        )

    def update_from_code_run(
        self,
        student_id: str,
        task_id: Optional[str] = None,
        passed_tests: int = 0,
        total_tests: int = 1,
        is_success: bool = False,
        **kwargs,
    ) -> Dict[str, Any]:
        """
        BKT update from a sandbox run, with credit = passed / total tests.
        A run whose tests never ran (syntax error, blocked import, timeout) is
        logged but does not change mastery: it says nothing about the topic.
        The sandbox reports those with 0 passed out of the full total, so they
        are recognised by `error_type` when the caller passes it, else by total == 0.
        """
        chapter = CODING_TASK_CHAPTER.get(task_id or "")
        if chapter is None:
            chapter = resolve_chapter(kwargs.get("topic") or task_id, kwargs.get("chapter"))
        error_type = kwargs.get("error_type")
        tests_ran = total_tests and total_tests > 0 and error_type not in _NO_EVIDENCE_ERRORS
        credit = (passed_tests / total_tests) if tests_ran else None
        details = {"task_id": task_id, "passed_tests": passed_tests, "total_tests": total_tests,
                   "is_success": bool(is_success), "error_type": error_type}
        result = self._apply_evidence(
            student_id, chapter, credit,
            kwargs.get("difficulty") or bkt.DEFAULT_DIFFICULTY, "code", details,
        )
        result["task"] = task_id
        return result

    def update_from_grading_result(
        self,
        student_id: str,
        task_id: Optional[str] = None,
        percentage: float = 0.0,
        **kwargs,
    ) -> Dict[str, Any]:
        """
        BKT update from a rubric grade. Uses earned_score / total_score when
        given (as backend/app/api/evaluator.py sends), else `percentage`
        (0-100 or 0-1). The chapter comes from `chapter`, then `topic`, then
        the start of the problem statement.
        """
        earned, total = kwargs.get("earned_score"), kwargs.get("total_score")
        if earned is not None and total:
            credit = float(earned) / float(total)
        else:
            pct = float(percentage or 0.0)
            credit = pct / 100.0 if pct > 1.0 else pct
        statement = (kwargs.get("problem_statement") or "")[:300]
        chapter = resolve_chapter(kwargs.get("topic"), kwargs.get("chapter")) or resolve_chapter(statement)
        details = {"task_id": task_id, "earned_score": earned, "total_score": total,
                   "problem": statement[:120] or None}
        result = self._apply_evidence(
            student_id, chapter, credit,
            kwargs.get("difficulty") or bkt.DEFAULT_DIFFICULTY, "grade", details,
            topic=kwargs.get("topic"),
        )
        result["task"] = task_id
        return result

    # --------------------------------------------------------- graph and status

    @staticmethod
    def _is_unlocked(chapter: int, states: Dict[int, Dict[str, Any]]) -> bool:
        return all(states[pre]["p_known"] >= bkt.UNLOCK for pre in PREREQUISITES[chapter])

    def _status(self, chapter: int, states: Dict[int, Dict[str, Any]]) -> str:
        p = states[chapter]["p_known"]
        if p >= bkt.MASTERED:
            return "mastered"
        if not self._is_unlocked(chapter, states):
            return "locked"
        return "in_progress" if states[chapter]["attempts"] else "ready"

    @staticmethod
    def _brief(chapter: int, states: Dict[int, Dict[str, Any]]) -> Dict[str, Any]:
        return {"chapter": chapter, "topic": CHAPTERS[chapter],
                "mastery": round(states[chapter]["p_known"], 4)}

    # ---------------------------------------------------------- recommendation

    def recommend_next_practice(self, student_id: str) -> Dict[str, Any]:
        """Next chapter to practise, its difficulty, and why."""
        states = self.db.get_knowledge_states(student_id)
        candidates = [ch for ch in CHAPTERS
                      if self._is_unlocked(ch, states) and states[ch]["p_known"] < bkt.MASTERED]
        candidates.sort(key=lambda ch: (states[ch]["p_known"], _COURSE_ORDER[ch]))

        if candidates:
            chosen = candidates[0]
            p = states[chosen]["p_known"]
            prereqs = PREREQUISITES[chosen]
            if prereqs:
                met = ", ".join(f"Ch {pre} at {_pct(states[pre]['p_known'])}" for pre in prereqs)
                reason = (f"Prerequisites are in place ({met}), and Ch {chosen} "
                          f"{CHAPTERS[chosen]} is your weakest unlocked chapter at {_pct(p)}.")
            else:
                reason = (f"Ch {chosen} {CHAPTERS[chosen]} has no prerequisites and your "
                          f"mastery is {_pct(p)}, so it is the place to start.")
            difficulty = bkt.difficulty_for(p)
            alternatives = candidates[1:3]
        else:
            # Everything unlocked is mastered: review the weakest chapter.
            chosen = min(CHAPTERS, key=lambda ch: (states[ch]["p_known"], _COURSE_ORDER[ch]))
            p = states[chosen]["p_known"]
            reason = (f"Every chapter is mastered. Review Ch {chosen} {CHAPTERS[chosen]}, "
                      f"your lowest at {_pct(p)}, with harder questions.")
            difficulty = "advanced"
            alternatives = []

        return {
            "topic": CHAPTERS[chosen],
            "chapter": chosen,
            "recommended_difficulty": difficulty,
            "mastery": round(p, 4),
            "reason": reason,
            "prerequisites": [self._brief(pre, states) for pre in PREREQUISITES[chosen]],
            "alternatives": [self._brief(ch, states) for ch in alternatives],
        }

    # --------------------------------------------------------------- profile

    def get_diagnostic_profile(self, student_id: str) -> Dict[str, Any]:
        """Mastery per chapter, overall mastery, strengths, weak spots and activity counts."""
        states = self.db.get_knowledge_states(student_id)
        breakdown: List[Dict[str, Any]] = []
        for ch in sorted(CHAPTERS, key=_COURSE_ORDER.get):
            s = states[ch]
            breakdown.append({
                "chapter": ch,
                "topic": CHAPTERS[ch],
                "mastery": round(s["p_known"], 4),
                "mastery_pct": round(100 * s["p_known"], 1),
                "attempts": s["attempts"],
                "correct": s["correct"],
                "status": self._status(ch, states),
                "prerequisites": PREREQUISITES[ch],
            })

        overall = sum(s["p_known"] for s in states.values()) / len(states)
        practised = [b for b in breakdown if b["attempts"]]
        strengths = sorted((b for b in practised if b["mastery"] >= bkt.UNLOCK),
                           key=lambda b: -b["mastery"])[:3]
        focus = sorted((b for b in practised if b["mastery"] < 0.5),
                       key=lambda b: b["mastery"])[:3]
        counts = self.db.count_events(student_id)
        rec = self.recommend_next_practice(student_id)

        return {
            "student_id": student_id,
            "overall_mastery": round(overall, 4),
            "overall_mastery_pct": round(100 * overall, 1),
            "chapters_total": len(CHAPTERS),
            "chapters_mastered": sum(b["status"] == "mastered" for b in breakdown),
            "chapters_practised": len(practised),
            "mastery_by_topic": {b["topic"]: b["mastery"] for b in breakdown},
            "chapter_breakdown": breakdown,
            "strengths": [{"chapter": b["chapter"], "topic": b["topic"], "mastery": b["mastery"]}
                          for b in strengths],
            "focus_areas": [{"chapter": b["chapter"], "topic": b["topic"], "mastery": b["mastery"]}
                            for b in focus],
            "activity_counts": {
                "quizzes_taken": counts.get("quiz", 0),
                "code_runs": counts.get("code", 0),
                "gradings": counts.get("grade", 0),
                "tutor_questions": counts.get("tutor", 0),
            },
            "recommendation": rec["topic"],
            "next_practice": rec,
        }

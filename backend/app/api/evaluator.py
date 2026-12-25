"""
Rubric Evaluator, Grader & Safety API Endpoints.

Endpoints (prefix /api/evaluator):
- POST /grade                   — rubric grading with the frontend evaluation schema
- POST /plagiarism-check        — pairwise plagiarism detection (persists to plagiarism_flags)
- POST /code-review             — security + best-practice review of a code snippet
- GET  /intrusion-alerts        — security alerts + stats for the Instructor Dashboard
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List, Dict, Any

from src.evaluator.grader import SubmissionEvaluator
from src.evaluator.safety import check_plagiarism, review_code
from src.evaluator.intrusion import IntrusionDetector, DEFAULT_DB_PATH
from backend.app.core.config import settings
from src.learner.mastery import LearnerEngine

router = APIRouter(prefix="/evaluator", tags=["Evaluator"])
engine = LearnerEngine()

# Shared intrusion detector (same SQLite file as the learner engine so the
# Instructor Dashboard reads alerts, plagiarism flags and SecurityViolation
# learning events from one place).
intrusion_detector = IntrusionDetector(db_path=DEFAULT_DB_PATH)


class GradeRequest(BaseModel):
    problem_statement: str
    marking_scheme: str
    student_submission: str
    model: Optional[str] = None
    student_id: Optional[str] = "default_student"
    chapter: Optional[int] = None
    topic: Optional[str] = None
    rubric_id: Optional[str] = None


@router.post("/grade")
async def grade_submission(req: GradeRequest):
    try:
        model_name = req.model or settings.CODER_LLM or settings.DEFAULT_LLM
        evaluator = SubmissionEvaluator(model_name=model_name)
        result = evaluator.grade(
            problem_statement=req.problem_statement,
            marking_scheme=req.marking_scheme,
            student_submission=req.student_submission,
            rubric_id=req.rubric_id,
        )

        # Log grading event in learner engine
        try:
            eval_data = result.get("evaluation", {})
            earned = float(eval_data.get("earned_score", 0.0))
            total = float(eval_data.get("total_score", 1.0))
            engine.update_from_grading_result(
                student_id=req.student_id or "default_student",
                problem_statement=req.problem_statement,
                earned_score=earned,
                total_score=total,
                chapter=req.chapter,
                topic=req.topic
            )
        except Exception:
            pass

        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


class PlagiarismCheckRequest(BaseModel):
    submissions: List[Dict[str, str]]          # [{"student_id", "text"}]
    threshold: float = 0.8
    task_id_or_problem: Optional[str] = ""


@router.post("/plagiarism-check")
async def plagiarism_check(req: PlagiarismCheckRequest):
    """Pairwise plagiarism check; flagged pairs are saved to the
    ``plagiarism_flags`` table (Instructor Dashboard schema)."""
    try:
        return check_plagiarism(
            req.submissions,
            threshold=req.threshold,
            db_path=DEFAULT_DB_PATH,
            task_id_or_problem=req.task_id_or_problem or "",
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


class CodeReviewRequest(BaseModel):
    code: str


@router.post("/code-review")
async def code_review(req: CodeReviewRequest):
    """Security + best-practice review (used for tutor suggestions and the
    student code editor's linter panel)."""
    try:
        return review_code(req.code)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/intrusion-alerts")
async def intrusion_alerts(include_acknowledged: bool = False):
    """Alert list + aggregate stats for the Instructor Dashboard."""
    try:
        return {
            "alerts": intrusion_detector.get_alerts(
                include_acknowledged=include_acknowledged),
            "stats": intrusion_detector.get_stats(),
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


class AcknowledgeRequest(BaseModel):
    alert_id: int


@router.post("/intrusion-alerts/acknowledge")
async def acknowledge_alert(req: AcknowledgeRequest):
    ok = intrusion_detector.acknowledge_alert(req.alert_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Alert not found")
    return {"acknowledged": True, "alert_id": req.alert_id}

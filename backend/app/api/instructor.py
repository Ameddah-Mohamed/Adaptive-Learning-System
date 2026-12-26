"""
Instructor Dashboard, Authentication, and Quiz Bank Upload API Endpoints.
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import time
import uuid
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional

from fastapi import APIRouter, Depends, Header, HTTPException
from pydantic import BaseModel, Field, field_validator, model_validator

from backend.app.core.config import settings
from src.learner import bkt
from src.learner.curriculum import CHAPTERS, resolve_chapter, topological_order
from src.learner.mastery import LearnerEngine
from src.models import quiz_generator

router = APIRouter(prefix="/instructor", tags=["Instructor"])
engine = LearnerEngine()

EXERCISE_BANK_PATH = settings.SFT_DIR / "exercise_bank.jsonl"
RUBRICS_PATH = settings.SFT_DIR / "grading_rubrics.jsonl"
TOKEN_TTL_SECONDS = 24 * 3600
LETTERS = ("A", "B", "C", "D")


# ---------------------------------------------------------------------------
# Lightweight HMAC-signed Instructor Session Token
# ---------------------------------------------------------------------------

def _signing_secret() -> bytes:
    return f"ensia-instructor::{settings.INSTRUCTOR_ACCESS_CODE}".encode("utf-8")


def _b64_encode(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def _b64_decode(val: str) -> bytes:
    padding = "=" * (-len(val) % 4)
    return base64.urlsafe_b64decode(val + padding)


def create_instructor_token(instructor_name: str) -> str:
    payload = json.dumps({
        "sub": "instructor",
        "name": instructor_name,
        "exp": int(time.time()) + TOKEN_TTL_SECONDS,
    }, separators=(",", ":")).encode("utf-8")
    encoded = _b64_encode(payload)
    sig = hmac.new(_signing_secret(), encoded.encode("ascii"), hashlib.sha256).digest()
    return f"{encoded}.{_b64_encode(sig)}"


def verify_instructor_token(token: str) -> Dict[str, Any]:
    if not token or "." not in token:
        raise HTTPException(status_code=401, detail="Instructor authentication required.")
    encoded, sig_b64 = token.split(".", 1)
    expected_sig = _b64_encode(
        hmac.new(_signing_secret(), encoded.encode("ascii"), hashlib.sha256).digest()
    )
    if not hmac.compare_digest(sig_b64, expected_sig):
        raise HTTPException(status_code=401, detail="Invalid instructor session token.")
    try:
        payload = json.loads(_b64_decode(encoded).decode("utf-8"))
    except Exception:
        raise HTTPException(status_code=401, detail="Malformed instructor token.")
    if payload.get("exp", 0) < time.time():
        raise HTTPException(status_code=401, detail="Instructor session expired. Please sign in again.")
    return payload


def require_instructor(x_instructor_token: Optional[str] = Header(default=None)) -> Dict[str, Any]:
    return verify_instructor_token(x_instructor_token or "")


# ---------------------------------------------------------------------------
# Schemas
# ---------------------------------------------------------------------------

class InstructorLoginRequest(BaseModel):
    access_code: str
    instructor_name: Optional[str] = None


class RubricCriterionInput(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    points: float = Field(gt=0, le=50)
    description: str = ""


class UploadQuestionRequest(BaseModel):
    question_type: str = "mcq"  # mcq | calculation | derivation | coding
    topic: str = Field(min_length=2, max_length=200)
    chapter: Optional[int] = None
    difficulty: str = "intermediate"
    question: str = Field(min_length=10)
    options: Optional[Dict[str, str]] = None
    correct_answer: Optional[str] = None
    points: float = Field(default=1.0, gt=0, le=50)
    explanation: str = ""
    criteria: List[RubricCriterionInput] = Field(default_factory=list)
    reference_answer: Optional[str] = None

    @field_validator("question_type")
    @classmethod
    def _valid_type(cls, v: str) -> str:
        val = (v or "").strip().lower()
        if val not in ("mcq", "calculation", "derivation", "coding"):
            raise ValueError("question_type must be mcq, calculation, derivation, or coding")
        return val

    @field_validator("difficulty")
    @classmethod
    def _valid_diff(cls, v: str) -> str:
        val = (v or "intermediate").strip().lower()
        return val if val in ("beginner", "intermediate", "advanced") else "intermediate"

    @model_validator(mode="after")
    def _validate_format_fields(self):
        if self.question_type in ("mcq", "calculation"):
            if not self.options:
                raise ValueError("MCQ and calculation questions require options A-D.")
            cleaned: Dict[str, str] = {}
            for k, val in self.options.items():
                key = k.strip().upper()
                if key in LETTERS and str(val).strip():
                    cleaned[key] = str(val).strip()
            if sorted(cleaned.keys()) != list(LETTERS):
                raise ValueError("Options must include non-empty A, B, C, and D.")
            if len({v.lower() for v in cleaned.values()}) != 4:
                raise ValueError("All four options A-D must be distinct.")
            self.options = {k: cleaned[k] for k in LETTERS}
            ans = (self.correct_answer or "").strip().upper()
            if ans not in LETTERS:
                raise ValueError("correct_answer must be A, B, C, or D.")
            self.correct_answer = ans
        else:
            if len(self.question.strip()) < 80:
                raise ValueError("Open-ended derivation/coding exercises must be at least 80 characters so the quiz generator indexes them.")
            if not self.criteria:
                raise ValueError("Open-ended exercises require at least one rubric criterion.")
        return self


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _load_jsonl(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        return []
    rows: List[Dict[str, Any]] = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            if line.strip():
                try:
                    rows.append(json.loads(line))
                except json.JSONDecodeError:
                    continue
    return rows


def _table_exists(conn, table_name: str) -> bool:
    row = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
        (table_name,),
    ).fetchone()
    return row is not None


def _token_jaccard(a: str, b: str) -> float:
    ta = set(a.lower().split())
    tb = set(b.lower().split())
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / len(ta | tb)


# ---------------------------------------------------------------------------
# Auth Endpoints
# ---------------------------------------------------------------------------

@router.post("/login")
async def instructor_login(req: InstructorLoginRequest):
    expected = settings.INSTRUCTOR_ACCESS_CODE
    if not hmac.compare_digest(req.access_code.strip(), expected):
        raise HTTPException(status_code=401, detail="Invalid instructor access code.")
    name = (req.instructor_name or "").strip() or settings.INSTRUCTOR_NAME
    token = create_instructor_token(name)
    return {
        "authenticated": True,
        "token": token,
        "instructor_name": name,
    }


@router.get("/verify")
async def instructor_verify(claims: Dict[str, Any] = Depends(require_instructor)):
    return {
        "authenticated": True,
        "instructor_name": claims.get("name", settings.INSTRUCTOR_NAME),
    }


# ---------------------------------------------------------------------------
# Class Analytics, Submissions & Safety Endpoints
# ---------------------------------------------------------------------------

@router.get("/overview")
async def get_instructor_overview(_claims: Dict[str, Any] = Depends(require_instructor)):
    """
    Aggregates class mastery per chapter, student progress, submissions/grades,
    intrusion alerts, anti-plagiarism flags, and question bank inventory.
    """
    with engine.db._conn() as conn:
        profile_rows = conn.execute(
            "SELECT student_id, display_name, created_at FROM student_profiles"
        ).fetchall()
        ks_rows = conn.execute(
            "SELECT student_id, chapter, p_known, attempts, correct, updated_at FROM knowledge_state"
        ).fetchall()
        event_rows = conn.execute(
            "SELECT id, student_id, kind, chapter, details, created_at "
            "FROM learning_events ORDER BY id DESC LIMIT 250"
        ).fetchall()

        ext_security_alerts: List[Dict[str, Any]] = []
        if _table_exists(conn, "security_alerts"):
            sec_rows = conn.execute(
                "SELECT * FROM security_alerts ORDER BY rowid DESC LIMIT 100"
            ).fetchall()
            cols = [d[0] for d in conn.execute("SELECT * FROM security_alerts LIMIT 0").description]
            ext_security_alerts = [dict(zip(cols, r)) for r in sec_rows]

        ext_plagiarism_flags: List[Dict[str, Any]] = []
        if _table_exists(conn, "plagiarism_flags"):
            plag_rows = conn.execute(
                "SELECT * FROM plagiarism_flags ORDER BY rowid DESC LIMIT 100"
            ).fetchall()
            cols = [d[0] for d in conn.execute("SELECT * FROM plagiarism_flags LIMIT 0").description]
            ext_plagiarism_flags = [dict(zip(cols, r)) for r in plag_rows]

    # Organize knowledge states per student and per chapter
    student_map: Dict[str, Dict[str, Any]] = {}
    for sid, display_name, _created_at in profile_rows:
        student_map[sid] = {
            "student_id": sid,
            "display_name": display_name or sid,
            "chapters": {},
            "quizzes_taken": 0,
            "code_runs": 0,
            "gradings": 0,
            "tutor_questions": 0,
            "total_attempts": 0,
            "last_active": None,
        }

    chapter_stats: Dict[int, Dict[str, Any]] = {
        ch: {
            "chapter": ch,
            "topic": CHAPTERS[ch],
            "p_sum": 0.0,
            "students_tracked": 0,
            "students_practised": 0,
            "attempts": 0,
            "correct": 0,
            "struggling_students": 0,
        }
        for ch in topological_order()
    }

    for sid, ch, p_known, attempts, correct, updated_at in ks_rows:
        if sid not in student_map:
            student_map[sid] = {
                "student_id": sid,
                "display_name": sid,
                "chapters": {},
                "quizzes_taken": 0,
                "code_runs": 0,
                "gradings": 0,
                "tutor_questions": 0,
                "total_attempts": 0,
                "last_active": None,
            }
        student_map[sid]["chapters"][ch] = {
            "p_known": float(p_known),
            "attempts": int(attempts),
            "correct": int(correct),
        }
        student_map[sid]["total_attempts"] += int(attempts)
        if updated_at:
            ts_ms = int(float(updated_at) * 1000)
            prev = student_map[sid]["last_active"]
            student_map[sid]["last_active"] = max(prev, ts_ms) if prev else ts_ms

        if ch in chapter_stats:
            cs = chapter_stats[ch]
            cs["p_sum"] += float(p_known)
            cs["students_tracked"] += 1
            if attempts > 0:
                cs["students_practised"] += 1
                cs["attempts"] += int(attempts)
                cs["correct"] += int(correct)
                if p_known < 0.5:
                    cs["struggling_students"] += 1

    submissions: List[Dict[str, Any]] = []
    intrusion_alerts: List[Dict[str, Any]] = []
    violation_counts: Dict[str, int] = defaultdict(int)
    text_snippets_by_task: Dict[str, List[Dict[str, Any]]] = defaultdict(list)

    for eid, sid, kind, ch, raw_details, created_at in event_rows:
        try:
            details = json.loads(raw_details) if raw_details else {}
        except Exception:
            details = {}
        ts_ms = int(float(created_at) * 1000)

        if sid not in student_map:
            student_map[sid] = {
                "student_id": sid,
                "display_name": sid,
                "chapters": {},
                "quizzes_taken": 0,
                "code_runs": 0,
                "gradings": 0,
                "tutor_questions": 0,
                "total_attempts": 0,
                "last_active": ts_ms,
            }
        else:
            prev = student_map[sid]["last_active"]
            student_map[sid]["last_active"] = max(prev, ts_ms) if prev else ts_ms

        if kind == "quiz":
            student_map[sid]["quizzes_taken"] += 1
        elif kind == "code":
            student_map[sid]["code_runs"] += 1
        elif kind == "grade":
            student_map[sid]["gradings"] += 1
        elif kind == "tutor":
            student_map[sid]["tutor_questions"] += 1

        if kind in ("quiz", "code", "grade"):
            topic = details.get("topic") or details.get("task_id") or CHAPTERS.get(ch, "NLP")
            if kind == "quiz":
                score = details.get("score")
                max_score = details.get("max_score", 1.0)
                is_success = bool(details.get("is_correct"))
            elif kind == "code":
                score = details.get("passed_tests", 0)
                max_score = details.get("total_tests", 1)
                is_success = bool(details.get("is_success"))
            else:
                score = details.get("earned_score", 0.0)
                max_score = details.get("total_score", 1.0)
                is_success = bool(max_score and (float(score) / float(max_score)) >= 0.5)

            submissions.append({
                "id": str(eid),
                "student_id": sid,
                "kind": kind,
                "chapter": ch,
                "topic": topic,
                "score": score,
                "max_score": max_score,
                "is_success": is_success,
                "error_type": details.get("error_type"),
                "timestamp": ts_ms,
                "details": details,
            })

            # Collect text snippets if stored for lightweight fallback plagiarism check
            snippet = details.get("submission_text") or details.get("code")
            if isinstance(snippet, str) and len(snippet.split()) >= 12:
                key = str(details.get("task_id") or details.get("problem") or topic)
                text_snippets_by_task[key].append({
                    "student_id": sid,
                    "text": snippet,
                    "timestamp": ts_ms,
                })

        if kind == "code" and details.get("error_type") == "SecurityViolation":
            violation_counts[sid] += 1
            intrusion_alerts.append({
                "id": f"evt-{eid}",
                "student_id": sid,
                "task_id": details.get("task_id") or "sandbox",
                "error_type": "SecurityViolation",
                "violation": details.get("violation") or "Forbidden import or builtin blocked by AST sandbox.",
                "rate_limited": violation_counts[sid] >= 3,
                "timestamp": ts_ms,
                "source": "sandbox_event",
            })

    # Merge any rows from Yacine's dedicated security_alerts table if present
    for idx, row in enumerate(ext_security_alerts):
        intrusion_alerts.append({
            "id": str(row.get("id", f"sec-{idx}")),
            "student_id": row.get("student_id", "unknown"),
            "task_id": row.get("task_id", "sandbox"),
            "error_type": row.get("error_type", "SecurityViolation"),
            "violation": row.get("violation") or row.get("message") or "Security policy violation",
            "rate_limited": bool(row.get("rate_limited", False)),
            "timestamp": int(float(row.get("created_at", time.time())) * 1000)
            if row.get("created_at", 0) < 1e12 else int(row.get("created_at", 0)),
            "source": "detector",
        })

    # Merge any rows from Yacine's plagiarism_flags table + fallback heuristic
    plagiarism_flags: List[Dict[str, Any]] = []
    for idx, row in enumerate(ext_plagiarism_flags):
        plagiarism_flags.append({
            "id": str(row.get("id", f"plag-{idx}")),
            "student_id": row.get("student_id", "unknown"),
            "matched_student_id": row.get("matched_student_id", "unknown"),
            "task_or_problem": row.get("task_id_or_problem") or row.get("task_id") or "Submission",
            "similarity_score": float(row.get("similarity_score", 0.0)),
            "timestamp": int(float(row.get("created_at", time.time())) * 1000)
            if row.get("created_at", 0) < 1e12 else int(row.get("created_at", 0)),
            "source": "detector",
        })

    if not plagiarism_flags:
        seen_pairs = set()
        for key, items in text_snippets_by_task.items():
            for i in range(len(items)):
                for j in range(i + 1, len(items)):
                    a, b = items[i], items[j]
                    if a["student_id"] == b["student_id"]:
                        continue
                    pair = tuple(sorted((a["student_id"], b["student_id"]))) + (key,)
                    if pair in seen_pairs:
                        continue
                    sim = _token_jaccard(a["text"], b["text"])
                    if sim >= 0.80:
                        seen_pairs.add(pair)
                        plagiarism_flags.append({
                            "id": f"heur-{len(plagiarism_flags) + 1}",
                            "student_id": a["student_id"],
                            "matched_student_id": b["student_id"],
                            "task_or_problem": key,
                            "similarity_score": round(sim, 3),
                            "timestamp": max(a["timestamp"], b["timestamp"]),
                            "source": "heuristic",
                        })

    # Build final student roster
    students: List[Dict[str, Any]] = []
    n_chapters = len(CHAPTERS)
    for sid, s in student_map.items():
        ch_dict = s["chapters"]
        overall = (
            sum(ch_dict[c]["p_known"] if c in ch_dict else bkt.P_INIT for c in CHAPTERS) / n_chapters
        )
        mastered = sum(1 for c in ch_dict.values() if c["p_known"] >= bkt.MASTERED)
        practised = sum(1 for c in ch_dict.values() if c["attempts"] > 0)
        students.append({
            "student_id": sid,
            "display_name": s["display_name"],
            "overall_mastery_pct": round(overall * 100, 1),
            "chapters_mastered": mastered,
            "chapters_practised": practised,
            "total_attempts": s["total_attempts"],
            "quizzes_taken": s["quizzes_taken"],
            "code_runs": s["code_runs"],
            "gradings": s["gradings"],
            "last_active": s["last_active"],
        })
    students.sort(key=lambda item: (item["last_active"] or 0), reverse=True)

    # Build chapter mastery list
    chapter_mastery: List[Dict[str, Any]] = []
    for ch, cs in chapter_stats.items():
        tracked = cs["students_tracked"]
        avg_p = (cs["p_sum"] / tracked) if tracked else bkt.P_INIT
        att = cs["attempts"]
        chapter_mastery.append({
            "chapter": ch,
            "topic": cs["topic"],
            "avg_mastery": round(avg_p, 4),
            "avg_mastery_pct": round(avg_p * 100, 1),
            "students_practised": cs["students_practised"],
            "total_attempts": att,
            "accuracy_pct": round((cs["correct"] / att) * 100, 1) if att else None,
            "struggling_students": cs["struggling_students"],
        })

    bank_items = _load_jsonl(EXERCISE_BANK_PATH)
    rubric_items = _load_jsonl(RUBRICS_PATH)
    instructor_uploaded = [
        item for item in bank_items + rubric_items
        if str(item.get("id", "")).startswith("INST-") or item.get("source") == "instructor_upload"
    ]

    avg_class_mastery = (
        round(sum(s["overall_mastery_pct"] for s in students) / len(students), 1)
        if students else round(bkt.P_INIT * 100, 1)
    )

    return {
        "summary": {
            "total_students": len(students),
            "average_mastery_pct": avg_class_mastery,
            "total_submissions": len(submissions),
            "intrusion_alerts_count": len(intrusion_alerts),
            "plagiarism_flags_count": len(plagiarism_flags),
            "exercise_bank_count": len(bank_items),
            "rubrics_count": len(rubric_items),
            "instructor_questions_count": len(instructor_uploaded),
        },
        "chapter_mastery": chapter_mastery,
        "students": students,
        "submissions": submissions[:100],
        "intrusion_alerts": intrusion_alerts,
        "plagiarism_flags": plagiarism_flags,
    }


# ---------------------------------------------------------------------------
# Instructor Question Bank Upload Endpoints
# ---------------------------------------------------------------------------

@router.get("/questions")
async def list_instructor_questions(_claims: Dict[str, Any] = Depends(require_instructor)):
    bank_items = [
        {**row, "target": "exercise_bank"}
        for row in _load_jsonl(EXERCISE_BANK_PATH)
        if str(row.get("id", "")).startswith("INST-") or row.get("source") == "instructor_upload"
    ]
    rubric_items = [
        {**row, "target": "grading_rubrics"}
        for row in _load_jsonl(RUBRICS_PATH)
        if str(row.get("id", "")).startswith("INST-") or row.get("source") == "instructor_upload"
    ]
    return {
        "questions": list(reversed(bank_items + rubric_items)),
        "exercise_bank_total": len(_load_jsonl(EXERCISE_BANK_PATH)),
        "rubrics_total": len(_load_jsonl(RUBRICS_PATH)),
    }


@router.post("/questions")
async def upload_instructor_question(
    req: UploadQuestionRequest,
    claims: Dict[str, Any] = Depends(require_instructor),
):
    """
    Appends an instructor-authored MCQ/calculation question to data/sft/exercise_bank.jsonl
    or an open-ended derivation/coding exercise to data/sft/grading_rubrics.jsonl, and
    clears QuizGenerator's cache so it is immediately available to students.
    """
    resolved_ch = resolve_chapter(req.topic, req.chapter)
    short_uid = uuid.uuid4().hex[:6].upper()
    author = claims.get("name", settings.INSTRUCTOR_NAME)

    if req.question_type in ("mcq", "calculation"):
        item_id = f"INST-{req.question_type[:3].upper()}-{short_uid}"
        record = {
            "id": item_id,
            "chapter": resolved_ch,
            "topic": req.topic.strip(),
            "difficulty": req.difficulty,
            "type": req.question_type,
            "source": "instructor_upload",
            "authored_by": author,
            "question": req.question.strip(),
            "options": req.options,
            "correct_answer": req.correct_answer,
            "points": float(req.points),
            "explanation": req.explanation.strip() or f"Instructor-authored answer: {req.correct_answer}.",
        }
        EXERCISE_BANK_PATH.parent.mkdir(parents=True, exist_ok=True)
        with EXERCISE_BANK_PATH.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
        quiz_generator._bank.cache_clear()
        target_file = "exercise_bank.jsonl"
    else:
        item_id = f"INST-RUBRIC-{short_uid}"
        criteria_dicts = [
            {"name": c.name.strip(), "points": float(c.points), "description": c.description.strip()}
            for c in req.criteria
        ]
        max_score = sum(c["points"] for c in criteria_dicts)
        sample_subs = []
        if req.reference_answer and req.reference_answer.strip():
            sample_subs.append({
                "student_id": "INSTRUCTOR-REF",
                "text": req.reference_answer.strip(),
                "score": max_score,
                "feedback": "Instructor reference solution.",
                "review": "approved",
            })
        record = {
            "id": item_id,
            "topic": req.topic.strip(),
            "chapter": resolved_ch,
            "source": "instructor_upload",
            "authored_by": author,
            "exercise": req.question.strip(),
            "criteria": criteria_dicts,
            "max_score": max_score,
            "sample_submissions": sample_subs,
        }
        RUBRICS_PATH.parent.mkdir(parents=True, exist_ok=True)
        with RUBRICS_PATH.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
        quiz_generator._rubric_exercises.cache_clear()
        target_file = "grading_rubrics.jsonl"

    return {
        "status": "created",
        "id": item_id,
        "chapter": resolved_ch,
        "target_file": target_file,
        "question": record,
    }

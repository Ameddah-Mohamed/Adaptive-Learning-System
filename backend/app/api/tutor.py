"""
Tutor Chat API Endpoints with grounding, multi-turn memory, streaming support and voice questions.
"""

from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
import json
import logging

from src.models.tutor_agent import NLPTutorAgent, clean_answer
from backend.app.core.config import settings
from src.learner.db import LearningDatabase
from src.speech.transcriber import SpeechTranscriber, TranscriptionError

router = APIRouter(prefix="/tutor", tags=["Tutor"])

logger = logging.getLogger(__name__)

# The agent owns retrieval (hybrid, slides first, similarity gate from src/rag/config.py,
# no access to instructor_eval_kb), prompt building and the Ollama call.
agent = NLPTutorAgent(model_name=settings.DEFAULT_LLM)
retriever = agent.retriever
db = LearningDatabase()
# Speech-to-text for voice questions (faster-whisper, loaded on first use)
transcriber = SpeechTranscriber()


def _recent_history(session_id: str, n: int = 6) -> List[Dict[str, Any]]:
    """Last n messages of the session, oldest first (used to resolve follow-up questions).

    LearningDatabase.get_chat_history returns the OLDEST rows first, so read a wider window
    and keep the tail. A database problem never blocks the tutor: it just answers without history.
    """
    try:
        return db.get_chat_history(session_id=session_id, limit=200)[-n:]
    except Exception as e:
        logger.warning("Could not read chat history for %s: %s", session_id, e)
        return []


def _save_turn(session_id: str, student_id: str, question: str, answer: str,
               chapter: Optional[int], n_citations: int) -> None:
    """Persist one question/answer pair + a learning event, using the src/learner/db.py API."""
    try:
        db.ensure_chat_session(session_id, student_id)
        db.add_chat_message(session_id, student_id, "user", question)
        db.add_chat_message(session_id, student_id, "assistant", answer)
        db.record_learning_event(student_id, "tutor", {
            "question": question[:120], "chapter": chapter, "citations_count": n_citations})
    except Exception as e:
        logger.warning("Could not save tutor turn for %s: %s", session_id, e)


class ChatRequest(BaseModel):
    question: str
    model: Optional[str] = None
    chapter_filter: Optional[int] = None
    category_filter: Optional[str] = None
    top_k: int = 3
    session_id: Optional[str] = "default_session"
    student_id: Optional[str] = "default_student"


class CitationItem(BaseModel):
    index: Optional[int] = None        # the [n] used in the answer text
    citation: str
    document: str
    slide_num: Optional[int] = None
    relevance_score: float
    excerpt: str
    source_type: Optional[str] = None
    page: Optional[int] = None
    collection: Optional[str] = None


class ChatResponse(BaseModel):
    question: str
    answer: str
    citations: List[CitationItem]
    session_id: Optional[str] = None
    abstained: bool = False


@router.post("/chat", response_model=ChatResponse)
async def ask_tutor(req: ChatRequest):
    try:
        model_name = req.model or settings.DEFAULT_LLM
        session_id = req.session_id or "default_session"
        student_id = req.student_id or "default_student"

        # 1. Recent conversation for multi-turn awareness (also used to resolve follow-ups)
        history = _recent_history(session_id)

        # 2. Retrieve (slides → labs → textbook) and generate a grounded answer
        result = agent.answer_question(req.question, history=history, chapter=req.chapter_filter,
                                       model=model_name, top_k=req.top_k)
        answer_content = result["answer"]
        citations = [CitationItem(**c) for c in result["citations"]]

        # 3. Persist the turn (multi-turn memory) and a learning event in SQLite
        _save_turn(session_id, student_id, req.question, answer_content,
                   req.chapter_filter, len(citations))

        return ChatResponse(
            question=req.question,
            answer=answer_content,
            citations=citations,
            session_id=session_id,
            abstained=result["abstained"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/chat/stream")
async def ask_tutor_stream(req: ChatRequest):
    """
    Streams tokens in Server-Sent Events (SSE) format with multi-turn history.
    """
    try:
        model_name = req.model or settings.DEFAULT_LLM
        session_id = req.session_id or "default_session"
        student_id = req.student_id or "default_student"

        history = _recent_history(session_id)
        ctx = agent.prepare(req.question, history=history, chapter=req.chapter_filter, top_k=req.top_k)
        citations_data = ctx.citations

        def event_stream():
            accumulated_tokens = []
            for ev in agent.stream_answer(req.question, model=model_name, ctx=ctx):
                if ev["type"] == "citations":
                    # citations first (empty list + abstained flag when the topic is off-syllabus)
                    yield f"event: citations\ndata: {json.dumps(ev['citations'])}\n\n"
                elif ev["type"] == "token":
                    accumulated_tokens.append(ev["token"])
                    yield f"event: token\ndata: {json.dumps({'token': ev['token']})}\n\n"
            yield "event: done\ndata: {}\n\n"

            # Persist dialogue on stream completion
            full_response = clean_answer("".join(accumulated_tokens))
            if full_response:
                _save_turn(session_id, student_id, req.question, full_response,
                           req.chapter_filter, len(citations_data))

        return StreamingResponse(event_stream(), media_type="text/event-stream")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/history")
async def get_chat_history(
    session_id: str = Query("default_session"),
    limit: int = Query(20, ge=1, le=100)
):
    """
    Returns the recent multi-turn chat message history for the session.
    """
    try:
        history = db.get_chat_history(session_id=session_id, limit=limit)
        return {"session_id": session_id, "messages": history}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# --------------------------------------------------------------------------- voice questions
class TranscriptionResponse(BaseModel):
    text: str
    language: Optional[str] = None
    language_probability: Optional[float] = None
    duration: float = 0.0
    confidence: Optional[float] = None
    model: str


@router.get("/voice/status")
async def voice_status():
    """Whether voice input can be used (faster-whisper installed, model loadable)."""
    return transcriber.status()


@router.post("/transcribe", response_model=TranscriptionResponse)
async def transcribe_question(request: Request, language: Optional[str] = Query(None)):
    """
    Speech-to-text for a spoken tutor question. The body is the raw recording
    (audio/webm, audio/ogg, audio/mp4 or audio/wav). The returned text is meant to be
    checked by the student and then sent to /chat or /chat/stream like a typed question,
    so it goes through the same retrieval, similarity gate, guided mode and tutor model.
    """
    audio = await request.body()
    try:
        out = await run_in_threadpool(transcriber.transcribe, audio, language,
                                      request.headers.get("content-type"))
    except TranscriptionError as e:
        raise HTTPException(status_code=e.status, detail=str(e))
    return TranscriptionResponse(**out)

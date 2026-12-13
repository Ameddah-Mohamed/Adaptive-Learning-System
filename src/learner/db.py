"""
Learning state database (SQLite).

Tables:
    student_profiles   one row per student
    knowledge_state    BKT P(known) per student and course chapter, plus attempt counts
    learning_events    every quiz answer, code run, grading and tutor question
    chat_history       tutor conversation turns

A file database runs in WAL mode so the API can read while it writes. Pass
":memory:" for a throwaway database (tests): it keeps one shared connection,
because every new connection to ":memory:" would be a new empty database.
"""

import json
import logging
import sqlite3
import threading
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional

from src.learner.bkt import P_INIT
from src.learner.curriculum import CHAPTERS, resolve_chapter

logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DB_PATH = PROJECT_ROOT / "data" / "learning_state.db"

_SCHEMA = """
CREATE TABLE IF NOT EXISTS student_profiles (
    student_id TEXT PRIMARY KEY,
    display_name TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS knowledge_state (
    student_id TEXT NOT NULL,
    chapter INTEGER NOT NULL,
    p_known REAL NOT NULL,
    attempts INTEGER NOT NULL DEFAULT 0,
    correct INTEGER NOT NULL DEFAULT 0,
    updated_at REAL,
    PRIMARY KEY (student_id, chapter)
);
CREATE TABLE IF NOT EXISTS learning_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id TEXT NOT NULL,
    kind TEXT NOT NULL,
    chapter INTEGER,
    details TEXT,
    created_at REAL NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_events_student ON learning_events (student_id, id);
CREATE TABLE IF NOT EXISTS chat_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id TEXT,
    student_id TEXT,
    role TEXT,
    content TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""


class LearningDatabase:
    """SQLite persistence for the learner model."""

    def __init__(self, db_path: Optional[str] = None):
        self._memory = str(db_path) == ":memory:"
        self._lock = threading.Lock()
        if self._memory:
            self.db_path = ":memory:"
            self._shared = sqlite3.connect(":memory:", check_same_thread=False)
        else:
            self.db_path = Path(db_path) if db_path else DEFAULT_DB_PATH
            self.db_path.parent.mkdir(parents=True, exist_ok=True)
            self._shared = None
        self._init_db()

    @contextmanager
    def _conn(self) -> Iterator[sqlite3.Connection]:
        """A connection that commits on success and rolls back on error."""
        if self._memory:
            with self._lock:
                try:
                    yield self._shared
                    self._shared.commit()
                except Exception:
                    self._shared.rollback()
                    raise
            return
        conn = sqlite3.connect(self.db_path, timeout=10)
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _init_db(self):
        with self._conn() as conn:
            if not self._memory:
                conn.execute("PRAGMA journal_mode=WAL;")
            conn.executescript(_SCHEMA)

    # ------------------------------------------------------------------ students

    def ensure_student_profile(self, student_id: str, display_name: Optional[str] = None):
        with self._conn() as conn:
            conn.execute(
                "INSERT OR IGNORE INTO student_profiles (student_id, display_name) VALUES (?, ?)",
                (student_id, display_name or student_id),
            )

    # ---------------------------------------------------------------------- chat

    def ensure_chat_session(self, session_id: str, student_id: str):
        self.ensure_student_profile(student_id)

    def add_chat_message(self, session_id: str, student_id: str, role: str, content: str):
        with self._conn() as conn:
            conn.execute(
                "INSERT INTO chat_history (session_id, student_id, role, content) VALUES (?, ?, ?, ?)",
                (session_id, student_id, role, content),
            )

    def get_chat_history(self, session_id: str, limit: int = 20) -> List[Dict[str, Any]]:
        """The last `limit` messages of a session, oldest first."""
        with self._conn() as conn:
            rows = conn.execute(
                "SELECT role, content FROM chat_history WHERE session_id = ? ORDER BY id DESC LIMIT ?",
                (session_id, limit),
            ).fetchall()
        return [{"role": r, "content": c} for r, c in reversed(rows)]

    # ------------------------------------------------------------ knowledge state

    def get_knowledge_states(self, student_id: str) -> Dict[int, Dict[str, Any]]:
        """BKT state of every course chapter; chapters never practised get the prior."""
        with self._conn() as conn:
            rows = conn.execute(
                "SELECT chapter, p_known, attempts, correct, updated_at FROM knowledge_state "
                "WHERE student_id = ?",
                (student_id,),
            ).fetchall()
        stored = {r[0]: r for r in rows}
        states = {}
        for ch in CHAPTERS:
            if ch in stored:
                _, p, attempts, correct, updated = stored[ch]
                states[ch] = {"p_known": p, "attempts": attempts, "correct": correct, "updated_at": updated}
            else:
                states[ch] = {"p_known": P_INIT, "attempts": 0, "correct": 0, "updated_at": None}
        return states

    def get_chapter_mastery(self, student_id: str, chapter: int) -> float:
        with self._conn() as conn:
            row = conn.execute(
                "SELECT p_known FROM knowledge_state WHERE student_id = ? AND chapter = ?",
                (student_id, chapter),
            ).fetchone()
        return row[0] if row else P_INIT

    def save_chapter_mastery(self, student_id: str, chapter: int, p_known: float,
                             correct: Optional[bool] = None):
        """
        Store a new P(known). `correct` counts the observation as an attempt
        (True/False); None stores the value without counting an attempt.
        """
        attempt = 0 if correct is None else 1
        right = 1 if correct else 0
        with self._conn() as conn:
            conn.execute(
                "INSERT INTO knowledge_state (student_id, chapter, p_known, attempts, correct, updated_at) "
                "VALUES (?, ?, ?, ?, ?, ?) "
                "ON CONFLICT(student_id, chapter) DO UPDATE SET p_known = excluded.p_known, "
                "attempts = attempts + excluded.attempts, correct = correct + excluded.correct, "
                "updated_at = excluded.updated_at",
                (student_id, chapter, p_known, attempt, right, time.time()),
            )

    # Starter-contract helpers, keyed by topic text instead of chapter number.

    def get_all_mastery(self, student_id: str) -> Dict[str, float]:
        """Chapter title -> P(known), for every course chapter."""
        return {CHAPTERS[ch]: s["p_known"] for ch, s in self.get_knowledge_states(student_id).items()}

    def get_topic_mastery(self, student_id: str, topic: str) -> float:
        chapter = resolve_chapter(topic)
        return self.get_chapter_mastery(student_id, chapter) if chapter else P_INIT

    def update_topic_mastery(self, student_id: str, topic: str, new_score: float):
        chapter = resolve_chapter(topic)
        if chapter is None:
            logger.warning("update_topic_mastery: no chapter for topic %r, not stored", topic)
            return
        self.save_chapter_mastery(student_id, chapter, new_score)

    # -------------------------------------------------------------------- events

    def record_learning_event(self, student_id: str, event_type: str, details: Dict[str, Any]):
        details = dict(details or {})
        chapter = details.get("chapter")
        if chapter is not None:
            try:
                chapter = int(chapter)
            except (TypeError, ValueError):
                chapter = None
        with self._conn() as conn:
            conn.execute(
                "INSERT INTO learning_events (student_id, kind, chapter, details, created_at) "
                "VALUES (?, ?, ?, ?, ?)",
                (student_id, event_type, chapter, json.dumps(details, default=str), time.time()),
            )

    def get_recent_events(self, student_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Most recent events first. `timestamp` is in milliseconds, like JavaScript's Date.now()."""
        with self._conn() as conn:
            rows = conn.execute(
                "SELECT id, kind, chapter, details, created_at FROM learning_events "
                "WHERE student_id = ? ORDER BY id DESC LIMIT ?",
                (student_id, limit),
            ).fetchall()
        return [
            {
                "id": str(eid),
                "kind": kind,
                "chapter": chapter,
                "details": json.loads(details) if details else {},
                "timestamp": int(created * 1000),
            }
            for eid, kind, chapter, details, created in rows
        ]

    def count_events(self, student_id: str) -> Dict[str, int]:
        """Number of events of each kind for a student."""
        with self._conn() as conn:
            rows = conn.execute(
                "SELECT kind, COUNT(*) FROM learning_events WHERE student_id = ? GROUP BY kind",
                (student_id,),
            ).fetchall()
        return dict(rows)

    # --------------------------------------------------------------------- reset

    def reset_student_data(self, student_id: str):
        with self._conn() as conn:
            conn.execute("DELETE FROM knowledge_state WHERE student_id = ?", (student_id,))
            conn.execute("DELETE FROM learning_events WHERE student_id = ?", (student_id,))
            conn.execute("DELETE FROM chat_history WHERE student_id = ?", (student_id,))

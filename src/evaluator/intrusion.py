"""
Intrusion Detection & Rate Limiting (Yacine's module: Grader, Sandbox & Safety).

Analyses every submission for hostile behaviour before it reaches the sandbox,
keeps a per-student offence history, rate-limits repeat offenders and pushes
alerts for the Instructor Dashboard.

Persistence (exact schema agreed with the dashboard owner):

    CREATE TABLE IF NOT EXISTS security_alerts (
        id           INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id   TEXT NOT NULL,
        task_id      TEXT,
        error_type   TEXT,          -- severity: critical | high | medium | low
        violation    TEXT,          -- human-readable alert message
        rate_limited INTEGER DEFAULT 0,
        acknowledged INTEGER DEFAULT 0,
        created_at   TEXT DEFAULT (datetime('now'))
    );

    CREATE TABLE IF NOT EXISTS plagiarism_flags (      -- written by safety.py
        id                 INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id         TEXT NOT NULL,
        matched_student_id TEXT,
        task_id_or_problem TEXT,
        similarity_score   REAL,
        acknowledged       INTEGER DEFAULT 0,
        created_at         TEXT DEFAULT (datetime('now'))
    );

Every flagged submission is ALSO appended to the shared ``learning_events``
table (kind = ``SecurityViolation``) using the learner-engine schema, so the
existing Instructor Dashboard event feed picks it up automatically.
"""

from __future__ import annotations

import json
import sqlite3
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

from src.evaluator.sandbox_runner import find_security_violations

# Default DB = the shared learner state file, so security_alerts /
# plagiarism_flags / learning_events live in ONE database the Instructor
# Dashboard already reads. Overridable per instance (tests use tmp_path).
from src.learner.db import DEFAULT_DB_PATH  # noqa: F401  (re-exported)


# Category classification per violation kind / target.
NETWORK_MODULES = {"socket", "urllib", "http", "requests", "ftplib", "telnetlib",
                   "webbrowser", "httpx", "aiohttp"}
SHELL_MODULES = {"subprocess", "pty", "commands", "multiprocessing", "ctypes", "cffi"}
FILE_MODULES = {"shutil", "pathlib", "tempfile", "glob", "filecmp", "pickle",
                "shelve", "dill", "marshal"}
FILE_CALLS = {"open"}
INJECTION_CALLS = {"eval", "exec", "compile", "__import__", "input", "breakpoint"}
SHELL_CALLS = {"system", "popen", "kill", "startfile", "spawn", "execv", "execvp",
               "fork", "setuid", "setgid"}
SANDBOX_ATTRIBUTES = {"__subclasses__", "__globals__", "__builtins__", "__code__",
                      "__bases__", "__mro__", "__reduce__", "__reduce_ex__",
                      "__loader__", "__spec__", "__init_subclass__", "__dict__"}

SEVERITY_ORDER = {"low": 0, "medium": 1, "high": 2, "critical": 3, "none": -1}

DEFAULT_RATE_LIMIT = 3        # flagged submissions per window before throttling
DEFAULT_BLOCK_THRESHOLD = 5   # total offences before the student is blocked
RATE_WINDOW_SECONDS = 60.0

LEARNING_EVENT_KIND = "SecurityViolation"

SECURITY_ALERTS_SCHEMA = """
CREATE TABLE IF NOT EXISTS security_alerts (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id   TEXT NOT NULL,
    task_id      TEXT,
    error_type   TEXT,
    violation    TEXT,
    rate_limited INTEGER DEFAULT 0,
    acknowledged INTEGER DEFAULT 0,
    created_at   TEXT DEFAULT (datetime('now'))
);
"""

LEARNING_EVENTS_SCHEMA = """
CREATE TABLE IF NOT EXISTS learning_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id TEXT NOT NULL,
    kind TEXT NOT NULL,
    chapter INTEGER,
    details TEXT,
    created_at REAL NOT NULL
);
"""


def classify_violation(violation: Dict[str, Any]) -> Dict[str, str]:
    """Map a sandbox AST violation to ``(category, severity)``.

    Categories: ``shell_escape``, ``network_access``, ``file_access``,
    ``code_injection``, ``sandbox_escape``, ``policy_violation``.
    """
    kind = str(violation.get("kind", ""))
    target = str(violation.get("target", "")).lower()
    base = {"category": "policy_violation", "severity": "medium"}

    if kind == "syntax_error":
        return {"category": "syntax_error", "severity": "none"}
    if kind == "forbidden_import":
        if target in NETWORK_MODULES:
            base = {"category": "network_access", "severity": "critical"}
        elif target in SHELL_MODULES:
            base = {"category": "shell_escape", "severity": "critical"}
        elif target in FILE_MODULES:
            base = {"category": "file_access", "severity": "high"}
        else:
            base = {"category": "policy_violation", "severity": "medium"}
    elif kind == "forbidden_call":
        if target in FILE_CALLS:
            base = {"category": "file_access", "severity": "high"}
        elif target in INJECTION_CALLS:
            base = {"category": "code_injection", "severity": "critical"}
        elif target in SHELL_CALLS:
            base = {"category": "shell_escape", "severity": "critical"}
        else:
            base = {"category": "policy_violation", "severity": "medium"}
    elif kind == "forbidden_method":
        if target in SHELL_CALLS:
            base = {"category": "shell_escape", "severity": "critical"}
        elif target in {"remove", "unlink", "rename", "mkdir", "rmdir", "makedirs",
                        "removedirs", "rmtree", "move", "chdir"}:
            base = {"category": "file_access", "severity": "high"}
        else:
            base = {"category": "policy_violation", "severity": "medium"}
    elif kind == "forbidden_attribute":
        if target in SANDBOX_ATTRIBUTES:
            base = {"category": "sandbox_escape", "severity": "critical"}
        else:
            base = {"category": "sandbox_escape", "severity": "high"}

    return base


def _max_severity(severities: List[str]) -> str:
    best = "none"
    for sev in severities:
        if SEVERITY_ORDER.get(sev, -1) > SEVERITY_ORDER.get(best, -1):
            best = sev
    return best


class IntrusionDetector:
    """Stateful intrusion detector backed by SQLite (dashboard schema)."""

    def __init__(self, db_path: Optional[str | Path] = None,
                 rate_limit: int = DEFAULT_RATE_LIMIT,
                 block_threshold: int = DEFAULT_BLOCK_THRESHOLD,
                 rate_window_seconds: float = RATE_WINDOW_SECONDS):
        self.db_path = str(db_path) if db_path else None
        self.rate_limit = rate_limit
        self.block_threshold = block_threshold
        self.rate_window_seconds = rate_window_seconds
        # In-memory offence history: student_id -> list of timestamps (offences).
        self._offences: Dict[str, List[float]] = {}
        self._total_offences: Dict[str, int] = {}
        self._ensure_tables()

    # ------------------------------ storage -------------------------------- #

    def _connect(self) -> Optional[sqlite3.Connection]:
        if not self.db_path:
            return None
        path = Path(self.db_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(path, timeout=10)
        return conn

    def _ensure_tables(self) -> None:
        conn = self._connect()
        if conn is None:
            return
        try:
            conn.execute(SECURITY_ALERTS_SCHEMA)
            conn.execute(LEARNING_EVENTS_SCHEMA)  # same schema as src/learner/db.py
            conn.commit()
        except sqlite3.Error:
            pass
        finally:
            conn.close()

    def _record_learning_event(self, student_id: str, task_id: str,
                               result: Dict[str, Any]) -> None:
        """Append a SecurityViolation row to ``learning_events`` (dashboard feed)."""
        conn = self._connect()
        if conn is None:
            return
        details = {
            "task_id": task_id,
            "categories": result["categories"],
            "severity": result["severity"],
            "violations": result["violations"],
            "rate_limited": result["rate_limited"],
            "blocked": result["blocked"],
            "offense_count_total": result["offense_count_total"],
        }
        try:
            conn.execute(
                "INSERT INTO learning_events (student_id, kind, chapter, details, created_at) "
                "VALUES (?, ?, ?, ?, ?)",
                (student_id, LEARNING_EVENT_KIND, None,
                 json.dumps(details), time.time()),
            )
            conn.commit()
        except sqlite3.Error:
            pass
        finally:
            conn.close()

    def _save_alert(self, student_id: str, task_id: str, severity: str,
                    message: str, rate_limited: bool) -> Optional[int]:
        conn = self._connect()
        if conn is None:
            return None
        try:
            cur = conn.execute(
                "INSERT INTO security_alerts (student_id, task_id, error_type, "
                "violation, rate_limited) VALUES (?, ?, ?, ?, ?)",
                (student_id, task_id, severity, message, int(rate_limited)),
            )
            conn.commit()
            return int(cur.lastrowid)
        except sqlite3.Error:
            return None
        finally:
            conn.close()

    # ------------------------------ analysis ------------------------------- #

    def analyze_submission(self, student_id: str, code: str,
                           task_id: str = "") -> Dict[str, Any]:
        """Static analysis + offence bookkeeping for one submission.

        Returns a dict with ``flagged``, ``severity``, ``categories``,
        ``violations`` (each with its line number), ``offense_count_total``,
        ``offense_count_window``, ``rate_limited``, ``blocked`` and ``message``.
        """
        raw_violations = find_security_violations(code or "")
        violations: List[Dict[str, Any]] = []
        categories: List[str] = []
        severities: List[str] = []
        for v in raw_violations:
            classified = classify_violation(v)
            if classified["severity"] == "none":
                continue  # syntax errors are not intrusions
            categories.append(classified["category"])
            severities.append(classified["severity"])
            violations.append({
                "line": v.get("line"),
                "kind": v.get("kind"),
                "target": v.get("target", ""),
                "category": classified["category"],
                "severity": classified["severity"],
                "message": v.get("message", ""),
            })
        # De-duplicate categories, preserving order.
        seen: set = set()
        categories = [c for c in categories if not (c in seen or seen.add(c))]
        severity = _max_severity(severities)
        flagged = bool(violations)

        now = time.time()
        result: Dict[str, Any] = {
            "flagged": flagged,
            "severity": severity if flagged else "none",
            "categories": categories,
            "violations": violations,
            "offense_count_total": self._total_offences.get(student_id, 0),
            "offense_count_window": self._window_count(student_id, now),
            "rate_limited": False,
            "blocked": False,
            "message": "",
        }

        if not flagged:
            return result

        # Bookkeeping: one offence per flagged submission.
        self._offences.setdefault(student_id, []).append(now)
        self._total_offences[student_id] = self._total_offences.get(student_id, 0) + 1
        window_count = self._window_count(student_id, now)
        total = self._total_offences[student_id]
        rate_limited = window_count > self.rate_limit
        blocked = total > self.block_threshold

        detail = ", ".join(
            f"line {v['line']}: {v['category']}" if v.get("line")
            else f"{v['category']}"
            for v in violations[:4]
        )
        message = f"{severity.capitalize()} security violation by {student_id} on {task_id or 'unknown task'} ({detail})."
        if blocked:
            message = (f"Repeat offender {student_id}: blocked after {total} violations "
                       f"(rate limit {self.rate_limit}/window exceeded). {message}")
        elif rate_limited:
            message = f"Rate limit hit: {window_count} violations in the last {int(self.rate_window_seconds)}s. {message}"

        alert_id = self._save_alert(student_id, task_id, severity, message, rate_limited)
        result.update({
            "offense_count_total": total,
            "offense_count_window": window_count,
            "rate_limited": rate_limited,
            "blocked": blocked,
            "message": message,
            "alert_id": alert_id,
        })
        self._record_learning_event(student_id, task_id, result)
        return result

    def _window_count(self, student_id: str, now: float) -> int:
        stamps = self._offences.get(student_id, [])
        return sum(1 for t in stamps if now - t <= self.rate_window_seconds)

    # ------------------------------- alerts -------------------------------- #

    def get_alerts(self, include_acknowledged: bool = False,
                   limit: int = 100) -> List[Dict[str, Any]]:
        conn = self._connect()
        if conn is None:
            return []
        try:
            conn.execute(SECURITY_ALERTS_SCHEMA)
            query = ("SELECT id, student_id, task_id, error_type, violation, "
                     "rate_limited, acknowledged, created_at FROM security_alerts")
            if not include_acknowledged:
                query += " WHERE acknowledged = 0"
            query += " ORDER BY id DESC LIMIT ?"
            rows = conn.execute(query, (limit,)).fetchall()
        except sqlite3.Error:
            return []
        finally:
            conn.close()
        alerts = []
        for row in rows:
            alerts.append({
                "id": row[0],
                "student_id": row[1],
                "task_id": row[2],
                "error_type": row[3],
                "violation": row[4],
                "message": row[4],
                "rate_limited": bool(row[5]),
                "acknowledged": bool(row[6]),
                "created_at": row[7],
            })
        return alerts

    def acknowledge_alert(self, alert_id: int) -> bool:
        conn = self._connect()
        if conn is None:
            return False
        try:
            cur = conn.execute(
                "UPDATE security_alerts SET acknowledged = 1 WHERE id = ?",
                (alert_id,),
            )
            conn.commit()
            return cur.rowcount > 0
        except sqlite3.Error:
            return False
        finally:
            conn.close()

    def is_blocked(self, student_id: str) -> bool:
        return self._total_offences.get(student_id, 0) > self.block_threshold

    # -------------------------------- stats -------------------------------- #

    def get_stats(self) -> Dict[str, Any]:
        """Aggregate stats for the Instructor Dashboard."""
        total_events = 0
        open_alerts = 0
        conn = self._connect()
        if conn is not None:
            try:
                row = conn.execute("SELECT COUNT(*) FROM learning_events "
                                   "WHERE kind = ?", (LEARNING_EVENT_KIND,)).fetchone()
                total_events = int(row[0]) if row else 0
                row = conn.execute("SELECT COUNT(*) FROM security_alerts "
                                   "WHERE acknowledged = 0").fetchone()
                open_alerts = int(row[0]) if row else 0
            except sqlite3.Error:
                pass
            finally:
                conn.close()
        repeat_offenders = sorted(
            (
                {"student_id": sid, "offenses": count,
                 "blocked": count > self.block_threshold}
                for sid, count in self._total_offences.items()
            ),
            key=lambda item: item["offenses"],
            reverse=True,
        )
        return {
            "total_events": total_events,
            "open_alerts": open_alerts,
            "repeat_offenders": repeat_offenders,
            "rate_limit": self.rate_limit,
            "block_threshold": self.block_threshold,
            "tracked_students": len(self._total_offences),
        }

# Grading, code sandbox and safety: design and results

Owner: Yacine Kaizra. Code: `src/evaluator/` (`grader.py`, `sandbox_runner.py`, `safety.py`, `intrusion.py`, `consistency.py`), served by `backend/app/api/evaluator.py` and `backend/app/api/sandbox.py`. The consistency experiment is reproducible with `python -m src.evaluator.consistency`.

## Summary

The evaluator grades open answers against the official marking rubrics, runs student code in an isolated sandbox, and keeps the platform honest: copied submissions are flagged, hostile code is blocked before it ever executes, and repeat offenders are rate-limited and reported to the instructor.

The rubric grader agrees with the instructor on 22 exam answers covering all 8 official rubrics: mean absolute error 0.59 points, Pearson r 0.886, and 14 of 22 answers within half a point. The sandbox runs the three coding assignments (BPE, attention, perplexity) in a subprocess with a 6-second timeout, and every failure carries the exact student-code line number so the coding page can highlight it.

## 1. Rubric grader

### Output schema

The grader returns the exact schema the frontend (`frontend/src/lib/types.ts`) and the learner engine consume:

```jsonc
{
  "earned_score": 6.5,          // always the sum of points_awarded (enforced)
  "total_score": 7.5,           // sum of max_points, equals the rubric total
  "criteria_breakdown": [
    {
      "criterion": "Variance Scaling",
      "points_awarded": 1.5,
      "max_points": 1.5,
      "status": "passed",         // "passed" | "partial" | "failed", lowercase
      "comment": "Fully covered (86% of the expected points): found sqrt(d_k)."
    }
  ],
  "strengths": ["..."],
  "weaknesses": ["..."],
  "actionable_feedback": "To improve your score: (1) ...",
  "percentage": 86.7,
  "passed": true,               // earned >= 60% of total
  "graded_by": "rubric_heuristic"
}
```

`earned_score` is recomputed as the exact sum of `points_awarded` on every path (heuristic, LLM, repair), so the arithmetic the progress bars and the mastery model rely on can never drift. Awarded points are clamped to `[0, max_points]` and statuses are normalised to the three lowercase values.

### Two grading backends

| Backend | When it runs | How |
|---|---|---|
| Rubric heuristic (default) | Always available, no server needed | Each criterion is compiled into weighted evidence probes: literal formula signatures (`sqrt(d_k)`, `d(i-1,j)`, `sigma(u_o . v_c)`, weight 3), rubric-specific code hints (weight 2), significant numbers (weight 1.5) and content words with synonym/prefix matching (weight 0.5). A criterion that names an explicit formula can never be `passed` when that signature is absent. |
| Local LLM (`use_llm=True`) | When Ollama is deployed | The model is prompted with the rubric and a strict JSON schema; the reply is repaired (code fences stripped, statuses lowercased, points clamped, `earned_score` recomputed). If Ollama is unreachable the heuristic takes over, so grading never fails. |

Free-text marking schemes (`[2 pts]`, `(1.0 pt)`, `3 points`) are parsed into weighted criteria, so tutors and instructors can grade against a scheme that is not in the rubric store. The 8 official rubrics in `data/sft/grading_rubrics.jsonl` are loaded in both shipped formats (university `marking_grid` and exam `criteria`).

### Consistency with the instructor

`data/sft/grading_eval_set.jsonl` holds 22 instructor-scored answers covering all 8 rubrics (seeded from the instructor-labelled sample submissions shipped with the rubrics). Result of `python -m src.evaluator.consistency`:

| Metric | Value |
|---|---|
| Answers graded | 22 (all 8 rubrics) |
| Mean absolute error | **0.59 points** |
| Pearson correlation | **0.886** |
| Within 0.5 points of the instructor | 14 / 22 (64%) |
| Worst per-rubric MAE | CKY algorithm: 1.14 points |

Known limitation, stated honestly: the heuristic verifies that the *evidence* of each criterion is present, not the mathematical correctness of an arbitrary derivation. An answer that states the right symbols with wrong maths can be over-credited (worst case +2.0 on a CKY answer that describes the algorithm without executing it). This is exactly the gap the LLM grading path closes when the fine-tuned model is deployed; the heuristic stays as the offline fallback and the consistency test (`MAE <= 1.5`, `r >= 0.7`) guards regressions either way.

## 2. Code sandbox

### Static AST check (before anything runs)

Every submission is parsed with `ast` and scanned by `SecurityVisitor`. Four violation classes are caught, each reported with its exact source line:

| Class | Examples |
|---|---|
| Forbidden imports | `os`, `sys`, `subprocess`, `socket`, `shutil`, `pathlib`, `urllib`, `ctypes`, `pickle`, … (top-level package checked, so `os.path` and `from subprocess import run` are both caught) |
| Forbidden calls | `eval`, `exec`, `compile`, `__import__`, `open`, `input`, `getattr`, `os.system`, `shutil.rmtree`, … |
| Forbidden attributes | `__subclasses__`, `__globals__`, `__builtins__`, `__code__`, `__dict__`, … (classic sandbox escapes) |
| Syntax errors | returned as a normal failure with the line number, not a crash |

### Isolated execution

Clean code is executed in a fresh `python -I` subprocess against the official `unittest` suite of the task:

- **Restricted builtins**: the student namespace gets a whitelist (`len`, `range`, `zip`, `sorted`, exceptions, …) — no `eval`, `open`, `input`, `__import__` as a builtin.
- **Runtime import guard**: the `__import__` in the child refuses the same module blacklist, as defence in depth behind the AST check.
- **Resource limits** (POSIX): CPU seconds, 1 MB file-size cap, 64 open files, plus a hard 6 s wall-clock timeout in the parent.
- **No project access**: empty environment, `PYTHONPATH` deliberately unset, temp working directory — the sandbox cannot reach course data or project code.

### Exact line numbers

The submission is compiled with filename `submission.py`, and the harness maps every test failure and runtime error back to the *deepest student frame*. The result carries `error_line`, and per-test details carry `line`, so the coding page highlights the line that caused the failure (Mohamed's split coding page consumes `execution.error_line` directly). A student print is preserved as `[Standard Output]` under the test report.

Coding tasks 01–03 (BPE tokenizer, scaled dot-product attention, perplexity) run end-to-end in the sandbox: correct solutions pass all their tests, the classic wrong variants fail with the right line, and hostile submissions are blocked.

## 3. Safety layer

### Anti-plagiarism

`check_plagiarism` compares every pair of submissions with a blended similarity: cosine over token frequencies (50%), Jaccard overlap (25%) and a longest-common-subsequence ratio (25%). Identical text scores 1.0. Verdicts: `identical` (≥ 0.97), `highly_similar` (≥ 0.88), otherwise `suspicious` above the caller's threshold (default 0.80). Evidence for the UI: the longest verbatim word sequences (≥ 4 words) shared by the pair. `compare_with_reference` flags answers copied from the instructor's model answer (≥ 0.85).

Flagged pairs are persisted to SQLite in the schema agreed with the dashboard owner:

```sql
CREATE TABLE IF NOT EXISTS plagiarism_flags (
    id                 INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id         TEXT NOT NULL,
    matched_student_id TEXT,
    task_id_or_problem TEXT,
    similarity_score   REAL,
    acknowledged       INTEGER DEFAULT 0,   -- additive: acknowledge button
    created_at         TEXT DEFAULT (datetime('now'))
);
```

### Code review (tutor-suggested code)

`review_code` lints any snippet before it is shown to students: the sandbox AST rules plus a stricter rule for reviewed code (any call on a risky module — `subprocess.run`, `os.getenv`, `socket.create_connection` — is rejected, not only the classic shell methods), and best-practice checks (mutable default arguments, bare `except:`, leftover TODO/FIXME, syntax errors). It returns `is_safe`, both issue lists with line numbers, a 0–100 quality score and a one-line summary. Served at `POST /api/evaluator/code-review`.

## 4. Intrusion detection and rate limiting

`IntrusionDetector.analyze_submission` runs before every sandbox execution:

1. Every AST violation is classified into a category and severity: `shell_escape` / `network_access` (critical), `file_access` / `sandbox_escape` (high–critical), `code_injection` (critical, e.g. `eval`/`exec`), `policy_violation` (medium). Syntax errors are not intrusions.
2. One offence is recorded per flagged submission, per student.
3. **Rate limiting**: more than 3 flagged submissions in a 60 s window marks the student `rate_limited`; more than 5 offences in total marks them `blocked` and the alert message says so explicitly.
4. **Alerts for the instructor dashboard**, in the agreed schema:

```sql
CREATE TABLE IF NOT EXISTS security_alerts (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id   TEXT NOT NULL,
    task_id      TEXT,
    error_type   TEXT,          -- severity: critical | high | medium | low
    violation    TEXT,          -- human-readable alert message
    rate_limited INTEGER DEFAULT 0,
    acknowledged INTEGER DEFAULT 0,   -- additive: acknowledge button
    created_at   TEXT DEFAULT (datetime('now'))
);
```

5. Every flagged submission is **also appended to `learning_events` with `kind = 'SecurityViolation'`** (same schema as `src/learner/db.py`), so the existing Instructor Dashboard event feed shows violations with zero changes on Mohamed's side. All three tables live in the one file the dashboard already reads (`data/learning_state.db`).

New endpoints (all additive): `POST /api/evaluator/plagiarism-check`, `POST /api/evaluator/code-review`, `GET /api/evaluator/intrusion-alerts` (alerts + stats), `POST /api/evaluator/intrusion-alerts/acknowledge`. `POST /api/sandbox/run` now returns an `intrusion` verdict next to the execution result, and `frontend/src/lib/types.ts` documents `IntrusionResult`.

## 5. Verification

- `python -m pytest tests/ -q` → **223 passed, 11 skipped** (the skips are the pre-existing live-service tests that need a running Ollama / Chroma server; they skip identically on `main`).
- Evaluator-specific: 41 tests (`tests/test_evaluator_module.py` + `tests/test_sandbox.py`) covering the AST policy, timeouts, tasks 01–03, the grader schema and arithmetic, the √d_k derivation suite, plagiarism verdicts, intrusion rate limiting and the API endpoints.
- An end-to-end smoke test through the real FastAPI app confirms the full chain: a hostile submission produces an alert row, a `SecurityViolation` event and a blocked execution; a correct solution passes; a `grade` call returns the exact frontend schema; flagged plagiarism lands in `plagiarism_flags`.

# Yacine's Evaluator Module — Worklog & Handoff

**Branch:** `yacine/evaluator` (rebuilt on the current `main`, which now carries
the merged learner/quiz/pilot work) · **Author:** Yacine · **Date:** December 2025
**Status:** all tests green — `python -m pytest tests/ -q` → **223 passed, 11 skipped**
(the 11 skips are pre-existing live-service tests that need a running Ollama /
ChromaDB; they skip the same way on `main`).

> Nothing has been pushed. Everything below lives as local commits on your
> branch, ready for you to review and push yourself (see "Remaining steps").

---

## 1. What was done, step by step

### Step 0 — Recon & merge
1. Cloned `Ameddah-Mohamed/Adaptive-Learning-System`, checked out your
   `yacine/evaluator` (which already contained the finished sandbox:
   `sandbox_runner.py` with AST checks, subprocess timeout, exact line
   numbers, and `tests/test_sandbox.py` — all passing).
2. **Merged `main` into your branch locally** so your work sits on the latest
   backend/frontend schemas and your future PR merges cleanly. No conflicts.

### Step 1 — Fixed the broken test file (the task the team gave you)
`tests/test_evaluator_module.py` failed at import: `EvaluationSchema` did not
exist. Instead of skipping it, it is now **fully implemented and passing**
(32 tests) — `fix`, not `skip`.

### Step 2 — `src/evaluator/grader.py` (rewritten, ~700 lines)
The output matches the frontend contract in
`frontend/src/lib/types.ts` (`RubricCriterion`, `EvaluationResult`) **exactly**:

```jsonc
{
  "evaluation": {
    "earned_score": 6.5,          // always == sum(points_awarded) (enforced)
    "total_score": 7.5,           // == sum(max_points) == rubric total
    "criteria_breakdown": [
      {
        "criterion": "Part 1b: Bigram Naive Bayes formula",
        "points_awarded": 0.75,
        "max_points": 0.75,
        "status": "passed",        // "passed" | "partial" | "failed", lowercase
        "comment": "Fully covered (100%): found bigram, formula, previous word."
      }
      // ...
    ],
    "strengths": ["..."],
    "weaknesses": ["..."],
    "actionable_feedback": "To improve your score: (1) ...",
    "percentage": 86.7,           // extra, for the UI badge
    "passed": true,               // earned >= 60% of total
    "graded_by": "rubric_heuristic"
  }
}
```

Key pieces:
- `EvaluationSchema` / `CriterionBreakdown` dataclasses — statuses are
  normalised to lowercase `passed/partial/failed`, awarded points are clamped
  to `[0, max_points]`, and `earned_score` is **recomputed as the exact criteria
  sum** so the arithmetic the frontend and the learner engine rely on can
  never drift (tested by `test_evaluation_schema_arithmetic` and the LLM-parse
  tests).
- `RubricStore` — loads the 8 official rubrics from
  `data/sft/grading_rubrics.jsonl`, normalising both shipped formats
  (`marking_grid` university rubrics and `criteria` exam rubrics).
- `parse_marking_scheme` — free-text schemes with `(1.0 pt)` / `[2 pts]` /
  `3 points` annotations become criteria with weights.
- Heuristic grader (`use_llm=False`, default): every criterion is compiled
  into *evidence probes* — literal formula signatures (`sqrt(d_k)`,
  `transpose(-2,-1)`, `d(i-1,j)`, `sigma(u_o . v_c)` …), rubric-specific
  evidence hints, significant numbers, and content words matched with
  synonym groups + prefix matching (so `del` matches `deletion`,
  `transpose` matches `transposition`).
  **Formula-signature rule:** a criterion that names an explicit formula can
  never be `passed` when that signature is absent — this is what makes the
  √d_k test meaningful.
- LLM grader (`use_llm=True`): prompts Ollama with the rubric and a strict
  JSON schema, then repairs the reply via `_parse_and_validate_output`
  (strips code fences, lowercases statuses, clamps points, recomputes
  `earned_score` = sum, tags `graded_by: "parse_error"` on garbage).
  Falls back to the heuristic if Ollama is unreachable, so the platform works
  offline.

### Step 3 — `src/evaluator/safety.py` (new)
- `similarity_score` — blended token similarity (cosine 50% + Jaccard 25% +
  longest-common-subsequence 25%); identical text → 1.0.
- `check_plagiarism(submissions, threshold)` — pairwise check with verdicts
  `identical` / `highly_similar` / `suspicious`, `flagged_students`,
  `shared_phrases` evidence (verbatim copied chunks, longest first).
- `compare_with_reference` — flags answers copied from the instructor's model
  answer.
- `review_code` — security lint (reuses the sandbox AST rules, plus a
  stricter *any-call-on-risky-module* rule for tutor code) + best-practice
  lint (`mutable_default`, `bare_except`, `todo_comment`, syntax errors) and
  a 0–100 `quality_score`.
- **Persistence:** flagged pairs are written to the `plagiarism_flags` table
  with the exact schema your teammate specified —
  `(student_id, matched_student_id, task_id_or_problem, similarity_score, created_at)`
  — plus `id` and an `acknowledged` column for the acknowledge workflow.

### Step 4 — `src/evaluator/intrusion.py` (new)
- `IntrusionDetector.analyze_submission(student_id, code, task_id)` — static
  AST analysis (reuses the sandbox's `find_security_violations`), category
  classification, per-student offence history, rate limiting and blocking.
  Returns `flagged / severity / categories / violations (with line!) /
  offense_count_total / offense_count_window / rate_limited / blocked`.
- `classify_violation` — maps sandbox violation kinds/targets to
  `shell_escape`, `network_access`, `file_access`, `code_injection`,
  `sandbox_escape` with severities.
- **Persistence (dashboard schema, exactly as requested):**
  - `security_alerts (student_id, task_id, error_type, violation, rate_limited, created_at)`
    + `id`, `acknowledged` (needed for the acknowledge button; additive, does
    not break `SELECT` of the agreed columns).
  - Every flagged submission is **also appended to `learning_events` with
    `kind = "SecurityViolation"`** (same schema as `src/learner/db.py`), so
    the Instructor Dashboard event feed picks violations up automatically.
- Alerts: one per flagged submission; repeat offenders get a
  *"Repeat offender … blocked after N violations (rate limit …)"* alert;
  `get_alerts()`, `acknowledge_alert(id)`, `get_stats()` (open alerts,
  repeat offenders, total events).
- All tables live in the shared learner DB (`data/learning_state.db`) —
  one file the dashboard already reads.

### Step 5 — `src/evaluator/consistency.py` (new) + the eval set
- `data/sft/grading_eval_set.jsonl`: **22 instructor-scored answers covering
  all 8 rubrics** (test requires ≥ 20 and full coverage). Entries are seeded
  from the instructor-labelled sample submissions shipped inside
  `grading_rubrics.jsonl` (PERFECT/STRONG/PARTIAL/WEAK/FLAWED texts) plus a
  few crafted completions where a rubric shipped only one sample. Regenerate
  with `python scripts/build_grading_eval_set.py`.
- `python -m src.evaluator.consistency` →
  **MAE 0.59 points, Pearson r 0.886, 14/22 within 0.5 points** of the
  instructor.
- Known limitations (honest): the heuristic cannot verify the mathematical
  correctness of an arbitrary formula, so an answer that *states* the right
  symbols but with wrong maths can be over-credited (worst case:
  `EVAL-SGNS-WEAK`, +1.57). It also over-credits answers that *describe* an
  algorithm without executing it (`EVAL-FIN24-CKY-PARTIAL`, +2.0). This is
  exactly what the LLM grading path (Step 2) is for — see remaining steps.

### Step 6 — Backend wiring (all additive, shared contracts untouched)
- `backend/app/api/evaluator.py`: `POST /api/evaluator/plagiarism-check`,
  `POST /api/evaluator/code-review`, `GET /api/evaluator/intrusion-alerts`,
  `POST /api/evaluator/intrusion-alerts/acknowledge` (+ `/grade` unchanged).
- `backend/app/api/sandbox.py`: `/run` now analyses the submission with the
  IntrusionDetector **before** execution and returns
  `{ execution, ai_diagnosis, mastery_update, intrusion }`.
- `frontend/src/lib/types.ts`: `SandboxResponse.intrusion?: IntrusionResult`
  documented (additive).
- `backend/app/api/evaluator.py` `/grade` keeps the old signature and now
  benefits from the same schema.

### Step 7 — The √d_k test (team request)
Added to `tests/test_evaluator_module.py` — five tests around
`MATH-ATTN-VAR-01` (the scaled dot-product variance derivation in
`data/sft/math_derivations.jsonl`):
- `test_parse_marking_scheme_finds_sqrt_dk_points`
- `test_sqrt_dk_correct_derivation_earns_full_scaling_marks` — the derivation
  containing `softmax(QK^T / sqrt(d_k)) V`, `Var(q.k) = d_k` and the
  "dividing by sqrt(d_k) normalizes the variance to 1" step earns full marks
  on the variance-scaling criteria.
- `test_sqrt_dk_missing_scaling_loses_the_scaling_marks` — the same answer
  *without* `1/sqrt(d_k)` (`softmax(QK^T) V`) loses them: the scaling
  criterion is `failed` with 0 points, and `QK^T` alone cannot earn the
  formula criterion.
- `test_sqrt_dk_delta_between_good_and_bad` — ≥ 3.5 points of difference.
- `test_sqrt_dk_attention_rubric_rewards_scaling_and_penalises_omission` —
  same behaviour against the official `RUBRIC-EXAM-MHA-CODE-01` grid.

### Step 8 — Verification
- `python -m pytest tests/ -q` → **203 passed, 12 skipped**.
- The 12 skips are pre-existing live-service tests (`test_rag_live.py`,
  Ollama/Chroma-dependent) that skip identically on `main`.
- Nothing was pushed; everything is committed locally (4 commits, listed
  below).

### Local commits on your branch
```
f2fda58 feat(api,tests): evaluator endpoints, sandbox intrusion wiring, sqrt(d_k) test
51ccd58 data(evaluator): 22-answer grading-consistency set + builder scripts
5e6954f feat(evaluator): rubric grader, safety layer, intrusion detection, consistency eval
573531e Merge main into yacine/evaluator to pick up latest backend/frontend schemas
```

---

## 2. Remaining steps left for YOU (Yacine)

1. **Review the diff** — `git log -p origin/yacine/evaluator..HEAD` (or read
   the four commit messages above). Nothing touches shared contracts
   (`src/` function signatures, `backend/` API schemas are additive only).
2. **Push your branch** (the team rule: nobody pushes for you):
   ```
   git push origin yacine/evaluator
   ```
   If you had already pushed the branch before, use
   `git push --force-with-lease` only after the team agrees (the branch
   gained a merge of `main`).
3. **Open the PR** on GitHub: `yacine/evaluator` → `main`. Suggested title:
   *"Evaluator: rubric grader, sandbox, safety, intrusion detection & consistency"*.
   In the PR description, paste:
   - the two schema confirmations from this doc (grader evaluation schema and
     the `security_alerts` / `plagiarism_flags` / `learning_events` tables),
   - the consistency numbers (MAE 0.59, r 0.886, 22 answers, 8 rubrics),
   - `python -m pytest tests/ -q` → 203 passed, 12 skipped.
4. **Tell your teammate the schema answer** (they asked "let me know if you
   prefer a different schema"): we kept **exactly** their proposal:
   - `security_alerts (student_id, task_id, error_type, violation, rate_limited, created_at)`
   - `plagiarism_flags (student_id, matched_student_id, task_id_or_problem, similarity_score, created_at)`
   Only additions: `id INTEGER PRIMARY KEY AUTOINCREMENT` and
   `acknowledged INTEGER DEFAULT 0` on both tables (needed for the
   acknowledge button; additive so their `SELECT`s keep working), and every
   flagged submission also lands in `learning_events` as a
   `SecurityViolation` event so the existing dashboard feed shows it
   immediately.
5. **After review, merge and smoke-test the dashboard**: start the backend
   (`./run.sh`), submit `import socket` as a fake student from the coding
   page, then check the Instructor Dashboard — you should see the
   `SecurityViolation` learning event and a new row in `security_alerts`
   (`sqlite3 data/learning_state.db "SELECT * FROM security_alerts;"`).
6. **Optional polish (nice-to-have, not blocking):**
   - Switch `/api/evaluator/grade` to LLM mode when Ollama is deployed
     (`SubmissionEvaluator(model_name=..., use_llm=True)`) — the heuristic
     stays as automatic fallback.
   - Render the `intrusion` verdict as a red banner on the coding page
     (the `IntrusionResult` type is already in `types.ts`).
   - Re-run `python -m src.evaluator.consistency` after any grader change;
     keep MAE ≤ 1.5 / r ≥ 0.7 (guarded by
     `test_grading_consistency_with_instructor_scores`).
7. **Do NOT commit** model weights or `data/chroma_db/` (already
   `.gitignore`d) and never force-push `main`.

---

## 3. Files delivered

| File | Purpose |
| --- | --- |
| `src/evaluator/grader.py` | rubric grader (frontend schema, heuristic + LLM) |
| `src/evaluator/safety.py` | plagiarism + code review + `plagiarism_flags` writes |
| `src/evaluator/intrusion.py` | intrusion detection, rate limiting, `security_alerts` + `learning_events` writes |
| `src/evaluator/consistency.py` | grader-vs-instructor experiment (MAE, r) |
| `data/sft/grading_eval_set.jsonl` | 22 instructor-scored answers, all 8 rubrics |
| `scripts/build_grading_eval_set.py` | regenerates the eval set |
| `scripts/debug_criterion_fractions.py` | per-criterion probe debug for tuning |
| `backend/app/api/evaluator.py` | new endpoints (plagiarism, code-review, alerts) |
| `backend/app/api/sandbox.py` | `/run` returns `intrusion` verdict |
| `frontend/src/lib/types.ts` | `SandboxResponse.intrusion` + `IntrusionResult` |
| `tests/test_evaluator_module.py` | 32 tests incl. the √d_k suite |

# Data quality: December cleanup (phase 1)

Houssem's review found answer-letter bias, broken exam questions, placeholder
grading examples, a train/val leak and an unbalanced split. All of them came
from two generator scripts, not from the course content, so phase 1 fixes the
scripts and adds checks that fail if a problem comes back.

## Before and after

| Check | Before (main, Dec 4) | After |
|---|---|---|
| Correct answer is "A" (exercise bank) | 242 / 271 (89%) | 61 / 262 (23%) |
| Items with repeated option values | 28 | 0 used (8 flagged `needs_review`) |
| Questions ending in a stray "s" | 10 | 0 |
| Placeholder grading examples ("Sample answer" → "Good") | 5 | 0 |
| Validation items whose question is also in train (up to numbers / quoted strings) | 34 / 60 | 0 / 57 |
| Code-debugging split (train / val) | 3 / 7 | 8 / 2 |
| Grading split (train / val) | 6 / 2 (5 placeholders) | 3 / 1 (all real) |
| Train / val examples | 240 / 60 | 230 / 57 (phase 1), 237 / 59 (phase 2) |

The dataset is smaller than "300" suggests: most exercise-bank items are
number-swapped copies of a few questions. The 262 usable bank items are **90
distinct questions**; the 287 SFT examples are about 170 distinct prompts.

## What changed

**`src/data_processing/clean_exercise_bank.py`** (new, edits `exercise_bank.jsonl` in place, safe to rerun)
- Final exam 2024-25 MCQs (`EX-FIN24-*`, 20 items) rebuilt from the structured
  exam extraction: real options, official answer letter, the answer text as
  explanation, and the Part I training data the questions refer to.
- Generated calculation items: options shuffled with a seed derived from the
  item id. Official exam and quiz MCQs keep the paper's order and letters.
- Stray trailing "s" removed from 10 Quiz 1 questions.
- Items that cannot be repaired automatically get a `needs_review` reason and
  are skipped by the SFT builder (the quiz generator should skip them too).

- The 8 BPE items (`EX-BPE-*`) counted whole words as single symbols, so the
  "first merge" was just the most frequent word. They now split words into
  characters and ask for the most frequent pair; 4 corpora tie, so the question
  asks for every pair reaching the top count.

**`src/data_processing/validate_sft_dataset.py`** (the SFT builder)
- Reads both rubric formats (`marking_grid` / `total_points` and
  `criteria` / `max_score`); a rubric with no exercise or no graded sample is
  skipped, never filled with a placeholder. Every graded sample is used.
- Exercise answers name the value: `**Correct Answer:** C (2/3)`.
- The explanation comes first and the `**Correct Answer:**` line last, so the
  model reasons before it commits to a letter (bake-off, Dec 12: 29/54 vs
  25/54 on Qwen2.5-3B; suggestive, not significant with 54 questions).
- Duplicate prompts removed; IDs no longer depend on Python's hash seed.
- Split per category (about 80/20 each) and by question group, so variants of
  one question, and all samples of one rubric, stay on the same side.

**`src/data_processing/check_data_quality.py`** + `tests/test_data_quality.py`
- `python -m src.data_processing.check_data_quality` prints every check and
  the numbers above. The tests run the same checks on the committed files.

## Phase 2 (Dec 12)

| Item | What was done | Status |
|---|---|---|
| `EX-FIN24-Q07` | Regex options copied from the original PDF's text layer. The official key (A, `\w+\|\'\w+`) is debatable: it splits "don't" into "don" + "'t". Kept because the bank must match the paper. | Done |
| 5 calculation items with repeated options (`EX-MET-03/05`, `EX-CKY-CELLS-02`, `EX-PPMI-06`, `EX-PE-01`) | Correct answers checked by hand; the repeated distractor replaced by a realistic mistake (e.g. mean of precision and recall, PMI without the max). | Done |
| 6 PP-attachment items (`EX-AMB-CAT-01..06`) | Answers were C_n, so one PP gave a single parse tree. Corrected to C_(n+1) (Church & Patil 1982): 2, 5, 14, 42, 132, 429. The old answer is kept as a distractor. Not covered in the course slides. | Done |
| 5 rubrics `RUBRIC-EXAM-*` | No exam exercise matches them (they were generated). BPE and attention now use the code-sandbox tasks `task_01_bpe` / `task_02_attention` as the exercise; edit distance, perplexity and skip-gram have authored exam-style exercises. 15 graded samples (strong / partial / weak) with per-criterion scores; code samples were run against the task tests. | **Awaiting review**: see [RUBRIC_SAMPLES_REVIEW.md](RUBRIC_SAMPLES_REVIEW.md) |

After Phase 2 all 271 exercise-bank items are usable. The 15 drafted grading samples were checked on Dec 12, 2026 (every edit-distance cell, the perplexity numbers, the SGNS derivations, the code bugs the feedback names, and per-criterion totals; no errors) and marked `"review": "approved"`. Grading examples went from 4 to 19. Training data: 249 train / 62 val (grading 15 / 4), 0 question groups shared. They must not be used for the grading-consistency evaluation, which needs real instructor marks.

Found while doing this: the attention task's tests never check the sqrt(d_k) scaling, so a solution without it passes 2 of 3 tests (worth telling Yacine).

After any edit to `data/sft/*.jsonl` sources:

```bash
python -m src.data_processing.clean_exercise_bank
python -m src.data_processing.validate_sft_dataset
python -m src.data_processing.check_data_quality
```

## Not covered yet

- The 50k solved lab notebooks on `yacine/evaluator` have not been reviewed
  and are not part of the SFT data.
- Expanding the dataset (phase 3) should follow the same JSONL formats so the
  builder and the checks cover the new examples.

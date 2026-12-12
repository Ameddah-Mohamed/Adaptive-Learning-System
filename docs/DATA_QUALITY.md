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
| Train / val examples | 240 / 60 | 230 / 57 |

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

**`src/data_processing/validate_sft_dataset.py`** (the SFT builder)
- Reads both rubric formats (`marking_grid` / `total_points` and
  `criteria` / `max_score`); a rubric with no exercise or no graded sample is
  skipped, never filled with a placeholder. Every graded sample is used.
- Exercise answers name the value: `**Correct Answer:** C (2/3)`.
- Duplicate prompts removed; IDs no longer depend on Python's hash seed.
- Split per category (about 80/20 each) and by question group, so variants of
  one question, and all samples of one rubric, stay on the same side.

**`src/data_processing/check_data_quality.py`** + `tests/test_data_quality.py`
- `python -m src.data_processing.check_data_quality` prints every check and
  the numbers above. The tests run the same checks on the committed files.

## Needs a person (phase 2)

| Item | What is needed | Suggested owner |
|---|---|---|
| 5 rubrics `RUBRIC-EXAM-*` (edit distance, perplexity, MHA code, BPE, SGNS) | The exercise text from the exams and 2-3 graded sample answers each (strong / partial / weak). The builder picks them up automatically. | Yacine, with Malak |
| `EX-FIN24-Q07` | Regex options garbled by the PDF; copy them from the original exam PDF. | anyone with the PDF |
| 8 calculation items with repeated options (`EX-MET-03/05`, `EX-CKY-CELLS-02`, `EX-PPMI-06`, `EX-PE-01`, `EX-AMB-CAT-01/02/03`) | Replace the duplicated distractors with distinct wrong values, then delete `needs_review`. | anyone |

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

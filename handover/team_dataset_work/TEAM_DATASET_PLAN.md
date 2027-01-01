# Plan for improving the SFT dataset (V3.1 to V3.2)

Updated 2026-12-26. See [the current team assignments](TEAM_UPDATE.md) and [feedback integration plan](INTEGRATION.md). For the dataset lead and the four contributors Amani, Malak, Mohammed and Yacine. The handbook for contributors is `NLP_Dataset_Team_Assignments.pdf`.

## 1. Goal

Prepare reviewed corrections and extensions for V3.1, so that a later V3.2 covers what the project asks of the tutor. V3.1 stays frozen. V3.2 is **not** decided here: its composition waits for the investigation of the fine-tuning results.

## 2. What the audit found

Counts over all 2,005 rows, made by `tools/audit_v31.py`. Details per row: `audit/v31_row_decisions.csv`.

| finding | number |
|---|---|
| rows with a recorded human review | 0 (1,258 checked by programs, 124 by an AI, 623 not reviewed) |
| dialogues with more than one turn | 0 |
| worked solutions with a step defect | 313 of 803 |
| computed steps with three or more operations | 281 of 1,061 |
| code output answers that give the output first | 108 of 108 |
| programs of output questions and code reviews that give the recorded output when run again | 127 of 127 (61 with PyTorch) |
| gradings between 35 % and 100 % of the points | 16 of 141 |
| feedback answers with the same opening sentence | 84 of 163 |
| levels: beginner / intermediate / advanced | 209 / 1,544 / 252 |
| learning objectives below the chosen floor | 30 of 94 |
| debugging and review rows whose objective looks wrong or superfluous (proposals) | 24 of 67 |
| multiple-choice rows with two identical correct options | 3 of 451 |
| false equalities found by the checker (1 % tolerance) | 0 |

**Labels.** `audit/v31_metadata_corrections.csv` holds 24 *proposed* corrections, found by an AI that read titles and code. None is in force. A line counts only when the dataset lead has written a name into `confirmed_by`; until then all worklists and figures use the labels of V3.1.

**Quarantine.** `audit/v31_quarantine.csv` holds four defective rows: the three questions with identical options, and one answer with an internal note. They are used for nothing and do not count as coverage. A row is released only when one person has corrected it and another one has solved it independently and signed. The tools refuse anything less, and `validate.py --export` lists the rows that no training set may take from V3.1.

The step defects are found by rules. The rules see only formulas between `$` signs, so the counts are close, not exact.

## 3. What is established, and what is not

**Established.** The counts above. The models fine-tuned on V3.1 answer fewer held-out questions correctly than the unchanged models, with the same decoding settings.

**Provisional.** For one of the two models, first results suggest that single computations still work and that errors arise when it writes a whole solution. Part of that experiment could not be read, the overall result is open, and the second model is not finished.

**Not established.** That V3.1 is the cause, that skipped steps are the cause, or that this work will bring the accuracy back. Training settings, answer length and format are other candidates. The plan is built so that this can be tested later (section 8).

## 4. Strategy

| group | V3.1 rows | what happens |
|---|---|---|
| keep | 854 | nothing |
| keep, human review still missing | 506 | nothing now; a review can follow |
| correct by family | 414 | people write model answers for one or two rows per family; the other rows follow under the conditions of section 5 |
| correct by hand | 19 | every review of correct code |
| correct by hand, if selected | 72 | replies to wrong beliefs; 26 selected, two for each chapter from 2 to 14 |
| candidates for exclusion | 97 | the dataset lead decides row by row in `audit/exclusion_candidates.csv` |
| topic outside the slides | 43 | the dataset lead decides: keep, relabel or exclude |
| **total** | **2,005** | |

The model answers cover 433 rows: 189 by Mohammed, 117 by Amani, 127 by Yacine (108 output questions and the 19 reviews).

Three rules follow. Nothing is deleted from V3.1. Every correction names the V3.1 row it replaces and the checksum of the old answer. Corrections, extensions and exclusions stay in separate files.

## 5. Targets and reasons

| target | number | reason |
|---|---|---|
| model corrections of solutions | 98 | 58 families need repair. One row shows how; a second one, where the family is large enough, shows another layout |
| trace-first corrections | 27 | one per type of program |
| reviews of correct code | 19 | all of them; they share one opening sentence |
| replies to beliefs | 26 | two per chapter from 2 to 14. The remaining 46 follow only if these prove useful |
| concept rows | 58 new, 59 decisions | fills each objective to a floor: 8 rows for the 60 core objectives, 6 for the others, at least 4 of them conceptual |
| tutoring dialogues | 52 | 13 chapters times 4 student situations. Enough to cover each situation in each chapter, small enough to be written with care |
| multi-step exercises and derivations | 46 | from raw data to a decision. Most of these objectives have no such exercise in V3.1 |
| implementations | 14 | 13 of the 14 objectives have none |
| debugging tasks | 10 | 6 of the 10 objectives have none |
| gradings with partial credit | 26 | 13 topics times 2 score bands; raises the thin middle range from 16 to about 42 rows |

The floors (8, 6 and 4) are a judgement, not a measured optimum. The original 206 extensions plus 12 intermediate feedback and grading slots give 218 extensions.

**The [paired pilot](FEEDBACK_PILOT.md) supplements the initial 206 rows.** They close the gaps that the audit can see. Whether more follow, and of which kind, is decided after the pilot and the investigation. No target size for V3.2 has been set.

**The proposed labels and the assignments.** If all 24 proposals were confirmed, 30 objectives would still lie below the floor, but 9.7 would need 3 new concept rows, not 5. All other needs would stay the same, also without the 97 exclusion candidates (`audit/coverage_change.csv`). So the approved assignments cover every gap in either case.

**From model corrections to their families.** 98 solutions stand for 306 rows, and 27 traces for 108. The other 208 and 81 rows change only if all of this holds:

1. the model correction was accepted by its reviewer;
2. an independent program recomputes the result from the question, and the new answer states exactly that result. This works for 299 of the 306 rows; 5 exam questions and 2 defective questions are corrected by hand only;
3. no false equality, no skipped step, no result straight after a formula, and the layout is the one the question asks for. 88 of the 208 rows ask for a layout that their model correction does not show, so they need their own rule or are written by hand;
4. **a named person reads every single row**, recomputes the result and signs exactly that text. This person never wrote the model correction. One unread row stops the whole package;
5. the row is not in quarantine.

Rows that fail keep their V3.1 answer or are corrected by hand. The 289 readings (208 rows at 5 minutes, 81 at 4, about 23 hours) are shared out in `assignments/readings.csv`: Mohammed reads Amani's 80 rows, Yacine 88 and Amani 40 of Mohammed's, Mohammed 33 and Amani 48 of Yacine's. Whole families stay with one reader.

## 6. Coverage of the project requirements

| requirement | V3.1 today | added here | who |
|---|---|---|---|
| tutoring over several turns | 0 rows | 52 dialogues | Amani, Malak |
| adaptive explanations | 209 beginner rows; no change of level inside a conversation | 26 replies to beliefs, 58 concept rows at three levels, 13 dialogues with a changed question or level | all but Yacine |
| grading | 141 rows, few in the middle | 26 partial-credit submissions plus 6 paired grading submissions | Yacine and Malak |
| feedback | 163 rows with a length shortcut | 6 paired attempts | Malak |
| code implementation | 28 rows | 14 implementations, 10 debugging tasks, 46 corrected code answers | Yacine |
| mathematical reasoning | 803 solutions, 313 with a step defect | 98 model corrections, 46 new exercises | Mohammed, Amani, Yacine |
| answers from course material | 103 rows | 8 rows with passages in our own words | Malak |

## 7. Workload and organisation

<!-- table distribution -->
| member | corrections | new rows | decisions | reviews (of whom) | follow-up readings | writing (h) | reviewing (h) | reading (h) | total (h) |
|---|---|---|---|---|---|---|---|---|---|
| Mohammed | 61 | 40 | – | 105 (Amani), 14 (Yacine) | 113 | 24.1 | 11.1 | 8.9 | **44.1** |
| Amani | 63 | 42 | – | 101 (Mohammed), 12 (Yacine), 12 (Malak) | 88 | 27.0 | 11.3 | 6.5 | **44.9** |
| Yacine | 46 | 57 | – | 67 (Malak) | 88 | 26.9 | 6.2 | 7.3 | **40.4** |
| Malak | 0 | 79 | 59 | – | 0 | 29.0 | 0.0 | 0.0 | **29.0** |
| Lead | 0 | 0 | – | 77 (Yacine) | 0 | 0.0 | 7.5 | 0.0 | **7.5** |
| **Together** | 170 | 218 | 59 | 388 | 289 | 107.0 | 36.1 | 22.7 | **165.9** |
<!-- end -->

The minutes per row are assumptions (`tools/build_assignments.py`). Wave 1 is a pilot of five slots per person that measures them. Wave 2 is the main work. Wave 3 comprises 42 new exercises. The investigation informed the writing guidance. Only Amani’s 15 are open for drafting. New exercises stay separate from the experiment comparing solutions to unchanged questions. `assignments/release.json` lists shared waves under `waves` and additional waves by contributor under `member_waves`. A slot on `hold` stays closed in either case. It also closes five correction slots whose questions come from past exams or quizzes, until the dataset lead opens them. Deadlines are set after the pilot.

Every new or corrected row is solved a second time by another person: See the slot assignments in `assignments/reviews.csv` and [current schedule](TEAM_UPDATE.md). The tools check arithmetic, code, format and repetition. Neither replaces the other.

Work of the dataset lead that is not in the table: decisions on 140 exclusion candidates and off-slide rows, carrying model answers over to the families (88 of the 289 rows need their own layout rule or handwork), comparison with the held-out questions, and merging.

## 8. How the effect can be measured later

`validate.py --export` writes corrections, extensions, accepted candidates and proposed exclusions as separate files. This allows training runs that differ in one thing only:

1. V3.1 as it is
2. V3.1 with corrections
3. V3.1 with corrections and extensions
4. the third set without the excluded rows

With one training run per set, differences between runs can also be chance, so repeated runs are needed for a firm statement. The present training program accepts one question and one answer per row; dialogues need a change there first.

## 9. Limits

- The rules that found the defects can miss some and can flag correct rows. The author of a correction decides.
- The label check covered the 67 debugging and code review rows and the rows on the worklists. Wrong labels among the other rows are possible.
- The model corrections are not written yet. Until then, nobody can say that a certain family is safe; the conditions of section 5 decide row by row.
- One reviewer per row finds many errors, not all.
- The validator cannot judge meaning, and it does not know whether a review was really independent.
- Contributors may have seen exams of past years. They must not reproduce them.
- The files in `SAMPLE_TEMPLATES/` were first written by an AI. Each file says whether a person has checked it (`verification.status`). The original pilot target was `0 templates still open`. Malak’s pilot proceeded with unsigned templates. Use the written requirements and treat unsigned samples as drafts until a person checks them.
- V3.1 is not on this branch. The members receive it complete and unchanged (2,005 training rows) in a private ZIP. It holds passages of the lecture slides and questions of past exams and quizzes of the course; their rights remain with their authors. No question that is kept for testing the models is on this branch or in the ZIP.

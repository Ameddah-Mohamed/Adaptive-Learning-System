# Quality requirements

A row counts when three things are true: the validator reports no error, the author has checked it, and **another person** has solved it independently and accepted it.

## What the author checks

Read [the current team update](TEAM_UPDATE.md). Check whether length or repeated phrases could reveal a verdict. Credit equivalent reasoning equally across concise and detailed submissions. Name the specific valid step or error in the opening feedback.

**Every row**

- [ ] The question can be answered from what it says. It has one correct answer.
- [ ] I solved it again without looking at my answer, and got the same result.
- [ ] Every statement agrees with the slide pages I named. Where slides and textbook differ, I followed the slides.
- [ ] The answer fits the level of the student who asks. It explains; it does not only announce. It is as long as this question needs, not longer.
- [ ] The wording is my own. I did not copy slides, books, websites or exam questions.
- [ ] It does not repeat a row of V3.1 with other numbers or other words.
- [ ] It holds no name, e-mail address or other personal detail.

**Concepts and grounded answers**

- [ ] The explanation addresses the actual question at the requested level. Examples clarify the idea. I left out unrelated derivations and filler.
- [ ] Citations support the claims. I distinguish possible applications from statements in the passages and identify missing evidence.

**Mathematics**

- [ ] I identify the method or formula, explain why its assumptions fit, and substitute the given values.
- [ ] The intermediate results lead to a clearly stated final answer. Where useful, I check units, bounds, sums or a reverse substitution.

- [ ] Every operation is visible, with at most two between written values.
- [ ] I recomputed every value with a calculator or a small program.
- [ ] I calculated with unrounded values. The rounded values that I show have enough digits to reach the same final result, and `\approx` marks them.
- [ ] Tables (edit distance, CKY, counts) are shown in full if the method needs them.

**Tutoring dialogues**

- [ ] I preserve the relevant context, explain what changed and redo affected steps. I address the student’s specific misunderstanding.
- [ ] The tutor reacts to what this student wrote. The answer would not fit another mistake.
- [ ] The result does not appear before the last answer (`stuck`, `wrong_method`).
- [ ] Each hint gives a little more than the one before.
- [ ] A later answer needs an earlier turn. Without it, the dialogue is only two separate questions.

**Code**

- [ ] For output prediction I trace relevant variable values, loop iterations, tensor shapes or intermediate computations before revealing stdout.
- [ ] I ran the program. The output is copied, not predicted.
- [ ] The buggy version really fails, for the reason I explain.
- [ ] The program needs no file, no network and no more than a few seconds. It sets a random seed.

**Grading**

- [ ] I refer to the student’s actual steps, credit sound reasoning and show how to correct the first error.
- [ ] The points of all criteria add up to the score.
- [ ] Each lost point has a comment that says where the error is and what would be right.
- [ ] Correct work that follows from an earlier error is not punished twice.

## What the reviewer does

1. Open the text of the row in `shown/` and read only the question. **Solve it yourself**, with unrounded values, and write your result in `independent_answer` of your review sheet. A difference in the last digit can come from rounding; find out which value is right.
2. Then read the answer, line by line. Recompute the values. Run the program, after reading it.
   Apply the author checks above to the explanation too. Request a fix for a missing method, unsupported leap, output without a trace or feedback that ignores the student’s work, even when the result matches.
3. Open the slide pages that are named.
4. Decide: `accept`, `fix` (say what must change) or `reject` (say why it cannot be saved).

| check in the review sheet | true means |
|---|---|
| `answer_recomputed` | my own result agrees with the answer |
| `every_step_followed` | I could follow each step without guessing |
| `question_is_unambiguous` | only one reading, only one correct answer |
| `facts_match_cited_pages` | I opened the pages, and they support the text |
| `level_and_tone_fit_a_student` | a student of that level would understand it |
| `judged_by_me_not_by_an_ai` | the judgement is mine |

If the author changes a row after your review, the review no longer counts, and the tool asks you for a new one.

## Follow-up readings

From wave 2 on, the dataset lead rewrites the rows of a family after its accepted model correction. **Each of these 289 rows is read by a person who did not write the model.**

1. After `git pull`, `pack.py readings <your-name>` writes questions and new answers into `shown/`. Fill in the table in `contributions/<you>/readings/` and hand it in like your rows.
2. Read the question. Solve it yourself and write your values in `recomputed_result`, in the order of the last line of the answer. For a program, write the output.
3. Read the answer line by line. Put `yes` or `no` into `steps_followed`, `fits_this_question` (no number or word left over from the model) and `level_fits_a_student`. Explain a remark of the program in `remarks_explained`.
4. Write `accept` or `reject`, the date, and for `reject` a reason in `notes`.

Look for right numbers with a misleading explanation: no program finds those. One unread row stops the package.

## Questions in quarantine

A V3.1 row with a defect in its question or answer is put into quarantine (`audit/v31_quarantine.csv`, four rows at present). It is used for nothing until one person has corrected it **and another person** has solved the new version independently and signed.

## Use of AI tools

You may use an AI tool to propose wording or a first draft of a **new** row. Do not paste V3.1 rows or slides into an online tool. Then set `provenance.method` to `ai_draft_human_edited` and name the tool. You may **not** use one to solve the review, to decide whether a row is right, or to tick a check. AI output is often fluent and wrong, and models that learn from it repeat its errors.

## When a row is rejected

- a wrong result, or a false statement
- a question with two possible answers
- text copied from slides, books, exams or websites
- an old row with new numbers
- an explanation that would fit any question ("Apply the formula and simplify")
- a review done by the author, or by an AI tool

## What the tools can and cannot see

The validator finds false equalities, skipped steps, repeated questions, wrong letters, wrong sums of points and wrong outputs. It reads only formulas between `$` signs and does not understand meaning. **No error does not mean the row is right.** That is why a second person solves every row.

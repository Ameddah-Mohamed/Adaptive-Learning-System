# Pilot study: protocol and materials

Owner: Amani. Due Dec 20, 2026.

Team plan: *"Pilot trial with 5–10 classmates: quiz before and after using the app, plus a short
feedback form on explanation helpfulness"*. The plan's evaluation line also lists a retention pilot,
which is covered by an optional follow-up quiz a few days later.

## Questions

1. Do students score higher on a quiz after a short session with the app than before it? (learning gain)
2. Do they keep it a few days later? (retention, optional)
3. Do they find the explanations and the tutor helpful? (feedback form)

## Design

| | |
|---|---|
| Participants | 5–10 classmates, each with an anonymous code P01, P02, … (no names in any file) |
| Chapters | 2 Edit distance & Zipf, 3 Language modeling, 6 Vector semantics, 9 Transformer |
| Quiz | 8 multiple-choice questions, 2 per chapter, plus "I don't know"; about 10 minutes, calculator allowed |
| Forms | A, B and C ask **the same 8 skills in the same order with different numbers** (number-swapped variants from the verified bank) |
| Order | Odd codes: A before, B after. Even codes: B before, A after. Everyone: C at the follow-up. This cancels out any difference in difficulty between A and B. |
| Practice | The app's practice quizzes never serve the 24 form questions (holdout), but serve other variants of the same skills |
| Feedback | 6 statements rated 1–5, which parts were used, 3 open questions |

Every form question was read by hand and its answer recomputed. Items left out, with reasons,
are listed in `SKIP` in `src/pilot/build_forms.py`:

- all BPE items: the "corpus" treats whole words as symbols, so it doesn't test BPE
- positional-encoding variants where 2i = 0, which reduce to sin(pos)
- the PPMI variant whose answer is 0
- edit-distance variants with substitution cost 1 (the course uses 2)
- the intention/execution example, which is on the slides

Correct options in the bank often carried a note such as "(4.20M)" that wrong options lacked. The
forms drop these notes.

## Materials (data/pilot/, built by `python -m src.pilot.build_forms`)

| File | Use |
|---|---|
| `google_forms.gs` | Paste into script.google.com and run `createPilotForms`: creates quiz forms A, B, C (self-grading) and the feedback form, and logs their links |
| `participants.csv` | Who takes which form when |
| `form_A.md`, `form_B.md`, `form_C.md`, `feedback_form.md` | Paper versions, if a session runs offline |
| `answer_key.md` | Answers, item ids and explanations; **do not share** |
| `holdout_ids.json` | The 24 form items, kept out of the app's practice |
| `forms.json` | Everything above in one file; the analysis reads it |

Rebuilding with the same seed and the same bank gives the same forms. Don't rebuild once the
first participant has started.

**Keep `data/pilot/` out of git until the follow-up quizzes are done.** The repo is public and
participants are classmates. The folder is listed in this clone's `.git/info/exclude`. Back it up
(for example to your Drive) and commit it with `git add -f data/pilot` after the pilot.

## Before the first session

- [ ] Fix or hide the BPE items in `data/sft/exercise_bank.jsonl`: chapter 2's practice topic in the app is "Byte-Pair Encoding (BPE) & Edit Distance", so participants would practise on them.
- [ ] Ask Mohamed whether the quiz page can send answers to `/quiz/submit` with a student id. Without it, mastery does not update, so the app adapts only within one page visit.
- [ ] Run the Apps Script and take each form once yourself as a test participant (then delete that response).
- [ ] Start the app with the holdout and check that a practice quiz on chapter 9 works:
      `QUIZ_HOLDOUT_FILE="$PWD/data/pilot/holdout_ids.json" ./run.sh`
- [ ] Recruit 5–10 classmates; give each a code from `participants.csv` in order. Keep the
      code-to-name list on paper or offline, never in the repo.

## Session script (about 45 minutes per participant or small group)

1. **Intro (3 min).** Say: "We are testing our NLP course app, not you. It's anonymous, voluntary,
   and doesn't affect any grade. You can stop at any time." Hand out the code.
2. **Quiz before (10 min).** The form from `pre_form` in participants.csv. No notes, app or AI
   tools; a calculator is fine. Ask them to choose "I don't know" rather than guess.
3. **Use the app (20–25 min).** Ask them to study the four chapters (Edit distance, Language
   modeling, Vector semantics, Transformer) using the tutor chat and practice quizzes, as they
   would before an exam. Don't help with content. Note roughly how long they spent and which parts
   they used.
4. **Quiz after (10 min).** The form from `post_form`, same rules.
5. **Feedback form (5 min).**
6. **Optional follow-up, 3–4 days later (10 min).** Form C, sent as a link. No studying beforehand.

## Analysis

Download each Google Form's responses as CSV (Responses → Link to Sheets → File → Download →
CSV), put them in one folder outside the repo, and run:

```bash
python -m src.pilot.analyze ~/pilot_responses/*.csv      # writes reports/pilot_results.md and .json
```

Paper sessions: type the ticked letters into a sheet with the columns `code, form, confidence,
Q1 … Q8` (blank, E or ? = "I don't know") and pass it in the same way.

The report gives:
- each participant's before / after / follow-up score and gain
- the class mean change, normalized gain ⟨g⟩ and effect size d_z, with an exact paired sign-flip test
- the share correct per chapter
- the mean per form, to check A and B are equally hard
- the "I don't know" rate and the self-rated confidence
- the feedback ratings, with the open answers listed
- any responses it skipped, and why

## Limitations to state in the report

- No control group: some gain comes from taking a similar quiz twice. Number-swapped forms and
  counterbalancing reduce this but don't remove it.
- 5–10 participants show direction and rough size, not proof.
- One 20–25 minute session; classmates who know the course already may score near the top.
- The forms test calculation skills from four chapters. They don't cover conceptual questions or
  the tutor's open-ended answers; the feedback form covers those.

## Timeline

| Date | Step |
|---|---|
| Dec 13 | Checklist above; recruit at the Sunday check-in |
| Dec 14–16 | Sessions |
| Dec 17–19 | Follow-up quizzes (3–4 days after each session) |
| Dec 19–20 | Run the analysis; write the pilot section of the final report |

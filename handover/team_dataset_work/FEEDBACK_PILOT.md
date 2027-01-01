# Malak’s feedback and grading pilot

**First push [the PR #15 corrections](audit/malak_pr15.md) on dataset/malak.** Leave that PR open. Your 103 peer reviews and 66 readings have been transferred. You can start the pilot as soon as your corrections are pushed, without waiting for the merge.

## Start from the project root

Check that `git status` is clean. Start a separate branch from the collaboration branch so the pilot cannot enter PR #15.

```sh
git fetch origin feat/dataset-v3.2-collaboration
git switch -c dataset/malak-feedback FETCH_HEAD
python handover/team_dataset_work/tools/pack.py start MAL-F01 MAL-F02 MAL-F03 MAL-F04 MAL-F05 MAL-F06
```

Drafts are in `handover/team_dataset_work/contributions/malak/drafts/`. Finish F first. Then create G with

```sh
python handover/team_dataset_work/tools/pack.py start MAL-G01 MAL-G02 MAL-G03 MAL-G04 MAL-G05 MAL-G06
```

| Suffix | Student work | F verdict | G points |
|---|---|---|---|
| 01 / 02 | correct | correct | 4/4 |
| 03 / 04 | incorrect | incorrect | 0/4 |
| 05 / 06 | some correct reasoning | partial | 2/4 |

Odd IDs are concise. Even IDs explain the same method in more detail. Preserve the mistake and credit within each pair. Match the range of lengths across verdicts. A longer answer can be confidently wrong. A short correct answer must give enough evidence. Avoid filler and labels such as “long incorrect” in the messages. Vary the openings and explain which step is right or wrong in this attempt.

## Fill in the drafts

Keep the supplied problem and closing instructions. Insert the student's own attempt on the blank line after `My work:` or `### Student Submission:`. Write the tutor response under `=== assistant ===`. Add the relevant PDF pages, actual provenance and your author check. Mark only completed rows `author_checked`.

**F • Bigram feedback, 3.1.** For the probability of B C given A, the two histories are A and B. The product is 0.4 × 0.25 = 0.10. Explain why the marginal is unnecessary. For incorrect work try a method error such as adding successive probabilities. For partial work preserve the factors and introduce a realistic arithmetic slip. Credit valid steps, diagnose the first error and check the result against the factors. Start the text key with `correct:`, `incorrect:` or `partial:` and explain the decisive step on that line.

**G • Inverted index, 12.4.** For “rain”, D1 has two hits and D3 one. Document frequency is 2, total occurrences 3. Award one point each for the document set, counts, document frequency and explanation. A student who gets the postings right but equates df with the total and justifies it that way earns 2/4. For 0/4 make sure no criterion is met. Use a numeric key of 4, 0 or 2. Follow the [grading JSON format](DATA_FORMAT.md) with four one-point criteria. Explain deductions and what to do next. Never deduct twice for a downstream consequence of the same error.

## Submit

```sh
python handover/team_dataset_work/tools/pack.py build malak
python handover/team_dataset_work/tools/validate.py --member malak --progress
git add handover/team_dataset_work/contributions/malak/drafts handover/team_dataset_work/contributions/malak/extensions/feedback_pilot.jsonl
git diff --cached --stat
git commit -m "Add paired feedback and grading pilot"
git push -u origin dataset/malak-feedback
```

Open a **new PR** into `feat/dataset-v3.2-collaboration`. Only new pilot drafts and feedback_pilot.jsonl should change. If time runs short, submit the completed F family before starting G. Amani reviews the cases independently after her Wave 3 work. The pilot stays out of training pending review and the [integration checks](INTEGRATION.md).

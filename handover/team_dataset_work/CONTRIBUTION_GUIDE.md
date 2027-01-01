# How to contribute through GitHub

You work in your own branch and never touch `main` or the frozen dataset. Commands are for a terminal in the project folder. On Windows, use Git Bash or PowerShell, and write `python` or `py`; on Linux and macOS it may be `python3`.

## What you need

| software | needed for |
|---|---|
| Git 2.27 or newer | everything |
| Python 3.10 or newer | everything. The tools use only what Python brings along; there is nothing to install with `pip` |
| a text editor, for example VS Code | writing drafts; save as UTF-8 |
| `nlp_team_private_v31.zip`, sent to you together with the handbook | the dataset V3.1; it is not on GitHub |
| a PDF reader | the lecture slides |
| a GitHub account that is a collaborator of the repository | handing in. Ask the dataset lead to invite you if `git push` is refused |
| PyTorch and NumPy | only for a few code rows (Yacine and reviewers). Google Colab has both, so you need not install them |

## Once: set up

The repository is large, so download only the needed folders:

```bash
git clone -n --filter=blob:none https://github.com/Ameddah-Mohamed/Adaptive-Learning-System.git
cd Adaptive-Learning-System
git sparse-checkout set handover/team_dataset_work data/raw/lectures
git switch feat/dataset-v3.2-collaboration
git switch -c dataset/<your-name>
```

Run the lines one after the other. The fourth downloads about 35 MB. `<your-name>` is `amani`, `yacine`, `mohammed` or `malak`.

Now copy `nlp_team_private_v31.zip` into the folder `Adaptive-Learning-System`, next to `README.md`. Do not unpack it by hand; these commands put every file in its place and check it:

```bash
python -m zipfile -e nlp_team_private_v31.zip .
python handover/team_dataset_work/tools/validate.py --frozen
python handover/team_dataset_work/tools/selftest.py
```

The second command has to show three lines with `ok`, the third has to end with `0 failed`.

If Git does not know you yet, run `git config --global user.name "Your Name"` and `git config --global user.email "you@example.com"` once. The address becomes visible in your commits; GitHub offers a private one under *Settings, Emails*.

**V3.1** is now in `handover/team_dataset_work/private_data/v31/train.jsonl`, complete and frozen: one row per line, 2,005 rows. `pack.py start` writes the question and the old answer of your slot into `shown/`; `pack.py show ID` prints any row.

**V3.1 is private, and the repository is public.** V3.1 holds passages of the slides and questions of past exams. Do not pass the ZIP on, do not upload it, and do not paste its texts into an online AI service. `private_data/`, `shown/` and the ZIP stay on your computer: Git ignores them, so never use `git add -f`. All rules: `private_data/READ_ME_FIRST.md`.

## What a complete answer shows

In the V3.1 investigation, validation loss improved while independent problem solving deteriorated. Models sometimes gave very short code answers and did better when supplied a first step. These observations do not isolate the cause. Write enough for a student to reproduce the solution. Use the [quality checklist](QUALITY_CHECKLIST.md) before hand-in and during review. There is no minimum length.

For calculations, identify the method, explain why it fits, substitute the givens and show intermediate results before the final answer. Check the result where useful. For output prediction, trace the relevant state changes before showing exact output. Run code embedded in other task types yourself. For concepts, explain the key distinction at the requested level. For dialogue and grading, use the student's actual work, retain valid steps and explain how to repair the specific mistake.

## Every working session

The commands below are short for `python handover/team_dataset_work/tools/pack.py ...` and `python handover/team_dataset_work/tools/validate.py ...`. Example for Mohammed:

| step | command |
|---|---|
| 1. Get the latest state | the `git pull` command below the table |
| 2. Create drafts for your next slots | `pack.py start MOH-C01 MOH-C02` |
| 3. Read the V3.1 question and answer (corrections) | files in `shown/` |
| 4. Write the drafts in any text editor | files in `contributions/mohammed/drafts/` |
| 5. Build the JSONL files | `pack.py build mohammed` |
| 6. Check everything | `validate.py --member mohammed` |
| 7. Check code rows (this runs their programs) | `validate.py --member yacine --run-code` |
| 8. See your progress | `validate.py --member mohammed --progress` |

```bash
git pull --no-rebase --no-edit --autostash origin feat/dataset-v3.2-collaboration
```

Correct every line that starts with `ERROR`. Read every `warning`, and either repair the row or give the reason in `verification.notes`.

## Hand in

```bash
git add handover/team_dataset_work/contributions/<your-name>
git status
git commit -m "data(mohammed): corrections for chapter 3"
git push -u origin dataset/<your-name>
```

`git status` must list only files in your own folder. Then open a pull request on GitHub. **Choose `feat/dataset-v3.2-collaboration` as the base branch, not `main`.** Use one open PR per contributor. You can push all completed batches together or add commits to the same PR until it merges. Groups of 10 to 20 rows are useful for reading, with no need to wait between pushes. Rebuild from all your drafts and validate before each push. If a PR closes while you work, refresh from the collaboration branch and open one new PR for the remaining changes.

The dataset lead runs the validator and merges the package. Merged means *handed in*, not *accepted*: a row counts only after your partner's review. If you cannot push, ask to be invited as a collaborator.

## Review your partner

When your partner's package has been merged:

```bash
git pull --no-rebase --no-edit --autostash origin feat/dataset-v3.2-collaboration
python handover/team_dataset_work/tools/pack.py review <your-name>
```

This writes one review sheet for each finished row into **your** `reviews/` folder, and the row itself into `shown/`. Solve the question, fill in the sheet, run `validate.py`, and hand in the sheets like your own rows. If you ask for a fix, your partner changes the draft and hands it in again; the next `pack.py review` then renews your sheet.

An "approve" on GitHub does not count as a review, because it does not record your independent answer. The tool selects your slots from `assignments/reviews.csv`, including any second author. Run `python handover/team_dataset_work/tools/validate.py --progress` without a member filter to check your review sheets against all authors. See [the current handover](TEAM_UPDATE.md).

## Leave out a V3.1 row

If a V3.1 row is wrong or worthless, propose it. The dataset lead decides; the row itself is never deleted from V3.1.

```bash
python handover/team_dataset_work/tools/pack.py show v3-some-id
python handover/team_dataset_work/tools/pack.py exclude yacine v3-some-id duplicate "Same task and numbers as v3-other-id."
```

Reasons: `duplicate`, `canned_text`, `wrong_content`, `off_syllabus`, `unclear_question`, `unsupported_statement`.

## Never

- change V3.1 or the waiting rows (`private_data/`). Check with `validate.py --frozen`; every line must say `ok`
- push to `main`, or use `git push --force`
- edit the files in `assignments/`, `audit/` or `tools/`, or another member's folder. Report mistakes in them to the dataset lead
- upload the private ZIP or anything from `private_data/` or `shown/`
- upload passwords, access tokens, model files, slides, exam papers or student data
- write rows outside your slots without asking. Some topics are kept free on purpose, so that the models can be tested on them

## If something goes wrong

| message or problem | what to do |
|---|---|
| `unknown section` or `expected key: value` | the file name and line are in the message; a value continues on a second line, or a heading is mistyped |
| `false equality` | the two sides differ. Recompute. If you calculated with unrounded values, show about four significant digits |
| `N operations in one step` | write the values in between |
| `the question already exists` | write a different exercise, not other numbers |
| `V3.1 answers C` | you found another result. If you are sure, add `wrong_answer` to `original.defects` and tell the dataset lead |
| `NOT EXECUTED here` | the library is missing; run the program where it is installed and write that in `verification.notes` |
| `Missing: ...` or `... is missing` | the ZIP is not extracted. Run the `python -m zipfile` command of the setup in the folder `Adaptive-Learning-System` |
| `No such file or directory: 'nlp_team_private_v31.zip'` | the ZIP is in another folder, or your browser or Telegram changed its name, for example to `nlp_team_private_v31 (1).zip`. Move or rename it |
| `CHANGED ...` | a frozen file was changed. Extract the ZIP again; this replaces the file |
| `a private file is in Git` | do not push. Run the command in the message and tell the dataset lead |
| `is closed` | the slot belongs to a wave that is not open yet, or was closed by the dataset lead. Take another slot |
| `holds the text of the V3.1 question` | delete the pasted text; write `@v31_program` where a program is needed |
| merge conflict | stop and ask; do not use `--force` |

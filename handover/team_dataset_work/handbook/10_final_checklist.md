# Final checklist

## Before you start

- [ ] I have cloned the branch and extracted the ZIP; `validate.py --frozen` says `ok` three times, and `selftest.py` ends with `0 failed`
- [ ] I work in my own branch `dataset/<my-name>`
- [ ] I have read my task chapter, the format, and the quality requirements
- [ ] I opened my worklist and know my five pilot slots (wave 1)

## Before each pull request

- [ ] `pack.py build` and `validate.py` ran after my last change, with 0 errors
- [ ] every row is `author_checked`, or it is left out of this package
- [ ] I checked the explanation using the task-specific quality checklist. Calculations justify the method, substitute values, show steps and check the result where useful. Output predictions trace execution before stdout.
- [ ] Concepts fit the learner. Dialogues and grading address the student's actual reasoning and give a useful next step.
- [ ] code rows ran with `--run-code`
- [ ] warnings are repaired or explained
- [ ] `git status` lists only files in my own folder, and nothing from `shown/` or `private_data/`
- [ ] the pull request goes to `feat/dataset-v3.2-collaboration`

## Before I say "finished"

- [ ] all my slots are written, reviewed and accepted, or reported
- [ ] all rows of my partner are reviewed, each solved by me first
- [ ] `validate.py --progress` shows the numbers I expect
- [ ] `validate.py --frozen` says `ok` in every line
- [ ] all follow-up rows that I received are read and signed
- [ ] I told the dataset lead which slots took much more or less time than planned

## Questions

Ask early. A question about one slot costs a minute. Ten rows written on a misunderstanding cost a day.

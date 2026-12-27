# Dataset update • 26 December

**Judge what the student did.** In training data, a word-count rule alone predicts 162 of 163 feedback verdicts and 131 of 141 full-mark decisions. All 84 correct feedback answers begin with the same sentence. These are training diagnostics. They cannot tell us whether a model learned to judge work.

For everyone, write and accept concise correct reasoning as well as detailed correct reasoning. Include convincing wrong attempts and partial credit at both lengths. Confirm the actual valid step, identify the first mistake, and explain how to repair it. Avoid boilerplate praise, repeated openings, artificially padded answers and double deductions. A claim of correctness needs evidence. Keep private sources and evaluation material off GitHub.

## What to do now

- [Malak](MALAK_TASKS.md) • [Correct PR 15](audit/malak_pr15.md) first, then [start the separate 12-row pilot](FEEDBACK_PILOT.md). No peer reviews or follow-up readings remain for you.
- [Yacine](YACINE_TASKS.md) • Push YAC-C01, C07, E01, E08 and E22 in a pilot PR against `feat/dataset-v3.2-collaboration`. Include validation and run-code results. The lead checks these before Wave 2. Keep your 67 independent reviews of Malak’s E rows when merged. For your 26 grading tasks, alternate which score band has the longer answer across pairs.
- [Amani](AMANI_TASKS.md) • Keep your original reviews. After submission add YAC-E32–43. After the lead prepares the new answers add 33 program readings. Allow 3 h 24 over several sessions.
- [Mohammed](MOHAMMED_TASKS.md) • Keep your original reviews. After submission add YAC-E44–57. After the lead prepares the new answers add 33 program readings. Allow 3 h 36 over several sessions.
- [Lead](LEAD_REVIEW.md) • Review Yacine’s 46 corrections and E01–31. Check the 12 new pilot rows separately. The six Wave 3 slots in your queue remain locked.

Work through added reviews over a week as they become available. Report a capacity problem early so a batch can wait. Nobody reviews their own work. See the [reviews](assignments/reviews.csv), [readings](assignments/readings.csv) and [release settings](assignments/release.json). Wave 3 stays closed for everyone.

## Review in three steps

1. On your own branch, pull the collaboration branch after a contributor’s PR merges. Replace NAME with your lowercase member name.

```sh
git pull --no-rebase --no-edit --autostash origin feat/dataset-v3.2-collaboration
python handover/team_dataset_work/tools/pack.py review NAME
```

2. The tool selects all your authors. Solve independently before comparing, then fill the sheets in `contributions/NAME/reviews/`. Follow the [quality checklist](QUALITY_CHECKLIST.md). When a separate reading batch arrives, use `python handover/team_dataset_work/tools/pack.py readings NAME` and complete its CSV. Wait for that batch before starting readings.
3. Run `python handover/team_dataset_work/tools/validate.py --progress` to check across authors. Submit only your own contributions folder in a PR to the collaboration branch. Never submit `shown/`.

The [integration plan](INTEGRATION.md) explains how the lead will handle the full 304-row legacy pool.

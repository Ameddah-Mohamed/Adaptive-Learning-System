# Independent review in small batches

From a checkout containing the submitted rows and the private package, run

```sh
python handover/team_dataset_work/tools/lead_review.py
```

Open `handover/team_dataset_work/shown/lead/queue.csv`. Filter to ready rows. Priority 0 is the five pilot slots. Priority 1 covers remaining model corrections needed before readings. Priority 2 covers other work. Blank or waiting rows need no action. Rerun after each merge. Budget 7 h 32 for Yacine across several sessions. Amani reviews Malak’s pilot after Wave 3. Rerun the command above to refresh an older queue.

1. Open only `shown/lead/SLOT.txt`. Solve it, record your own result in the named sheet under `contributions/lead/reviews/`, and only then open the full answer in `shown/ROW-ID.txt`. For code, inspect the program, tests and buggy version before running. Use a suitable isolated environment. The runner is not a security sandbox.
2. Read `shown/lead/SLOT-technical.txt` for schema, source metadata, arithmetic and trace-format checks. To compare actual stdout on inspected programs, rerun with selected IDs, for example `python handover/team_dataset_work/tools/lead_review.py --run-code YAC-C01 YAC-C07`. Diagnostics refresh on each run. A missing library leaves execution incomplete. Run such cases where dependencies are installed.
3. For AI-assisted technical verification after your independent solve, give a local assistant only the permitted submission and ask it to recompute from the question, identify unsupported claims, test edge cases, and list discrepancies by slot and step. Keep any report under `shown/lead/`. Never send private questions, slides or model answers to an online service. The script runs deterministic checks only. No tool may fill your judgement, checks or approval. Resolve every discrepancy personally, open cited pages and check the actual reasoning.
4. In the sheet enter date, decision and checks. Explain a fix or rejection in notes. Mark `judged_by_me_not_by_an_ai` true only for a judgement you independently made. If assistance compromised independence, leave the decision blank and arrange another human review. A changed row requires a fresh review. Only accepted model corrections may propagate.

```sh
python handover/team_dataset_work/tools/validate.py --progress
git add handover/team_dataset_work/contributions/lead/reviews
git diff --cached --stat
```

Submit finished sheets only. Keep technical reports, question-only files and private originals local. A pilot quality check for wave release is separate from acceptance for training. For the latter, every row still needs a valid review.

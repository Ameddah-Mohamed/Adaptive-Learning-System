# Restore Yacine's 5 commits on your machine (2 minutes)

The zip you received contains the full working tree of
`Adaptive-Learning-System` (branch `yacine/evaluator` @ `80e4d74`) **without**
the 556 MB `data/raw/` folder and without `.git` — plus this folder
(`_yacine_delivery/`) carrying the git history of the new work in two forms.

The work itself: 1 merge of `main` + 4 commits on top of your remote branch
tip `e9ffea2` ("test(evaluator): cover sandbox security blocks…").
Full details: `docs/YACINE_EVALUATOR_WORKLOG.md` inside the zip.

---

## Option A — git bundle (exact commits, recommended)

You have your own `yacine/evaluator` locally (tip `e9ffea2`). Then:

```bash
cd Adaptive-Learning-System            # your local clone

# 1. import the bundle as a temporary branch
git fetch /path/to/_yacine_delivery/yacine-evaluator.bundle \
          'refs/heads/yacine/evaluator:refs/heads/bundle-import'

# 2. put your branch on top of it (fast-forward — no divergence)
git checkout yacine/evaluator
git merge --ff-only bundle-import

# 3. verify
python -m pytest tests/ -q             # expect: 203 passed, 12 skipped
git log --oneline -6                   # expect 80e4d74 on top

# 4. clean up the temp branch and PUSH (your call, team rule)
git branch -d bundle-import
git push origin yacine/evaluator
```

## Option B — patch series (plain text, reviewable)

```bash
cd Adaptive-Learning-System
git checkout yacine/evaluator
git am _yacine_delivery/patches/*.patch
python -m pytest tests/ -q
git push origin yacine/evaluator
```

The 15 patches replay everything between your old remote tip and the final
state: `0001-0011` are the `main`-side commits your branch was missing (the
merge of `main` in Option A does the same job — apply EITHER Option A or
Option B, not both).

## Option C — no git needed

The working tree in the zip is already the final state. Just copy it over
your checkout (excluding `_yacine_delivery/`) — but then the history is not
preserved and you'd have to commit manually.

---

## What to do after restoring

1. `git push origin yacine/evaluator`
2. Open the PR `yacine/evaluator` → `main` (see the checklist in
   `docs/YACINE_EVALUATOR_WORKLOG.md`, section "Remaining steps").
3. Reply to your teammate that the agreed schemas were kept **exactly**:
   - `security_alerts (student_id, task_id, error_type, violation, rate_limited, created_at)`
   - `plagiarism_flags (student_id, matched_student_id, task_id_or_problem, similarity_score, created_at)`
   (+ only `id` / `acknowledged` added, and `SecurityViolation` rows in
   `learning_events` so the dashboard feed shows violations immediately).

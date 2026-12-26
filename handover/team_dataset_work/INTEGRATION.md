# V3.2 feedback and grading integration

The dataset lead owns integration. Keep V3.1 and all evaluation files frozen. The 12 new examples test the writing process. Adding them to the old pool leaves the shortcut intact.

## 1. Isolate and inventory the legacy pool

Before assembling V3.2, exclude all 163 work_feedback and 141 submission_assessment IDs from automatic carryover, including those originally marked preserve. On the lead's machine run

```sh
python handover/team_dataset_work/tools/validate.py --frozen
python handover/team_dataset_work/tools/feedback_audit.py
```

Copy `shown/legacy-audit.csv` once into a private decision ledger. Reruns replace the diagnostics only. Record original ID, family, action (retain, replace or exclude), replacement IDs, author, independent reviewer, reviewed hash and reason. Reconcile exactly 304 unique original IDs. Keep the existing lead decisions separate so nobody duplicates work.

| Task | First screening pool | Existing lead queue | Total |
|---|---:|---:|---:|
| Feedback | 122 | 36 proposed exclusions and 5 scope decisions | 163 |
| Grading | 106 | 31 pending review and 4 scope decisions | 141 |

Start with the 84 identical positive openings and families with only one verdict. For grading start with full-mark cases and almost-empty answers. Do not return an unresolved original to the mix. Record any resulting curriculum gaps.

## 2. Repair a family at a time

- Keep the problem, evidence requirements and rubric constant. Group by underlying exercise, including different numbers, before splitting or sampling. Exclude duplicates and off-syllabus cases. Do not regenerate a family already covered by Yacine or Malak without checking its actual gaps.
- Build a matrix of concise and expanded attempts against correct, wrong and partial outcomes. Supply missing cells through genuine student reasoning. For both lengths include conceptual errors, arithmetic slips and plausible partial solutions. Pair equivalent work with equivalent credit. Never stretch an answer to hit a word count.
- Separate binary correctness from partial progress. Feedback starts with evidence about this student's method. Give a corrective step and a check where needed. Grade each rubric criterion independently. Give partial credit without charging for the same mistake twice.
- Audit both input and output templates. Remove verdict clues in headings, whitespace, confidence, formatting and phrasing. Inspect repeated openings and mechanical praise even if the length counts balance. Preserve the shortest complete explanation.
- Require a different human to solve blind to the intended band, assign credit, then compare the pair and sign the current hash. Recheck edits. Keep related variants together in training. Screen the proposed additions privately for duplicates and held-out overlap.

## 3. Check the actual mix before release

Use a private JSONL copy of the proposed training rows with IDs, task_type or category, and messages. Supply a separate top-level `verdict` of correct, incorrect or partial for feedback if the training export lacks the structure or key. Join it from the signed ledger. Keep audit metadata out of model inputs. Use the same student delimiters as the pilot.

```sh
python handover/team_dataset_work/tools/feedback_audit.py --mix handover/team_dataset_work/private/proposed.jsonl
```

The command reports both historical thresholds, best single-threshold performance in either direction, class baselines and repeated feedback openings. It writes `shown/mix-audit.csv`. The baseline should reproduce 162/163 and 131/141. Counting just the working before the legacy closing question separates 163/163. The old thresholds are diagnostics, never acceptance targets.

**Release gates for the lead**

1. Reconcile the 304-ID ledger against the final IDs. Every included row needs a unique ID, an independent current review, valid calculations and no unresolved overlap. Include no original alongside its replacement.
2. Check cross-tabs by task and family. Both length groups must contain each intended outcome. Require zero unexplained changes in verdict or points between equivalent short and long variants. Include Yacine’s partial-credit submissions and Malak’s pilot in this check.
3. Using training families only, fit simple thresholds for words, characters, line count and mathematical notation on other families and predict each held-aside family. Compare with the same folds’ majority baseline and balanced accuracy. Review full versus non-full and partial versus other separately. Hold any mix where a length-only rule outperforms the majority baseline by over five percentage points or exceeds 55% balanced accuracy. These are proposed operational limits, not evidence of causality. For too few families or missing classes, inspect all pairs and defer release if independence is uncertain.
4. Inspect clusters of identical first sentences and normalized eight-word openings, including rubric comments. Rewrite generic repeated praise or error templates. Rebalance by selecting or rewriting whole pairs, rerun diagnostics and recheck sign-offs. Log aggregate before/after counts and residual issues, including excluded rows.
5. Evaluate tutoring with the separate independently reviewed assessment process. Legacy scores vulnerable to this shortcut cannot establish better grading. Never tune examples against individual evaluation questions.

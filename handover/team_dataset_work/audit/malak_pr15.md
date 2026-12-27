# PR 15 corrections come first

AI-assisted technical notes for Malak. Check each point independently. Work in the existing PR. Recheck the cited pages, answer keys and dependent turns. Only sign a decision that you verified yourself. If a candidate needs changes, use fix with the full corrected answer. The lead will handle the duplicate check.

- MAL-E53 — A private overlap check flagged this row. Replace with a different changed-question exercise under 7.1. For example solve for a bias interval that activates one input but suppresses another, then change an input and recheck. Rewrite the key and dependency note. Lead reruns overlap checks.
- MAL-E13 — Specify a bidirectional encoder for the differing pronoun vectors. The causal prefix is identical. Differentiate from TRF-02.
- MAL-E26 — Separate the unseen target from the query position. State j <= i and use a different example from the existing comparison.
- MAL-E27 — Include the current input. Distinguish removing the causal mask from removing all masks. Say up to 512 for BERT base.
- MAL-E35 — Use Book the flight through Denver or define an end sentinel. A three-word sentence otherwise leaves y4 undefined.
- MAL-E46 — Use identical casing in the reordered example. The product is the sequence likelihood. A count-vector probability also has a multinomial coefficient independent of the class.
- MAL-E51 — Use sqrt(493), sqrt(290) and their doubles. Denominators 22.2036, 17.0294, 44.4072, 34.0588. Exclude zero vectors. Final ranking is correct.
- MAL-E58 — Use a causal checkpoint for next-token continuation or explain the masked objective for BERT. Continued pretraining preserves the original objective.
- MAL-E60 — At position i the causal head includes i while predicting i+1. A sampled BERT token can remain unchanged.
- MAL-E62 — Postings and candidates remain. Recompute D3 cosine. Before removal q=(log10(4/3),log10(2)), D3 also has two log10(4) dimensions. Score = norm(q)/sqrt(norm(q)^2+2 log10(4)^2) ~0.3575. After removal D3 equals q, score 1. It overtakes D1 (~0.747). Update key.
- TXT-10 — Precision is TP/(TP+FP), distinct from accuracy. Recall and precision can improve together. Qualify the trade-off.
- LM-11 — Temperature alone rescales nonzero probabilities. It does not truncate the tail.
- VEC-14 — Increasing one coordinate can leave the dot product unchanged or reduce it. Show positive scaling with a positive dot product and require nonzero norms.
- RNN-06 — Align indexing. If y_t predicts w_(t+1), score w_i with y_(i-1) after a start token. Use at most rather than strictly smaller for products of probabilities.
- RNN-08 — Very similar to a V3.1 teacher-forcing concept question. Resolve redundancy before inclusion.
- TRF-02 — Use bidirectional context for disambiguation by a later adjective. Coordinate with E13.
- TRF-23 — Include the current token in the visible prefix. The target is the following token.
- LLM-28 — Replace truehoods with falsehoods per ch10 p62. Distinguish training cutoff from release and avoid universal claims about hedging.
- MLM-17 — Include the current token in causal self-attention and separate that from the next-token target.

For E07 and E08 put the execution trace before stdout. For E42 use “usually” for capitalization. Finish these corrections before starting the feedback pilot. Keep the pilot out of PR #15. Rebuild and validate, then push the revised package to dataset/malak. Do not include local worksheets.

From the project root on `dataset/malak`, after editing the drafts and candidate sheets, run

```sh
python handover/team_dataset_work/tools/pack.py build malak
python handover/team_dataset_work/tools/validate.py --member malak --progress
git add handover/team_dataset_work/contributions/malak/drafts handover/team_dataset_work/contributions/malak/extensions handover/team_dataset_work/contributions/malak/candidates
git diff --cached --stat
git commit -m "Revise Malak's extension rows and candidate decisions"
git push origin dataset/malak
```

This updates PR #15. Leave it open for the lead’s recheck. Work independently on the new pilot after pushing your corrections.

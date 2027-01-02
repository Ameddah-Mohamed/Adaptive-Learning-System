id: team-amani-fix-035
slot: AMA-C35
record_type: correction
task_type: multi_step_exercise
chapter: 13
lo_ids: ["13.8"]
topic: Parser Evaluation (PARSEVAL)
structure: matched and unmatched constituents listed for both trees, F1 from the counts with the numbers put in first, then precision, recall and a harmonic-mean check
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: 4 of 7 hypothesis constituents correct, 6 in the reference: LP ≈ 0.571, LR ≈ 0.667, F1 ≈ 0.615
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch13", "pdf_pages": [59, 60]}]
original.id: v3-fin-parseval-b07f4049
original.defects: ["formula_to_result"]
original.change: Listed the matched constituents and the unmatched ones of each tree, put the counts into the F1 formula first, then computed precision and recall and checked F1 with the harmonic mean.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Put the numbers into the formula first (family parseval.lists). Use another layout or route than in the first correction of this family.
# The question and the V3.1 answer are in shown/team-amani-fix-035.txt. The build step adds the question.

=== assistant ===
A hypothesis constituent is correct when the reference has the same label over the same span. Comparing the two lists:

**Step 1: matches and mismatches.**

- In both trees: S[0,7], NP[0,1], VP[1,7], NP[5,7]. So $C = 4$.
- Only in the hypothesis: S[1,7] (the reference has no S over words 1 to 7), NP[2,3] (the reference NP for "the man" is [2,4]), ADJP[4,7] (the span is right, but the reference labels it PP).
- Only in the reference: NP[2,4], PP[4,7].

The hypothesis has $H = 4 + 3 = 7$ constituents and the reference $G = 4 + 2 = 6$.

**Step 2: $F_1$ from the counts.**

$F_1 = \frac{2C}{G + H} = \frac{2 \times 4}{6 + 7} = \frac{8}{13} \approx 0.6154$

**Step 3: labeled precision and recall.**

$LP = \frac{C}{H} = \frac{4}{7} \approx 0.5714$

$LR = \frac{C}{G} = \frac{4}{6} \approx 0.6667$

**Check with the harmonic mean.**

$\frac{2 \times 0.5714 \times 0.6667}{0.5714 + 0.6667} = \frac{1.1428 \times 0.6667}{1.2381} \approx \frac{0.7619}{1.2381} \approx 0.6154$

Here precision is lower than recall: the hypothesis adds the extra constituent S[1,7], and three of its seven constituents are wrong.

**Result:** $LP \approx 0.571$, $LR \approx 0.667$, $F_1 \approx 0.615$

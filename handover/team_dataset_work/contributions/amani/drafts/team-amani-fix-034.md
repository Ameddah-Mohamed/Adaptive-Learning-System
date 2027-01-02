id: team-amani-fix-034
slot: AMA-C34
record_type: correction
task_type: multi_step_exercise
chapter: 13
lo_ids: ["13.8"]
topic: Parser Evaluation (PARSEVAL)
structure: one line per hypothesis constituent with its match, counts, precision and recall, F1 formula with the numbers put in, check with 2C/(G+H)
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: 5 of 6 hypothesis constituents correct, 7 in the reference: LP ≈ 0.833, LR ≈ 0.714, F1 ≈ 0.769
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch13", "pdf_pages": [59, 60]}]
original.id: v3-fin-parseval-48184dbf
original.defects: ["formula_to_result"]
original.change: Checked each hypothesis constituent against the reference, wrote the three counts, then put the numbers into the precision, recall and F1 formulas before computing them, with a check by 2C/(G+H).
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Put the numbers into the formula first (family parseval.lists).
# The question and the V3.1 answer are in shown/team-amani-fix-034.txt. The build step adds the question.

=== assistant ===
PARSEVAL counts a hypothesis constituent as correct only if the reference has the same label with the same start and end.

**Step 1: check each hypothesis constituent.**

- S[0,6]: in the reference. Correct.
- NP[0,2]: in the reference. Correct.
- VP[2,6]: in the reference. Correct.
- SBAR[3,6]: the reference has the span [3,6], but labelled NP. Wrong label, so not correct.
- NP[3,4]: in the reference. Correct.
- NP[5,6]: in the reference. Correct.

So $C = 5$ correct constituents, out of $H = 6$ in the hypothesis. The reference has $G = 7$: the parser missed NP[3,6] and PP[4,6].

**Step 2: labeled precision.**

$LP = \frac{C}{H} = \frac{5}{6} \approx 0.8333$

**Step 3: labeled recall.**

$LR = \frac{C}{G} = \frac{5}{7} \approx 0.7143$

**Step 4: $F_1$.**

$F_1 = \frac{2 \cdot LP \cdot LR}{LP + LR} \approx \frac{2 \times 0.8333 \times 0.7143}{0.8333 + 0.7143} = \frac{1.6666 \times 0.7143}{1.5476} \approx \frac{1.1905}{1.5476} \approx 0.7692$

**Check.** With the counts, $F_1 = \frac{2 \times 5}{7 + 6} = \frac{10}{13} \approx 0.7692$.

Precision is higher than recall because the hypothesis is the smaller tree: it has fewer constituents, and most of them are right.

**Result:** $LP \approx 0.833$, $LR \approx 0.714$, $F_1 \approx 0.769$

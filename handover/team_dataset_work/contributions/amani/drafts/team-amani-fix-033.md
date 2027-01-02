id: team-amani-fix-033
slot: AMA-C33
record_type: correction
task_type: calculation_mcq
chapter: 13
lo_ids: ["13.8"]
topic: Parser Evaluation (PARSEVAL)
structure: F1 from the counts first, then precision and recall, then the harmonic mean as a check, every option checked
difficulty: intermediate
request_style: none
answer_key.type: choice
answer_key.choice: A
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch13", "pdf_pages": [59, 60]}]
original.id: v3-fin-parseval-767c4da7
original.defects: ["packed_step"]
original.change: Computed F1 from the counts first, then precision and recall, checked F1 with the harmonic mean in separate steps, and ruled out each option with its own computation.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Write the values between packed operations (family parseval.counts). Use another layout or route than in the first correction of this family.
# The question and the V3.1 answer are in shown/team-amani-fix-033.txt. The build step adds the question.

=== assistant ===
Let $C = 10$ be the correct constituents, $H = 21$ the hypothesis constituents and $G = 17$ the reference constituents. With $LP = C/H$ and $LR = C/G$, the harmonic mean simplifies to a formula in the counts:

$F_1 = \frac{2 \cdot LP \cdot LR}{LP + LR} = \frac{2C}{G + H}$

**Step 1: $F_1$ from the counts.**

$2C = 2 \times 10 = 20$

$G + H = 17 + 21 = 38$

$F_1 = \frac{20}{38} \approx 0.5263$

**Step 2: labeled precision**, correct over hypothesis total.

$LP = \frac{10}{21} \approx 0.4762$

**Step 3: labeled recall**, correct over reference total.

$LR = \frac{10}{17} \approx 0.5882$

**Check with the harmonic mean.**

$2 \times 0.4762 = 0.9524$, then $0.9524 \times 0.5882 \approx 0.5602$

$0.4762 + 0.5882 = 1.0644$

$\frac{0.5602}{1.0644} \approx 0.5263$, the same value.

**Why the other options are wrong:**
- B, $F_1 = 0.263$: this is $\frac{C}{G + H} = \frac{10}{38} \approx 0.2632$, without the factor 2.
- C, $F_1 = 0.532$: this is the arithmetic mean, $\frac{0.4762 + 0.5882}{2} = \frac{1.0644}{2} = 0.5322$. $F_1$ is the harmonic mean.
- D, $LP = 0.588$, $LR = 0.476$: precision and recall are swapped. Precision divides by the hypothesis total 21, so it is the smaller value here.

**Correct Answer:** A. $LP = 0.476$, $LR = 0.588$, $F_1 = 0.526$

id: team-amani-fix-032
slot: AMA-C32
record_type: correction
task_type: calculation_mcq
chapter: 13
lo_ids: ["13.8"]
topic: Parser Evaluation (PARSEVAL)
structure: precision and recall to four decimals, harmonic mean in separate numerator and denominator steps, check with 2C/(G+H), every option checked
difficulty: intermediate
request_style: none
answer_key.type: choice
answer_key.choice: D
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch13", "pdf_pages": [59, 60]}]
original.id: v3-fin-parseval-4efcd17b
original.defects: ["packed_step"]
original.change: Wrote precision and recall to four decimals, split the harmonic mean into numerator, denominator and division, checked it with 2C/(G+H), and ruled out each option with its own computation.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Write the values between packed operations (family parseval.counts).
# The question and the V3.1 answer are in shown/team-amani-fix-032.txt. The build step adds the question.

=== assistant ===
A hypothesis constituent counts as correct when the reference has a constituent with the same start, end and label. Here $C = 16$ constituents are correct, the hypothesis has $H = 26$ and the reference has $G = 22$.

**Step 1: labeled precision**, the share of the hypothesis constituents that are correct.

$LP = \frac{16}{26} \approx 0.6154$

**Step 2: labeled recall**, the share of the reference constituents that the parser found.

$LR = \frac{16}{22} \approx 0.7273$

**Step 3: $F_1$, the harmonic mean** $F_1 = \frac{2 \cdot LP \cdot LR}{LP + LR}$.

Numerator: $2 \times 0.6154 = 1.2308$, then $1.2308 \times 0.7273 \approx 0.8952$

Denominator: $0.6154 + 0.7273 = 1.3427$

$F_1 \approx \frac{0.8952}{1.3427} \approx 0.6667$

**Check.** Written with the counts, $F_1 = \frac{2C}{G + H} = \frac{2 \times 16}{22 + 26} = \frac{32}{48} \approx 0.6667$. Four decimals are needed here: with $LP$ and $LR$ rounded to three decimals the harmonic mean would come out as 0.666.

**Why the other options are wrong:**
- A, $LP = 0.727$, $LR = 0.615$: precision and recall are swapped. $\frac{16}{22}$ divides by the reference total, which is recall, not precision.
- B, $F_1 = 0.671$: this is the arithmetic mean, $\frac{0.6154 + 0.7273}{2} = \frac{1.3427}{2} \approx 0.6713$. $F_1$ is the harmonic mean, which is lower when precision and recall differ.
- C, $F_1 = 0.333$: this is $\frac{C}{G + H} = \frac{16}{48} \approx 0.3333$, the count form without its factor 2.

**Correct Answer:** D. $LP = 0.615$, $LR = 0.727$, $F_1 = 0.667$

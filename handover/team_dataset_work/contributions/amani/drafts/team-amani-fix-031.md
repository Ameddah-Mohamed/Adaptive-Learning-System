id: team-amani-fix-031
slot: AMA-C31
record_type: correction
task_type: calculation
chapter: 10
lo_ids: ["10.2"]
topic: Temperature Sampling
structure: scaled logits, exponentials, sum and one division per token at T = 1.5, the same at T = 1, then the comparison
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 0.6885
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [24, 25, 26]}]
original.id: v3-calc-temperature-d5c2e373
original.defects: ["no_computed_step"]
original.change: Wrote each scaled logit, exponential, sum and division at T = 1.5 and at T = 1 as separate steps, and compared all three probabilities.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Show every computation (family temperature).
# The question and the V3.1 answer are in shown/team-amani-fix-031.txt. The build step adds the question.

=== assistant ===
Temperature scaling divides the logits by $T$ before the softmax: $P(w_i) = \frac{e^{z_i/T}}{\sum_j e^{z_j/T}}$. Here the logits are $[3, 1, 0.5]$ and $T = 1.5$.

**Step 1: divide the logits by 1.5.**

$\frac{3}{1.5} = 2$, $\frac{1}{1.5} \approx 0.6667$, $\frac{0.5}{1.5} \approx 0.3333$

**Step 2: exponentiate.**

$e^{2} \approx 7.3891$, $e^{0.6667} \approx 1.9477$, $e^{0.3333} \approx 1.3956$

**Step 3: the denominator.**

$7.3891 + 1.9477 = 9.3368$

$9.3368 + 1.3956 = 10.7324$

**Step 4: the probabilities.**

$\frac{7.3891}{10.7324} \approx 0.6885$, $\frac{1.9477}{10.7324} \approx 0.1815$, $\frac{1.3956}{10.7324} \approx 0.1300$

**Step 5: the same at $T = 1$.**

$e^{3} \approx 20.0855$, $e^{1} \approx 2.7183$, $e^{0.5} \approx 1.6487$

$20.0855 + 2.7183 = 22.8038$

$22.8038 + 1.6487 = 24.4525$

$\frac{20.0855}{24.4525} \approx 0.8214$, $\frac{2.7183}{24.4525} \approx 0.1112$, $\frac{1.6487}{24.4525} \approx 0.0674$

**Comparison.** Dividing by 1.5 shrinks the gaps between the logits, for example from $3 - 1 = 2$ to $2 - 0.6667 = 1.3333$. The top token falls from 0.8214 to 0.6885, and the other two rise from 0.1112 to 0.1815 and from 0.0674 to 0.1300. The probability is spread more evenly, so sampling is more random.

**Result:** top token $\approx 0.6885$ (against $0.8214$ at $T = 1$), more random

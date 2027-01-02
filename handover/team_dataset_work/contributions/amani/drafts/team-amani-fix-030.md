id: team-amani-fix-030
slot: AMA-C30
record_type: correction
task_type: calculation_mcq
chapter: 10
lo_ids: ["10.2"]
topic: Temperature and Truncation (further structures)
structure: two-token formula with the numbers put in, simplified to one exponential of the scaled gap, then a check through the full tempered distribution, every option checked
difficulty: intermediate
request_style: none
answer_key.type: choice
answer_key.choice: C
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [22, 25, 26]}]
original.id: v3-fin-decoding_x-d8f12189
original.defects: ["formula_to_result"]
original.change: Put the numbers into the renormalised two-token formula first and simplified it to one exponential of the scaled gap, then checked the value through the full tempered distribution and ruled out each option with its own computation.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Put the numbers into the formula first (family decoding_x.topk_temperature). Use another layout or route than in the first correction of this family.
# The question and the V3.1 answer are in shown/team-amani-fix-030.txt. The build step adds the question.

=== assistant ===
After top-2 truncation only *ran* and *on* remain, and renormalising divides by their total, so the full softmax denominator cancels. With $\tau = 0.5$:

$P'(\text{ran}) = \frac{e^{1.5/0.5}}{e^{1.5/0.5} + e^{1/0.5}}$

**Step 1: the scaled logits.** $\frac{1.5}{0.5} = 3$ and $\frac{1}{0.5} = 2$

**Step 2: divide through by $e^{3}$.**

$\frac{1}{1 + e^{2 - 3}} = \frac{1}{1 + e^{-1}} \approx \frac{1}{1 + 0.3679} = \frac{1}{1.3679} \approx 0.7311$

**Check through the full distribution.** All four scaled logits are 3, 2, 1, 0.

$e^{3} \approx 20.0855$, $e^{2} \approx 7.3891$, $e^{1} \approx 2.7183$, $e^{0} = 1$

$20.0855 + 7.3891 = 27.4746$, then $27.4746 + 2.7183 + 1 = 31.1929$

$P_\tau(\text{ran}) \approx \frac{20.0855}{31.1929} \approx 0.6439$, $P_\tau(\text{on}) \approx \frac{7.3891}{31.1929} \approx 0.2369$

$\frac{0.6439}{0.6439 + 0.2369} = \frac{0.6439}{0.8808} \approx 0.7310$, equal up to rounding.

**Why the other options are wrong:** without temperature the exponentials are $e^{1.5} \approx 4.4817$, $e^{1} \approx 2.7183$, $e^{0.5} \approx 1.6487$, $e^{0} = 1$.
- A, 0.455: neither temperature nor truncation: $4.4817 + 2.7183 = 7.2000$, $7.2000 + 1.6487 + 1 = 9.8487$, and $\frac{4.4817}{9.8487} \approx 0.4551$.
- B, 0.644: $P_\tau(\text{ran})$ before the renormalisation; the kept probabilities must add up to 1.
- D, 0.622: top-2 without temperature, $\frac{4.4817}{7.2000} \approx 0.6225$.

**Correct Answer:** C. $\approx 0.731$

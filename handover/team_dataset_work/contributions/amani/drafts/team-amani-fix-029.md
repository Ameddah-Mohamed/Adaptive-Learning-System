id: team-amani-fix-029
slot: AMA-C29
record_type: correction
task_type: calculation_mcq
chapter: 10
lo_ids: ["10.2"]
topic: Temperature and Truncation (further structures)
structure: tempered softmax with the numbers put in, top-2 mass, renormalisation, every option checked
difficulty: intermediate
request_style: none
answer_key.type: choice
answer_key.choice: C
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [22, 25, 26]}]
original.id: v3-fin-decoding_x-c965ec28
original.defects: ["formula_to_result"]
original.change: Put the numbers into the tempered softmax first, then wrote the exponentials, the sum, the kept mass and the renormalisation as steps, and ruled out each option with its own computation.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Put the numbers into the formula first (family decoding_x.topk_temperature).
# The question and the V3.1 answer are in shown/team-amani-fix-029.txt. The build step adds the question.

=== assistant ===
The decoder divides the logits by $\tau = 2$ and takes the softmax, then keeps the 2 most probable tokens and divides their probabilities by the kept mass so that they sum to 1. With the logits dog: 3, on: 1, mat: 0.5, a: 0:

$P_\tau(\text{dog}) = \frac{e^{3/2}}{e^{3/2} + e^{1/2} + e^{0.5/2} + e^{0/2}}$

**Step 1: the tempered distribution.** The scaled logits are $\frac{3}{2} = 1.5$, $\frac{1}{2} = 0.5$, $\frac{0.5}{2} = 0.25$ and $\frac{0}{2} = 0$.

$e^{1.5} \approx 4.4817$, $e^{0.5} \approx 1.6487$, $e^{0.25} \approx 1.2840$, $e^{0} = 1$

$4.4817 + 1.6487 = 6.1304$, then $6.1304 + 1.2840 + 1 = 8.4144$

$P_\tau(\text{dog}) \approx \frac{4.4817}{8.4144} \approx 0.5326$ and $P_\tau(\text{on}) \approx \frac{1.6487}{8.4144} \approx 0.1959$. *Mat* and *a* have smaller exponentials, so dog and on are the top 2.

**Step 2: the kept mass.** $0.5326 + 0.1959 = 0.7285$

**Step 3: renormalise.** $P'(\text{dog}) \approx \frac{0.5326}{0.7285} \approx 0.7311$

**Why the other options are wrong:** without temperature the exponentials are $e^{3} \approx 20.0855$, $e^{1} \approx 2.7183$, $e^{0.5} \approx 1.6487$, $e^{0} = 1$.
- A, 0.881: top-2 without temperature, $\frac{20.0855}{20.0855 + 2.7183} = \frac{20.0855}{22.8038} \approx 0.8808$.
- B, 0.789: neither temperature nor truncation: $22.8038 + 1.6487 + 1 = 25.4525$ and $\frac{20.0855}{25.4525} \approx 0.7891$.
- D, 0.533: $P_\tau(\text{dog})$ before the renormalisation; the two kept probabilities must add up to 1.

**Correct Answer:** C. $\approx 0.731$

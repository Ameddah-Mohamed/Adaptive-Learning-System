id: team-amani-fix-025
slot: AMA-C25
record_type: correction
task_type: multi_step_exercise
chapter: 10
lo_ids: ["10.2"]
topic: Decoding Strategies
structure: formula with the numbers put in, scaled logits, exponentials, sum and division, then the same at tau = 1 for the comparison
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 0.468
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [24, 25, 26]}]
original.id: v3-prio-decoding-542ed1ed
original.defects: ["formula_to_result", "no_computed_step"]
original.change: Put the logits and the temperature into the softmax formula first, then wrote the scaled logits, each exponential, the sum and the division as steps, and computed the tau = 1 value the same way.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Put the numbers into the formula first; show every computation (family decoding.temperature).
# The question and the V3.1 answer are in shown/team-amani-fix-025.txt. The build step adds the question.

=== assistant ===
Temperature sampling divides every logit by $\tau$ before the softmax:

$P(w_i) = \frac{e^{z_i/\tau}}{\sum_j e^{z_j/\tau}}$

With the logits mat: 3, dog: 2.5, a: $-1$, cat: 0 and $\tau = 2$:

$P(\text{mat}) = \frac{e^{3/2}}{e^{3/2} + e^{2.5/2} + e^{-1/2} + e^{0/2}}$

**Step 1: the scaled logits.**

$\frac{3}{2} = 1.5$, $\frac{2.5}{2} = 1.25$, $\frac{-1}{2} = -0.5$, $\frac{0}{2} = 0$

**Step 2: the exponentials.**

$e^{1.5} \approx 4.4817$, $e^{1.25} \approx 3.4903$, $e^{-0.5} \approx 0.6065$, $e^{0} = 1$

**Step 3: the denominator.**

$4.4817 + 3.4903 = 7.9720$

$7.9720 + 0.6065 + 1 = 9.5785$

**Step 4: the probability of *mat*.**

$P(\text{mat}) \approx \frac{4.4817}{9.5785} \approx 0.4679$

**Step 5: the same with $\tau = 1$.** The logits stay as they are.

$e^{3} \approx 20.0855$, $e^{2.5} \approx 12.1825$, $e^{-1} \approx 0.3679$, $e^{0} = 1$

$20.0855 + 12.1825 = 32.2680$

$32.2680 + 0.3679 + 1 = 33.6359$

$P(\text{mat}) \approx \frac{20.0855}{33.6359} \approx 0.5971$

**Comparison.** Dividing by 2 halves every gap between logits, for example the gap between *mat* and *dog* shrinks from 0.5 to 0.25. *Mat* drops from 0.597 to 0.468, and the unlikely tokens gain: *a* rises from $\frac{0.3679}{33.6359} \approx 0.0109$ to $\frac{0.6065}{9.5785} \approx 0.0633$. A temperature above 1 flattens the distribution.

**Result:** $P(\text{mat}) \approx 0.468$, against $0.597$ at $\tau = 1$

id: team-amani-fix-026
slot: AMA-C26
record_type: correction
task_type: multi_step_exercise
chapter: 10
lo_ids: ["10.2"]
topic: Decoding Strategies
structure: softmax divided through by the top exponential with the numbers put in, table of scaled logits and gaps, one sum per temperature
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 0.493
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [24, 25, 26]}]
original.id: v3-prio-decoding-6b825730
original.defects: ["formula_to_result", "no_computed_step"]
original.change: Put the numbers into the softmax written with the gaps to the top token, listed the scaled logits and gaps in a table, and computed both temperatures with one sum each.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Put the numbers into the formula first; show every computation (family decoding.temperature). Use another layout or route than in the first correction of this family.
# The question and the V3.1 answer are in shown/team-amani-fix-026.txt. The build step adds the question.

=== assistant ===
Temperature sampling uses $P(w_i) = \frac{e^{z_i/\tau}}{\sum_j e^{z_j/\tau}}$. Dividing the numerator and the denominator by $e^{z_a/\tau}$ leaves only the gaps to the logit of *a*: $P(\text{a}) = \frac{1}{\sum_j e^{(z_j - z_a)/\tau}}$, where the term of *a* itself is $e^{0} = 1$. With $\tau = 2$ and the logits ran: 0.5, a: 3, the: 2, in: $-1$:

$P(\text{a}) = \frac{1}{1 + e^{0.25 - 1.5} + e^{1 - 1.5} + e^{-0.5 - 1.5}}$

**Step 1: scaled logits and gaps to *a*.**

| token | $z/2$ | gap at $\tau = 2$ | gap at $\tau = 1$ |
|---|---|---|---|
| ran | $\frac{0.5}{2} = 0.25$ | $0.25 - 1.5 = -1.25$ | $0.5 - 3 = -2.5$ |
| a | $\frac{3}{2} = 1.5$ | 0 | 0 |
| the | $\frac{2}{2} = 1$ | $1 - 1.5 = -0.5$ | $2 - 3 = -1$ |
| in | $\frac{-1}{2} = -0.5$ | $-0.5 - 1.5 = -2$ | $-1 - 3 = -4$ |

**Step 2: $\tau = 2$.**

$e^{-1.25} \approx 0.2865$, $e^{-0.5} \approx 0.6065$, $e^{-2} \approx 0.1353$

$1 + 0.2865 + 0.6065 = 1.8930$, then $1.8930 + 0.1353 = 2.0283$

$P(\text{a}) \approx \frac{1}{2.0283} \approx 0.4930$

**Step 3: $\tau = 1$.**

$e^{-2.5} \approx 0.0821$, $e^{-1} \approx 0.3679$, $e^{-4} \approx 0.0183$

$1 + 0.0821 + 0.3679 = 1.4500$, then $1.4500 + 0.0183 = 1.4683$

$P(\text{a}) \approx \frac{1}{1.4683} \approx 0.6811$

**Comparison.** At $\tau = 2$ every gap is halved, so each $e^{\text{gap}}$ is closer to 1 and the denominator grows from 1.4683 to 2.0283. *A* drops from 0.681 to 0.493: the higher temperature flattens the distribution.

**Result:** $P(\text{a}) \approx 0.493$, against $0.681$ at $\tau = 1$

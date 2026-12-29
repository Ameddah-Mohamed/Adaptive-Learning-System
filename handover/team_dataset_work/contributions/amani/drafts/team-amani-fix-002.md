id: team-amani-fix-002
slot: AMA-C02
record_type: correction
task_type: calculation_mcq
chapter: 5
lo_ids: ["5.6"]
topic: Temperature-Scaled Softmax Probability
structure: table of scaled logits and exponentials, then sum and divide
difficulty: intermediate
request_style: none
answer_key.type: choice
answer_key.choice: C
provenance.author: amani
provenance.created: 2026-12-29
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch05", "pdf_pages": [74, 75]}, {"doc": "ch10", "pdf_pages": [25, 26]}]
original.id: v3-bank-EX-DEC-TEMP-03
original.defects: ["formula_to_result", "no_computed_step"]
original.change: Replaced the one-line answer by a table of scaled logits and exponentials, then the sum and the division as separate steps, with a check that the probabilities add to 1.
verification.status: author_checked
verification.author_check: Recomputed every value with a small program at five significant digits, checked that the probabilities sum to 1, and compared the method with the cited slides.
verification.notes: Amani checked the original at 89c46bc. Codex edited the explanation after submission. Independent human review remains pending.

# TASK: Put the numbers into the formula first; show every computation (family EX-DEC-TEMP). Use another layout or route than in the first correction of this family.
# The question and the V3.1 answer are in shown/team-amani-fix-002.txt. The build step adds the question.

=== assistant ===
Temperature scaling divides every logit by $T$ and then applies the softmax, so token 1 gets $P(w_1) = \frac{e^{z_1/T}}{\sum_j e^{z_j/T}}$. The same formula applies for $T > 1$. With $T = 2.0$ each logit is halved. The table collects the values for all three tokens:

| token | $z_i$ | $z_i / T$ | $e^{z_i/T}$ |
|---|---|---|---|
| 1 | 2.0 | $2.0/2.0 = 1$ | $e^{1} \approx 2.7183$ |
| 2 | 1.0 | $1.0/2.0 = 0.5$ | $e^{0.5} \approx 1.6487$ |
| 3 | 0.0 | $0.0/2.0 = 0$ | $e^{0} = 1$ |

The denominator is the sum of the last column:

$2.7183 + 1.6487 + 1 \approx 5.3670$

Token 1 gets its own value divided by this sum:

$P(w_1) \approx \frac{2.7183}{5.3670} \approx 0.5065$

As a check, token 2 gets $\frac{1.6487}{5.3670} \approx 0.3072$ and token 3 gets $\frac{1}{5.3670} \approx 0.1863$, and $0.5065 + 0.3072 + 0.1863 = 1$.

A temperature above 1 shrinks the gaps between the logits (1, 0.5, 0 instead of 2, 1, 0), so the distribution becomes flatter: token 1 is still the most likely, but it keeps about half of the probability. The computed 0.5065 lies between A (0.4052) and D (0.6078). It does not drop to the uniform $1/3$ of option B; that happens only as $T$ grows very large.

**Correct Answer:** C. 0.5065

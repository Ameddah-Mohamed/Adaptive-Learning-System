id: team-amani-fix-028
slot: AMA-C28
record_type: correction
task_type: multi_step_exercise
chapter: 10
lo_ids: ["10.2"]
topic: Temperature and Truncation (further structures)
structure: one table row per token (logit, scaled logit, exponential, probability), sum and check, then the comparison with tau = 1
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: scaled logits 0, 1, -1 give P(ran) ≈ 0.245, P(sat) ≈ 0.665, P(park) ≈ 0.090
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [24, 25, 26]}]
original.id: v3-fin-decoding_x-22884cca
original.defects: ["no_computed_step"]
original.change: Put each token in a table row with its scaled logit, exponential and probability, wrote the sum, checked the total and compared the top token with tau = 1.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Show every computation (family decoding_x.temperature_dist). Use another layout or route than in the first correction of this family.
# The question and the V3.1 answer are in shown/team-amani-fix-028.txt. The build step adds the question.

=== assistant ===
Temperature scaling computes $P(w_i) = \frac{e^{z_i/\tau}}{\sum_j e^{z_j/\tau}}$. Dividing by $\tau = 0.5$ is the same as multiplying by 2, so every gap between logits doubles.

**Step 1: scaled logits and exponentials.**

| token | $z$ | $z/0.5$ | $e^{z/0.5}$ |
|---|---|---|---|
| ran | 0 | $\frac{0}{0.5} = 0$ | $e^{0} = 1$ |
| sat | 0.5 | $\frac{0.5}{0.5} = 1$ | $e^{1} \approx 2.7183$ |
| park | $-0.5$ | $\frac{-0.5}{0.5} = -1$ | $e^{-1} \approx 0.3679$ |

**Step 2: the denominator.**

$1 + 2.7183 + 0.3679 = 4.0862$

**Step 3: the probabilities.**

| token | $P$ |
|---|---|
| ran | $\frac{1}{4.0862} \approx 0.245$ |
| sat | $\frac{2.7183}{4.0862} \approx 0.665$ |
| park | $\frac{0.3679}{4.0862} \approx 0.090$ |

**Check.** $0.245 + 0.665 + 0.090 = 1.000$.

**Effect of the temperature.** With $\tau = 1$, *sat* would get $\frac{e^{0.5}}{e^{0} + e^{0.5} + e^{-0.5}}$. With $e^{0.5} \approx 1.6487$ and $e^{-0.5} \approx 0.6065$, the denominator is $1 + 1.6487 + 0.6065 = 3.2552$ and the probability $\frac{1.6487}{3.2552} \approx 0.5065$. A temperature below 1 sharpens the distribution: *sat* rises to 0.665 and *park* falls to 0.090.

**Result:** $P(\text{ran}) \approx 0.245$, $P(\text{sat}) \approx 0.665$, $P(\text{park}) \approx 0.09$

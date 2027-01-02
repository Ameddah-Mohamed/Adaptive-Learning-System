id: team-amani-fix-027
slot: AMA-C27
record_type: correction
task_type: multi_step_exercise
chapter: 10
lo_ids: ["10.2"]
topic: Temperature and Truncation (further structures)
structure: scaled logits, exponentials, sum, one division per token, check of the sum, then the tau = 1 value of the top token
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: scaled logits 0.5, 0.25, 0 give P(dog) ≈ 0.419, P(mat) ≈ 0.326, P(sat) ≈ 0.254
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [24, 25, 26]}]
original.id: v3-fin-decoding_x-17b72e6f
original.defects: ["no_computed_step"]
original.change: Wrote each scaled logit, exponential and division as its own step, checked that the probabilities add to 1, and compared the top token with tau = 1.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Show every computation (family decoding_x.temperature_dist).
# The question and the V3.1 answer are in shown/team-amani-fix-027.txt. The build step adds the question.

=== assistant ===
Temperature scaling divides each logit by $\tau$ and then applies the softmax: $P(w_i) = \frac{e^{z_i/\tau}}{\sum_j e^{z_j/\tau}}$. Here $\tau = 2$ and the logits are dog: 1, mat: 0.5, sat: 0.

**Step 1: divide the logits by $\tau$.**

$\frac{1}{2} = 0.5$, $\frac{0.5}{2} = 0.25$, $\frac{0}{2} = 0$

**Step 2: exponentiate.**

$e^{0.5} \approx 1.6487$, $e^{0.25} \approx 1.2840$, $e^{0} = 1$

**Step 3: the denominator.**

$1.6487 + 1.2840 + 1 = 3.9327$

**Step 4: one division per token.**

$P(\text{dog}) \approx \frac{1.6487}{3.9327} \approx 0.419$

$P(\text{mat}) \approx \frac{1.2840}{3.9327} \approx 0.326$

$P(\text{sat}) \approx \frac{1}{3.9327} \approx 0.254$

**Check.** $0.419 + 0.326 + 0.254 = 0.999$, which is 1 up to the rounding of the last digit.

**Effect of the temperature.** With $\tau = 1$, *dog* would get $\frac{e^{1}}{e^{1} + e^{0.5} + e^{0}}$. With $e^{1} \approx 2.7183$, the denominator is $2.7183 + 1.6487 + 1 = 5.3670$ and the probability $\frac{2.7183}{5.3670} \approx 0.5065$. The temperature 2 lowers it to 0.419 and moves the mass towards *mat* and *sat*.

**Result:** $P(\text{dog}) \approx 0.419$, $P(\text{mat}) \approx 0.326$, $P(\text{sat}) \approx 0.254$

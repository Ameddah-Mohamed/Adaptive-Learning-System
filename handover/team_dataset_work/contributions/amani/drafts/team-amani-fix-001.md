id: team-amani-fix-001
slot: AMA-C01
record_type: correction
task_type: calculation_mcq
chapter: 5
lo_ids: ["5.6"]
topic: Temperature-Scaled Softmax Probability
structure: formula, scale, exponentiate, sum, divide, then check the options
difficulty: intermediate
request_style: none
answer_key.type: choice
answer_key.choice: D
provenance.author: amani
provenance.created: 2026-12-29
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch05", "pdf_pages": [74, 75]}, {"doc": "ch10", "pdf_pages": [25, 26]}]
original.id: v3-bank-EX-DEC-TEMP-02
original.defects: ["formula_to_result", "no_computed_step"]
original.change: Wrote the temperature softmax formula, then every scaled logit, exponential, the sum and the division as separate steps, and explained why the other options are wrong.
verification.status: author_checked
verification.author_check: Recomputed every value with a small program, checked that the probabilities sum to 1, and compared the method with the cited slides.
verification.notes: Amani checked the original at 89c46bc. Codex edited the explanation after submission. Independent human review remains pending.

# TASK: Put the numbers into the formula first; show every computation (family EX-DEC-TEMP).
# The question and the V3.1 answer are in shown/team-amani-fix-001.txt. The build step adds the question.

=== assistant ===
With temperature, each logit is divided by $T$ before the softmax:

$$P(w_i) = \frac{e^{z_i/T}}{\sum_j e^{z_j/T}}$$

**Step 1: scale the logits by $T = 0.5$.**

$z_1/T = 2.0/0.5 = 4$

$z_2/T = 1.0/0.5 = 2$

$z_3/T = 0.0/0.5 = 0$

**Step 2: exponentiate each scaled logit.**

$e^{4} \approx 54.598$

$e^{2} \approx 7.3891$

$e^{0} = 1$

**Step 3: add them to get the denominator.**

$54.598 + 7.3891 + 1 \approx 62.987$

**Step 4: divide the value of token 1 by the sum.**

$P(w_1) \approx \frac{54.598}{62.987} \approx 0.8668$

**Check.** The other two tokens get $\frac{7.3891}{62.987} \approx 0.1173$ and $\frac{1}{62.987} \approx 0.0159$, and $0.8668 + 0.1173 + 0.0159 = 1$, as probabilities must.

A temperature below 1 makes the gaps between the logits larger (here 4, 2, 0 instead of 2, 1, 0), so the most likely token gains probability. The computed probability exceeds the 0.6935 in B. It also rules out A: 0.3333 is the uniform value $1/3$, which the softmax only approaches when $T$ is very large. The computed value is well below C: a value as close to 1 as 0.9999 would need $T$ much closer to 0.

**Correct Answer:** D. 0.8668

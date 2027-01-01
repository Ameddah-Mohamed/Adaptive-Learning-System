id: team-amani-fix-007
slot: AMA-C07
record_type: correction
task_type: calculation
chapter: 5
lo_ids: ["5.6"]
topic: Softmax
structure: formula, exponentials, sum, one division per class, check, then the predicted class
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: exponentials 4.4817, 7.3891, 20.0855 with sum 31.9563 give [0.1402, 0.2312, 0.6285]; the largest probability is class 2
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch05", "pdf_pages": [73, 74, 75]}]
original.id: v3-calc-softmax-d82b6d09
original.defects: ["no_computed_step"]
original.change: Wrote each exponential, the sum and the three divisions as separate steps, checked that the probabilities add to 1, and explained why the largest score gives the predicted class.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Show every computation (family softmax).
# The question and the V3.1 answer are in shown/team-amani-fix-007.txt. The build step adds the question.

=== assistant ===
The softmax turns $k$ scores into $k$ probabilities that add up to 1:

$$\text{softmax}(z)_i = \frac{e^{z_i}}{\sum_j e^{z_j}}$$

Here $z = [1.5, 2, 3]$, with the classes numbered 0, 1 and 2.

**Step 1: exponentiate each score.**

$e^{1.5} \approx 4.4817$

$e^{2} \approx 7.3891$

$e^{3} \approx 20.0855$

**Step 2: add them to get the denominator.**

$4.4817 + 7.3891 + 20.0855 \approx 31.9563$

**Step 3: divide each exponential by the sum.**

$P(0) \approx \frac{4.4817}{31.9563} \approx 0.1402$

$P(1) \approx \frac{7.3891}{31.9563} \approx 0.2312$

$P(2) \approx \frac{20.0855}{31.9563} \approx 0.6285$

**Check.** $0.1402 + 0.2312 + 0.6285 = 0.9999$, which is 1 up to the rounding of the last digit.

**Step 4: the predicted class.** The exponential grows with its argument, so the softmax keeps the order of the scores: the largest score, 3, gets the largest probability, 0.6285. The predicted class is therefore index 2.

**Result:** $[0.1402, 0.2312, 0.6285]$, class 2

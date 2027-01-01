id: team-amani-fix-024
slot: AMA-C24
record_type: correction
task_type: multi_step_exercise
chapter: 9
lo_ids: ["9.6"]
topic: Positional Encoding
structure: table with the frequency of each pair first, then angle, function and value for each dimension
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: angles 5 rad and 0.05 rad give (-0.959, 0.284, 0.05, 0.999) to three decimals
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [57, 61]}]
original.id: v3-prio-positional_v3-124c8918
original.defects: ["no_computed_step"]
original.change: Computed the frequency of each dimension pair first, then put the angle, the function and the value of every dimension in a table, with the quadrant of 5 rad and a small-angle check.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Show every computation (family positional_v3.values). Use another layout or route than in the first correction of this family.
# The question and the V3.1 answer are in shown/team-amani-fix-024.txt. The build step adds the question.

=== assistant ===
The encoding multiplies the position by a frequency that depends only on the dimension pair: $\theta_k = pos \cdot \omega_k$ with $\omega_k = 1 / 10000^{2k/d}$. The even dimension of a pair takes $\sin \theta_k$, the odd one $\cos \theta_k$. With $d = 4$ there are two pairs.

**Step 1: the two frequencies.** They are the same for every position.

$\omega_0 = \frac{1}{10000^{0}} = \frac{1}{1} = 1$

$\omega_1 = \frac{1}{10000^{0.5}} = \frac{1}{100} = 0.01$

**Step 2: the angles for $pos = 5$.**

$\theta_0 = 5 \times 1 = 5$ rad

$\theta_1 = 5 \times 0.01 = 0.05$ rad

**Step 3: the four dimensions.**

| dimension | pair | angle | function | value |
|---|---|---|---|---|
| 0 | $k = 0$ | 5 | sine | $\sin(5) \approx -0.9589$ |
| 1 | $k = 0$ | 5 | cosine | $\cos(5) \approx 0.2837$ |
| 2 | $k = 1$ | 0.05 | sine | $\sin(0.05) \approx 0.0500$ |
| 3 | $k = 1$ | 0.05 | cosine | $\cos(0.05) \approx 0.9988$ |

**Check.** The angle 5 rad lies between $3\pi/2 \approx 4.7124$ and $2\pi \approx 6.2832$, so its sine is negative and its cosine positive, as in the table. For the small angle, $\sin x \approx x$ gives 0.05 and $\cos x \approx 1 - x^2/2$ gives $1 - \frac{0.0025}{2} = 1 - 0.00125 = 0.99875$.

**Result:** $(-0.959, 0.284, 0.05, 0.999)$ to three decimals

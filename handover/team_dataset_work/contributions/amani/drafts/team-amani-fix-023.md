id: team-amani-fix-023
slot: AMA-C23
record_type: correction
task_type: multi_step_exercise
chapter: 9
lo_ids: ["9.6"]
topic: Positional Encoding
structure: angle of each dimension pair, then sine and cosine of each angle, with a small-angle check
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: angles 2 rad and 0.02 rad give (0.909, -0.416, 0.02, 1) to three decimals
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [57, 61]}]
original.id: v3-prio-positional_v3-0f37c94f
original.defects: ["no_computed_step"]
original.change: Computed the exponent, the denominator and the angle of each dimension pair, then each sine and cosine separately, with the quadrant of 2 rad and a small-angle check for 0.02 rad.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Show every computation (family positional_v3.values).
# The question and the V3.1 answer are in shown/team-amani-fix-023.txt. The build step adds the question.

=== assistant ===
With $d = 4$ there are two dimension pairs, $k = 0$ (dimensions 0 and 1) and $k = 1$ (dimensions 2 and 3). Both dimensions of a pair use the same angle $\theta_k = pos / 10000^{2k/d}$: the even one takes its sine, the odd one its cosine. Here $pos = 2$.

**Step 1: the angle of pair $k = 0$.**

$\frac{2 \cdot 0}{4} = 0$

$10000^{0} = 1$

$\theta_0 = \frac{2}{1} = 2$ rad

**Step 2: the angle of pair $k = 1$.**

$\frac{2 \cdot 1}{4} = \frac{2}{4} = 0.5$

$10000^{0.5} = 100$

$\theta_1 = \frac{2}{100} = 0.02$ rad

**Step 3: the four values.**

Dimension 0: $\sin(2) \approx 0.9093$

Dimension 1: $\cos(2) \approx -0.4161$

Dimension 2: $\sin(0.02) \approx 0.0200$

Dimension 3: $\cos(0.02) \approx 0.9998$

**Check.** The angle 2 rad lies between $\pi/2 \approx 1.5708$ and $\pi \approx 3.1416$, so its sine is positive and its cosine negative, as found. For the small angle 0.02 rad, $\sin x \approx x$ gives 0.02, and $\cos x \approx 1 - x^2/2$ gives $1 - \frac{0.0004}{2} = 1 - 0.0002 = 0.9998$. The first pair turns by 1 rad per position, the second by only 0.01 rad, so the two pairs tell positions apart on different scales.

**Result:** $(0.909, -0.416, 0.02, 1)$ to three decimals

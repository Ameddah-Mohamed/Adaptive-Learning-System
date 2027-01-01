id: team-amani-fix-018
slot: AMA-C18
record_type: correction
task_type: calculation_mcq
chapter: 9
lo_ids: ["9.2", "9.6"]
topic: Sinusoidal Positional Encoding
structure: simplify the formula for dimension 0 first, then the angle in radians and its sine, then each option traced to the value it computes
difficulty: intermediate
request_style: none
answer_key.type: choice
answer_key.choice: A
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [61]}]
original.id: v3-bank-EX-PE-02
original.defects: ["no_computed_step"]
original.change: Showed first that dimension 0 reduces to sin(pos) for any d_model, then computed the angle and its sine in radians, and traced each wrong option to the value it actually computes.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: Author check covers 84f8fb7. Codex edits await independent review.

# TASK: Show every computation (family EX-PE). Use another layout or route than in the first correction of this family.
# The question and the V3.1 answer are in shown/team-amani-fix-018.txt. The build step adds the question.

=== assistant ===
Start by simplifying the formula for the first dimension, $2i = 0$. Its exponent is $0 / 512 = 0$, and $10000^{0} = 1$. This holds for any $d_{\text{model}}$, so dimension 0 is simply

$$\text{PE}(pos, 0) = \sin\left(\frac{pos}{1}\right) = \sin(pos)$$

**The angle.** At $pos = 1$ the angle is $1 / 1 = 1$. The angle is in radians, not degrees.

**The sine.** $\sin(1) \approx 0.841471$.

In degrees, $\sin(1°)$ would be about 0.017452, which is not among the options. Dimension 0 has the fastest wave: its angle grows by one radian per position.

**Why the other options are wrong:**
- B, 0.420735, is $\sin(1)$ divided by 2. Nothing in the formula halves the sine; the 2 in $2i$ only numbers the dimension.
- C, 0.540302, is $\cos(1)$: the cosine formula, which belongs to the odd dimension $\text{PE}(1, 1)$.
- D, 1.000000, is the denominator $10000^{0}$, not the encoding. The first positive angle with sine 1 is $\pi/2 \approx 1.5708$ radians. That maximum repeats every $2\pi$ radians.

**Correct Answer:** A. 0.841471

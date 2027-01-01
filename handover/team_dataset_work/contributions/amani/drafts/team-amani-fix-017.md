id: team-amani-fix-017
slot: AMA-C17
record_type: correction
task_type: calculation_mcq
chapter: 9
lo_ids: ["9.2", "9.6"]
topic: Sinusoidal Positional Encoding
structure: exponent, denominator, angle and sine as separate steps, then each option traced to the value it computes
difficulty: intermediate
request_style: none
answer_key.type: choice
answer_key.choice: A
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [61]}]
original.id: v3-bank-EX-PE-01
original.defects: ["no_computed_step"]
original.change: Wrote the exponent, the denominator, the angle and the sine as separate steps, and traced each wrong option to the value it actually computes.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Show every computation (family EX-PE).
# The question and the V3.1 answer are in shown/team-amani-fix-017.txt. The build step adds the question.

=== assistant ===
The original Transformer adds a fixed position vector to each word embedding. Its even dimensions use a sine, $\text{PE}(pos, 2i) = \sin\left(pos / 10000^{2i/d_{\text{model}}}\right)$, and its odd dimensions use a cosine of the same angle. Here $pos = 0$, $2i = 0$ and $d_{\text{model}} = 512$.

**Step 1: the exponent.**

$2i / d_{\text{model}} = 0 / 512 = 0$

**Step 2: the denominator.**

$10000^{0} = 1$

**Step 3: the angle.**

$pos / 1 = 0 / 1 = 0$

**Step 4: the sine.**

$\sin(0) = 0$, so $\text{PE}(0, 0) = 0.000000$.

At position 0 every angle is 0, so every even (sine) dimension of the position vector is 0 and every odd (cosine) dimension is $\cos(0) = 1$.

**Why the other options are wrong:**
- B, 0.540302, is $\cos(1)$: the cosine formula of the odd dimensions, and at position 1 instead of 0.
- C, 1.000000, is $\cos(0)$, the value of the odd dimension $\text{PE}(0, 1)$. It is also the denominator $10000^{0}$, not the encoding.
- D, 0.841471, is $\sin(1)$: the value of this dimension at position 1, not at position 0.

**Correct Answer:** A. 0.000000

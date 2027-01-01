id: team-amani-fix-005
slot: AMA-C05
record_type: correction
task_type: multi_step_exercise
chapter: 7
lo_ids: ["7.2"]
topic: Perceptrons and the XOR Problem
structure: hidden units one by one (sum, then ReLU), then output sum and ReLU, then a general check
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: h1 = ReLU(-0.5) = 0, h2 = ReLU(1.5) = 1.5, output sum 0 - 1.5 - 1 = -2.5, so y = 0
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch07", "pdf_pages": [12, 20, 21]}]
original.id: v3-fin-perceptron-15456900
original.defects: ["packed_step"]
original.change: Split the hidden and output computations into separate steps, wrote the product -2 times h1 before the output sum, and added a check that y is 0 for every input.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Write the values between packed operations (family perceptron.xor_forward).
# The question and the V3.1 answer are in shown/team-amani-fix-005.txt. The build step adds the question.

=== assistant ===
Every unit here is a ReLU: $\mathrm{ReLU}(z) = \max(0, z)$ keeps a positive sum and turns a negative sum into 0. As in the XOR network of the slides, we first compute the hidden layer and then feed its values into the output unit.

**Step 1: hidden unit $h_1$.** Its sum is $x_1 - x_2$:

$z_1 = 0.5 - 1 = -0.5$

$h_1 = \mathrm{ReLU}(-0.5) = 0$, because the sum is negative.

**Step 2: hidden unit $h_2$.** Its sum is $x_1 + x_2$:

$z_2 = 0.5 + 1 = 1.5$

$h_2 = \mathrm{ReLU}(1.5) = 1.5$, because the sum is positive.

**Step 3: the output sum.** Put $h_1 = 0$ and $h_2 = 1.5$ into $-2h_1 - h_2 - 1$:

$-2 \cdot 0 = 0$

$z_y = 0 - 1.5 - 1 = -2.5$

**Step 4: the output.** $y = \mathrm{ReLU}(-2.5) = 0$.

**Check.** A ReLU never outputs a negative value, so $h_1 \ge 0$ and $h_2 \ge 0$. Both have negative weights in the output sum and the bias is $-1$, so the output sum is at most $-1$. This network therefore outputs $y = 0$ for every input, not only for this one.

**Result:** $h_1 = 0$, $h_2 = 1.5$, $y = 0$

id: team-amani-fix-003
slot: AMA-C03
record_type: correction
task_type: multi_step_exercise
chapter: 7
lo_ids: ["7.2"]
topic: Perceptrons and the XOR Problem
structure: rule, then one block per input (weighted inputs, sum, threshold), then name the function
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: AND: z = -1, 0, 0, 1 for (0,0), (0,1), (1,0), (1,1), and only z > 0 gives 1, so only (1,1) outputs 1
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch07", "pdf_pages": [15, 16, 18]}]
original.id: v3-fin-perceptron-78993377
original.defects: ["no_computed_step"]
original.change: Wrote the weighted inputs, the sum and the threshold decision for each of the four inputs as separate steps, and explained why a sum of exactly 0 gives 0.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Show every computation (family perceptron.gate).
# The question and the V3.1 answer are in shown/team-amani-fix-003.txt. The build step adds the question.

=== assistant ===
A perceptron computes the weighted sum $z = w_1x_1 + w_2x_2 + b$ and outputs $y = 1$ only if $z > 0$; otherwise it outputs $y = 0$. It has no other activation function. The threshold is strict, so a sum of exactly 0 gives 0.

With $w_1 = w_2 = 1$ and $b = -1$, we compute $z$ for each of the four inputs.

**Input (0, 0).**

$w_1x_1 = 1 \cdot 0 = 0$ and $w_2x_2 = 1 \cdot 0 = 0$

$z = 0 + 0 - 1 = -1$

$-1$ is not above 0, so $y = 0$.

**Input (0, 1).**

$w_1x_1 = 1 \cdot 0 = 0$ and $w_2x_2 = 1 \cdot 1 = 1$

$z = 0 + 1 - 1 = 0$

The sum is exactly 0, which is not above 0, so $y = 0$.

**Input (1, 0).**

$w_1x_1 = 1 \cdot 1 = 1$ and $w_2x_2 = 1 \cdot 0 = 0$

$z = 1 + 0 - 1 = 0$

Again the sum is exactly 0, so $y = 0$.

**Input (1, 1).**

$w_1x_1 = 1 \cdot 1 = 1$ and $w_2x_2 = 1 \cdot 1 = 1$

$z = 1 + 1 - 1 = 1$

$1 > 0$, so $y = 1$.

**Which function?** The output is 1 only when both inputs are 1, which is the AND function. These are the weights of the AND perceptron in the slides. The bias $-1$ works as a threshold: one active input raises the sum only to 0, which is not enough, so both inputs must be active.

**Result:** Outputs (0,0) → 0, (0,1) → 0, (1,0) → 0, (1,1) → 1: the AND function

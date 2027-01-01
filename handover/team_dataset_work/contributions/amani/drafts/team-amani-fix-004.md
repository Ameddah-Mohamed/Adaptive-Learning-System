id: team-amani-fix-004
slot: AMA-C04
record_type: correction
task_type: calculation_mcq
chapter: 7
lo_ids: ["7.2"]
topic: Perceptrons and the XOR Problem
structure: table of weighted inputs, sums and outputs for the four inputs, then every option checked
difficulty: beginner
request_style: none
answer_key.type: choice
answer_key.choice: B
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch07", "pdf_pages": [15, 16, 18]}]
original.id: v3-fin-perceptron-0b0ac76f
original.defects: ["no_computed_step", "unclear_question"]
original.change: Replaced the bullet list by a table of weighted inputs, sums and outputs for all four inputs, and ruled out each wrong option with the sum that contradicts it.
original.question_changed: Options A and B gave the same outputs and the same function (OR), so two options were correct. A now gives the outputs of the threshold z >= 1, a real error, and B stays the key. All four options now start with the same input pair.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: Author check covers 84f8fb7. Codex edits await independent review.

# TASK: Show every computation (family perceptron.gate). Use another layout or route than in the first correction of this family. Options A and B of this question are the same function. Change the wrong one into a real error, and give the reason in original.question_changed.
# The question and the V3.1 answer are in shown/team-amani-fix-004.txt. The build step adds the question.

=== user ===
A perceptron with weights $w_1 = 2$, $w_2 = 0.5$ and bias $b = 0$ outputs 1 if $w_1x_1 + w_2x_2 + b > 0$ and 0 otherwise. Compute its output for the four binary inputs and say which logical function it computes.

A. (0,0) → 0, (0,1) → 0, (1,0) → 1, (1,1) → 1: the output copies x1
B. (0,0) → 0, (0,1) → 1, (1,0) → 1, (1,1) → 1: the OR function
C. (0,0) → 1, (0,1) → 1, (1,0) → 1, (1,1) → 1: none of AND, OR, NAND, NOR
D. (0,0) → 1, (0,1) → 0, (1,0) → 0, (1,1) → 0: the NOR function

=== assistant ===
The perceptron outputs 1 only when its weighted sum $z = w_1x_1 + w_2x_2 + b$ is strictly positive. With $w_1 = 2$, $w_2 = 0.5$ and $b = 0$, the table works through all four inputs:

| $x_1$ | $x_2$ | $w_1x_1$ | $w_2x_2$ | $z$ | $z > 0$? | $y$ |
|---|---|---|---|---|---|---|
| 0 | 0 | $2 \cdot 0 = 0$ | $0.5 \cdot 0 = 0$ | $0 + 0 + 0 = 0$ | no | 0 |
| 0 | 1 | $2 \cdot 0 = 0$ | $0.5 \cdot 1 = 0.5$ | $0 + 0.5 + 0 = 0.5$ | yes | 1 |
| 1 | 0 | $2 \cdot 1 = 2$ | $0.5 \cdot 0 = 0$ | $2 + 0 + 0 = 2$ | yes | 1 |
| 1 | 1 | $2 \cdot 1 = 2$ | $0.5 \cdot 1 = 0.5$ | $2 + 0.5 + 0 = 2.5$ | yes | 1 |

The output is 0 only for (0, 0) and 1 as soon as one input is 1, which is the OR function. With a bias of 0, each positive weight is enough on its own to make $z$ positive. The smaller weight 0.5 makes $z$ smaller, but not zero or negative.

**Why the other options are wrong:**
- A would come from firing only when $z \ge 1$: then the input (0, 1), with $z = 0.5$, would give 0. The rule is $z > 0$, and $0.5 > 0$, so (0, 1) gives 1.
- C fires on (0, 0) as well. That would need a sum of exactly 0 to count as firing ($z \ge 0$). The threshold is strict, so $z = 0$ gives 0.
- D is NOR, the reverse of the correct outputs: it gives 1 where $z \le 0$ and 0 where $z > 0$. The unit fires when the sum is positive, not when it is negative or zero.

**Correct Answer:** B. (0,0) → 0, (0,1) → 1, (1,0) → 1, (1,1) → 1: the OR function

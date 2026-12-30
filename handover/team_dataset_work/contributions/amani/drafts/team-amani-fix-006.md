id: team-amani-fix-006
slot: AMA-C06
record_type: correction
task_type: multi_step_exercise
chapter: 7
lo_ids: ["7.2"]
topic: Perceptrons and the XOR Problem
structure: table with one row per unit (substitution, sum, ReLU), then the ReLU(0) case and a general check
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: h1 = ReLU(2) = 2, h2 = ReLU(0) = 0, output sum -2 - 0 = -2, so y = 0
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch07", "pdf_pages": [12, 20, 21]}]
original.id: v3-fin-perceptron-721dfe2a
original.defects: ["packed_step"]
original.change: Put each unit in a table row with the substitution, the sum and the ReLU value, explained that ReLU of exactly 0 is 0, and added a check that y is 0 for every input.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Write the values between packed operations (family perceptron.xor_forward). Use another layout or route than in the first correction of this family.
# The question and the V3.1 answer are in shown/team-amani-fix-006.txt. The build step adds the question.

=== assistant ===
Each unit adds up its inputs and then applies $\mathrm{ReLU}(z) = \max(0, z)$. The hidden units read $x = (1, 0)$; the output unit reads the two hidden values. The table shows each unit in the order in which it is computed:

| unit | sum with the numbers put in | value of the sum | after ReLU |
|---|---|---|---|
| $h_1$ | $x_1 + x_2 + 1 = 1 + 0 + 1$ | $2$ | $\mathrm{ReLU}(2) = 2$ |
| $h_2$ | $x_1 - x_2 - 1 = 1 - 0 - 1$ | $0$ | $\mathrm{ReLU}(0) = 0$ |
| $y$ | $-h_1 - h_2 = -2 - 0$ | $-2$ | $\mathrm{ReLU}(-2) = 0$ |

The sums in the second column, written out:

$1 + 0 + 1 = 2$

$1 - 0 - 1 = 0$

$-2 - 0 = -2$

The second hidden unit lands exactly on the boundary: its sum is 0, and $\mathrm{ReLU}(0) = 0$, so it passes nothing on. The output sum uses only $h_1 = 2$ and is negative, so the output unit is silent.

**Check.** ReLU outputs are never negative, and the output unit gives both of them the weight $-1$ with no bias. Its sum $-h_1 - h_2$ is therefore never above 0, so this network outputs $y = 0$ for every input.

**Result:** $h_1 = 2$, $h_2 = 0$, $y = 0$

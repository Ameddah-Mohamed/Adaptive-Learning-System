id: team-amani-ext-028
slot: AMA-E28
record_type: extension
task_type: tutoring_dialogue
chapter: 7
lo_ids: ["7.3"]
topic: Feedforward networks: notation, layers, softmax output, parameter counts
structure: tutoring_dialogue:wrong_method
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 43
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch07", "pdf_pages": [4, 5, 33, 34, 35]}]
dialogue.student_state: wrong_method
dialogue.misconception: Counts only the weight matrices of a feedforward network and forgets the bias of every hidden and output unit.
dialogue.depends_on_earlier_turn: The tutor's last answer adds the biases to the two weight counts (20 and 15) the student gave in turn 1.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student shows work with a wrong idea. Name the idea, ask a question that exposes it, let the student repair the work, then confirm.

=== user ===
feedforward net: 4 inputs, one hidden layer of 5 units, 3 output units with softmax. number of parameters: W is 4×5 = 20, U is 5×3 = 15, so 35. right?

=== assistant ===
Your two weight matrices are right: 20 and 15 entries. But the count is not complete.

Look at a single hidden unit: it computes $z = w \cdot x + b$, then applies its activation. Which number in that formula is learned but is not in your 20?

=== user ===
the bias b. so every hidden unit has one more parameter, 5 more. do the output units have biases too? and the softmax?

=== assistant ===
Yes, every unit that computes a weighted sum has its own bias, so the output units have one each as well. The softmax has no parameters: it only normalises the outputs.

On the slides the biases are sometimes hidden by a notation trick: a constant input $x_0 = 1$ is added, and the bias becomes one more weight. The count is the same either way. Now give the total for each layer.

=== user ===
hidden: 20 + 5 = 25. output: 15 + 3 = 18. total 43

=== assistant ===
Correct:

- hidden layer: $4 \times 5 + 5 = 20 + 5 = 25$
- output layer: $5 \times 3 + 3 = 15 + 3 = 18$
- total: $25 + 18 = 43$

A quick check for any layer: (inputs + 1) × units. Here $(4 + 1) \times 5 = 25$ and $(5 + 1) \times 3 = 18$, where the +1 is the bias input.

**Result:** the network has 43 parameters

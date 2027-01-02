id: team-amani-ext-023
slot: AMA-E23
record_type: extension
task_type: tutoring_dialogue
chapter: 5
lo_ids: ["5.4"]
topic: Gradient descent / SGD: gradient of LR, learning rate, worked update, mini-batches
structure: tutoring_dialogue:stuck
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: w1 = 0.4, w2 = -1.05, b = -0.05; the prediction drops from 0.5 to about 0.426, towards y = 0.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch05", "pdf_pages": [47, 54, 56, 57]}]
dialogue.student_state: stuck
dialogue.misconception: 
dialogue.depends_on_earlier_turn: The tutor uses the prediction 0.5 that the student found in turn 2 and the gradient of turn 3 to finish the update.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student does not know how to start or go on. Give hints that become stronger; the result comes only in the last answer.

=== user ===
one SGD step for logistic regression: x = (2, 1), true y = 0, weights w = (0.5, -1), b = 0, learning rate 0.1. i dont know where to start with the gradient

=== assistant ===
The gradient depends on how wrong the model is, so start with the forward pass. Compute $z = w_1 x_1 + w_2 x_2 + b$ and then the prediction $\hat{y} = \sigma(z)$. What do you get?

=== user ===
z = 0.5×2 + (-1)×1 + 0 = 1 - 1 = 0, and sigmoid of 0 is 0.5

=== assistant ===
Right: the model is undecided, $\hat{y} = 0.5$, but the true label is 0.

For logistic regression with the cross-entropy loss, the gradient has a simple form. For each weight, $\frac{\partial L}{\partial w_j} = (\hat{y} - y)\, x_j$, and for the bias, $\frac{\partial L}{\partial b} = \hat{y} - y$. Compute the error $\hat{y} - y$ first, then the three partial derivatives.

=== user ===
error is 0.5 - 0 = 0.5. so dw1 = 0.5×2 = 1, dw2 = 0.5×1 = 0.5, db = 0.5. now what, do i add them?

=== assistant ===
Your gradient is right. You do not add it: gradient descent moves **against** the gradient, so each parameter becomes $\theta - \eta \cdot \text{gradient}$:

- $w_1 = 0.5 - 0.1 \times 1 = 0.4$
- $w_2 = -1 - 0.1 \times 0.5 = -1.05$
- $b = 0 - 0.1 \times 0.5 = -0.05$

Check that the step helped. With the new parameters, $0.4 \times 2 = 0.8$ and $-1.05 \times 1 = -1.05$, so $z = 0.8 - 1.05 - 0.05 = -0.3$, and $\sigma(-0.3) \approx 0.426$. The prediction moved from 0.5 towards the true label 0.

**Result:** after one step, $w = (0.4, -1.05)$ and $b = -0.05$

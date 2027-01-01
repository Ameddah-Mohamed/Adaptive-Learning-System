id: team-amani-ext-027
slot: AMA-E27
record_type: extension
task_type: tutoring_dialogue
chapter: 7
lo_ids: ["7.6"]
topic: Training: loss, computation graphs, chain rule, backpropagation
structure: tutoring_dialogue:stuck
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: dL/dc = 5, dL/da = -3, dL/db = -6 for L = c(a + 2b) at a = 1, b = 2, c = -3.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch07", "pdf_pages": [67, 71, 72, 74, 75]}]
dialogue.student_state: stuck
dialogue.misconception: 
dialogue.depends_on_earlier_turn: The tutor uses the forward values d = 4, e = 5, L = -15 from turn 2 and the local derivatives from turn 3.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student does not know how to start or go on. Give hints that become stronger; the result comes only in the last answer.

=== user ===
computation graph: d = 2b, e = a + d, L = c·e, with a = 1, b = 2, c = -3. i need dL/da, dL/db and dL/dc with backprop but i dont get how to go backwards

=== assistant ===
Backpropagation needs the values of every node first, so begin with the forward pass: compute $d$, $e$ and $L$ from left to right. What do you get?

=== user ===
d = 2×2 = 4, e = 1 + 4 = 5, L = -3 × 5 = -15

=== assistant ===
Right. Now go backwards, one node at a time. Each node only needs its **local** derivatives, the derivatives of its own operation with respect to its inputs:

- $L = c \cdot e$: what are $\frac{\partial L}{\partial c}$ and $\frac{\partial L}{\partial e}$?
- $e = a + d$: what are $\frac{\partial e}{\partial a}$ and $\frac{\partial e}{\partial d}$?
- $d = 2b$: what is $\frac{\partial d}{\partial b}$?

Use the values of your forward pass where they are needed.

=== user ===
dL/dc = e = 5, dL/de = c = -3. de/da = 1, de/dd = 1. dd/db = 2. but how do i get dL/da from these?

=== assistant ===
All five local derivatives are right. The chain rule joins them: the derivative of $L$ with respect to a node is the product of the local derivatives along the path from $L$ to that node.

- $\frac{\partial L}{\partial c} = e = 5$, directly.
- $\frac{\partial L}{\partial a} = \frac{\partial L}{\partial e} \cdot \frac{\partial e}{\partial a} = -3 \times 1 = -3$
- $\frac{\partial L}{\partial b} = \frac{\partial L}{\partial e} \cdot \frac{\partial e}{\partial d} \cdot \frac{\partial d}{\partial b} = -3 \times 1 \times 2 = -6$

This is why the graph is useful: $\frac{\partial L}{\partial e} = -3$ is computed once and reused for both $a$ and $b$. Check one: if $b$ grows by 0.01, $d$ grows by 0.02, $e$ by 0.02, and $L$ changes by $-3 \times 0.02 = -0.06$, which is $-6$ times 0.01.

**Result:** $\frac{\partial L}{\partial a} = -3$, $\frac{\partial L}{\partial b} = -6$, $\frac{\partial L}{\partial c} = 5$

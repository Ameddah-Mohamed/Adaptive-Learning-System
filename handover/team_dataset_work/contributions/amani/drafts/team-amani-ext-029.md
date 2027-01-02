id: team-amani-ext-029
slot: AMA-E29
record_type: extension
task_type: tutoring_dialogue
chapter: 8
lo_ids: ["8.5"]
topic: LSTM gates and cell state; vanishing gradients (GRU only in Lab 7, not slides)
structure: tutoring_dialogue:stuck
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: c_t = 0.9 × 2 + 0.2 × (-0.5) = 1.7; h_t = 0.6 × tanh(1.7) ≈ 0.561.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [30, 31, 32, 33]}]
dialogue.student_state: stuck
dialogue.misconception: 
dialogue.depends_on_earlier_turn: The tutor uses the student's description of the gates in turn 2 and the two products from turn 3 to finish the cell state and the output.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student does not know how to start or go on. Give hints that become stronger; the result comes only in the last answer.

=== user ===
one LSTM step with single numbers: forget gate f = 0.9, previous cell c = 2, input gate i = 0.2, candidate g = -0.5, output gate o = 0.6. i need the new cell state and h. i don't understand what each gate does

=== assistant ===
The gates are numbers between 0 and 1 (they come from a sigmoid), and each one multiplies something, like a dial between "block" and "let through". The slides describe the LSTM as solving two problems: removing information from the context that is no longer needed, and adding information that is likely to be needed later.

Which of the gates you were given removes information from the old cell state, and which one decides how much new information is added?

=== user ===
forget gate removes stuff from the old c, input gate adds new stuff from g? and output gate is for h

=== assistant ===
Exactly. So the new cell state has two parts:

- what is **kept** of the old cell: $f \times c_{t-1}$;
- what is **added**: $i \times g$.

Compute these two products. The new cell state is their sum.

=== user ===
kept = 0.9 × 2 = 1.8. added = 0.2 × -0.5 = -0.1. so c = 1.7?

=== assistant ===
Yes: $c_t = 1.8 + (-0.1) = 1.7$. Most of the old memory survives because $f = 0.9$, and only a little new information comes in because $i = 0.2$.

The output gate does not change the cell; it decides how much of it to show. The hidden state is $h_t = o \times \tanh(c_t)$:

$\tanh(1.7) \approx 0.9354$

$h_t \approx 0.6 \times 0.9354 \approx 0.561$

The cell state is carried forward mostly by multiplication with $f$ and addition, which is also why gradients can travel back through many steps when $f$ is close to 1.

**Result:** $c_t = 1.7$ and $h_t \approx 0.561$

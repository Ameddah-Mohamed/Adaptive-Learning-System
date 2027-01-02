id: team-amani-ext-030
slot: AMA-E30
record_type: extension
task_type: tutoring_dialogue
chapter: 8
lo_ids: ["8.1"]
topic: RNN recurrence, inference, unrolling, training (BPTT)
structure: tutoring_dialogue:wrong_method
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: h1 ≈ 0.7616, h2 ≈ 0.3634, h3 ≈ 0.9749: each step uses U h_{t-1} as well as W x_t.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [5, 6, 7, 9]}]
dialogue.student_state: wrong_method
dialogue.misconception: Computes each hidden state from the current input only, leaving out the recurrent term U h_{t-1}, as if the RNN were a feedforward network applied to each word.
dialogue.depends_on_earlier_turn: The tutor's question compares with the student's h2 = 0 from turn 1, and the last answer checks the corrected values the student computed in turn 3.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student shows work with a wrong idea. Name the idea, ask a question that exposes it, let the student repair the work, then confirm.

=== user ===
RNN with h_t = tanh(U h_{t-1} + W x_t), U = 0.5, W = 1, h_0 = 0, inputs x = 1, 0, 2. i got h1 = tanh(1) = 0.7616, h2 = tanh(0) = 0, h3 = tanh(2) = 0.9640. is that right?

=== assistant ===
Your $h_1$ is right. But look at how you got $h_2$: you used only $W x_2 = 0$. What happened to the term $U h_{t-1}$?

A test: suppose the first input were 5 instead of 1. Would your $h_2$ and $h_3$ change? Should they, in a network that is meant to remember earlier words?

=== user ===
no, mine wouldnt change at all, h2 and h3 only see their own input. but the RNN should remember. so for h2 i need 0.5 × h1 too?

=== assistant ===
Yes. The slides say it: the hidden layer from the previous step is part of the input, and that is what gives the network its memory. Without $U h_{t-1}$ each step is a separate feedforward network.

Recompute $h_2$ with $U h_1 + W x_2$, then $h_3$ with your new $h_2$. Keep four decimals.

=== user ===
h2 = tanh(0.5 × 0.7616 + 0) = tanh(0.3808) = 0.3634. h3 = tanh(0.5 × 0.3634 + 2) = tanh(2.1817) = 0.9749

=== assistant ===
All three are now right:

- $h_1 = \tanh(1) \approx 0.7616$
- $h_2 = \tanh(0.5 \times 0.7616 + 0) = \tanh(0.3808) \approx 0.3634$
- $h_3 = \tanh(0.5 \times 0.3634 + 2) = \tanh(2.1817) \approx 0.9749$

Compare with your first try: $h_2$ is 0.3634 instead of 0, because the first word still has an effect at step 2 although $x_2 = 0$. The same $U$ and $W$ are used at every step; only $h$ changes.

**Result:** $h_1 \approx 0.7616$, $h_2 \approx 0.3634$, $h_3 \approx 0.9749$

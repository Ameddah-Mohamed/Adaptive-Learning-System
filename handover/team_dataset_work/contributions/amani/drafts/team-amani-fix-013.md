id: team-amani-fix-013
slot: AMA-C13
record_type: correction
task_type: multi_step_exercise
chapter: 8
lo_ids: ["8.3"]
topic: RNNs for Sequence Labeling and Classification
structure: table with one row per time step (products, sum, tanh), then the tagger at t = 2 through the sigmoid
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: h1 ≈ tanh(1.1) ≈ 0.800, h2 ≈ tanh(-0.0995) ≈ -0.0992, h3 ≈ tanh(2.0008) ≈ 0.964; the tagger reads h2, so P = sigmoid(1.5 h2 - 0.5) ≈ sigmoid(-0.649) ≈ 0.343
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [6, 7, 19]}]
original.id: v3-fin-rnn_seq-3134577a
original.defects: ["packed_step"]
original.change: Put the products, the sum and the tanh of each time step in a table, and split the sigmoid at step 2 into its exponential, sum and division.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: The last line gives more digits than the original answer (0.0992 instead of 0.099); the original was not wrong, only coarser, so no wrong_answer defect. Author check covers 84f8fb7. Codex edits await independent review.

# TASK: Write the values between packed operations (family rnn_seq.forward). Use another layout or route than in the first correction of this family.
# The question and the V3.1 answer are in shown/team-amani-fix-013.txt. The build step adds the question.

=== assistant ===
The RNN computes $a_t = w x_t + u h_{t-1} + b$ and then $h_t = \tanh(a_t)$, with the same $w = 1$, $u = 1$, $b = 0.1$ at every step. Each row uses the preceding hidden state. Keep full precision between rows. In particular, $h_1 \approx 0.800499$ rounds to 0.800 at three decimal places.

| $t$ | $x_t$ | $w x_t$ | $u h_{t-1}$ | $a_t$ | $h_t$ |
|---|---|---|---|---|---|
| 1 | 1 | $1 \cdot 1 = 1$ | $1 \cdot 0 = 0$ | $1 + 0 + 0.1 = 1.1$ | $\tanh(1.1) \approx 0.800499$ |
| 2 | $-1$ | $1 \cdot (-1) = -1$ | $1 \cdot 0.800499 = 0.800499$ | $-1 + 0.800499 + 0.1 \approx -0.099501$ | $\tanh(-0.099501) \approx -0.09917$ |
| 3 | 2 | $1 \cdot 2 = 2$ | $1 \cdot (-0.09917) = -0.09917$ | $2 + (-0.09917) + 0.1 \approx 2.00083$ | $\tanh(2.00083) \approx 0.96409$ |

At step 2 the input $-1$ almost cancels the memory $0.800499$ of step 1, so $a_2$ and $h_2$ are close to 0. For a small argument, $\tanh$ is close to the argument itself.

**The tagger at step $t = 2$.** In sequence labelling, each step gets its own label from its own hidden state, so the probability at $t = 2$ reads $h_2$. Write $P_2$ for the probability of tag 1 at step 2.

$v h_2 + c \approx 1.5 \cdot (-0.09917) - 0.5 \approx -0.6488$

$P_2 \approx \sigma(-0.6488) = \frac{1}{1 + e^{0.6488}}$

$e^{0.6488} \approx 1.9132$

$1 + 1.9132 = 2.9132$

$P_2 \approx \frac{1}{2.9132} \approx 0.3433$

Here $h_2$ is nearly 0, so the probability is set mainly by the bias $c = -0.5$, which keeps it below one half.

**Result:** $h \approx (0.800, -0.0992, 0.964)$, $P \approx 0.343$

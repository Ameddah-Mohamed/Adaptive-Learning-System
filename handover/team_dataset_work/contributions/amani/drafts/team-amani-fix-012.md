id: team-amani-fix-012
slot: AMA-C12
record_type: correction
task_type: multi_step_exercise
chapter: 8
lo_ids: ["8.3"]
topic: RNNs for Sequence Labeling and Classification
structure: one block per time step (two products, sum, tanh) with five significant digits, then the tagger at t = 2 through the sigmoid
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: h1 ≈ tanh(-0.9) ≈ -0.716, h2 ≈ tanh(-1.258) ≈ -0.851, h3 ≈ tanh(0.1747) ≈ 0.173; the tagger reads h2, so P = sigmoid(1.5 h2) ≈ sigmoid(-1.276) ≈ 0.218
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [6, 7, 19]}]
original.id: v3-fin-rnn_seq-04506c1f
original.defects: ["packed_step"]
original.change: Wrote both products, the sum and the tanh of each step separately with five significant digits, and split the sigmoid into its exponential, sum and division.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: Author check covers 84f8fb7. Codex edits await independent review.

# TASK: Write the values between packed operations (family rnn_seq.forward).
# The question and the V3.1 answer are in shown/team-amani-fix-012.txt. The build step adds the question.

=== assistant ===
At every step the RNN uses the same $w$, $u$ and $b$: it multiplies the new input by $w$, the previous state by $u$, adds the bias, and applies $\tanh$. The calculations use unrounded states. The displayed states show five significant digits.

**Step $t = 1$** ($x_1 = 2$, $h_0 = 0$).

$w x_1 = -0.5 \cdot 2 = -1$

$u h_0 = 0.5 \cdot 0 = 0$

$a_1 = -1 + 0 + 0.1 = -0.9$

$h_1 = \tanh(-0.9) \approx -0.71630$

**Step $t = 2$** ($x_2 = 2$).

$w x_2 = -0.5 \cdot 2 = -1$

$u h_1 \approx 0.5 \cdot (-0.71630) = -0.35815$

$a_2 \approx -1 + (-0.35815) + 0.1 = -1.25815$

$h_2 \approx \tanh(-1.25815) \approx -0.85055$

**Step $t = 3$** ($x_3 = -1$).

$w x_3 = -0.5 \cdot (-1) = 0.5$

$u h_2 \approx 0.5 \cdot (-0.85055) = -0.425275$

$a_3 \approx 0.5 + (-0.425275) + 0.1 = 0.174725$

$h_3 \approx \tanh(0.174725) \approx 0.17297$

**The tagger at step $t = 2$.** A sequence labeller gives each step its own label from that step's own hidden state, so the probability at $t = 2$ uses $h_2$, not the last state $h_3$. Write $P_2$ for the probability of tag 1 at step 2.

$v h_2 + c \approx 1.5 \cdot (-0.85055) + 0 \approx -1.27583$

$P_2 \approx \sigma(-1.27583) = \frac{1}{1 + e^{1.27583}}$

$e^{1.27583} \approx 3.5817$

$1 + 3.5817 = 4.5817$

$P_2 \approx \frac{1}{4.5817} \approx 0.21826$

The negative state $h_2$ pushes the probability of tag 1 below one half.

**Result:** $h \approx (-0.716, -0.851, 0.173)$, $P \approx 0.218$

id: team-amani-fix-008
slot: AMA-C08
record_type: correction
task_type: calculation_mcq
chapter: 8
lo_ids: ["8.5"]
topic: LSTM Cell Parameter Counting
structure: shape of one gate block, its three parts, times four, then each wrong option recomputed
difficulty: intermediate
request_style: none
answer_key.type: choice
answer_key.choice: A
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [5, 31, 32, 33]}]
original.id: v3-bank-EX-LSTM-PARAM-01
original.defects: ["packed_step"]
original.change: Wrote the input matrix, the recurrent matrix and the bias of one block as separate products before their sum, and recomputed each wrong option with numbers.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: Author check covers 84f8fb7. Codex edits await independent review.

# TASK: Write the values between packed operations (family EX-LSTM-PARAM).
# The question and the V3.1 answer are in shown/team-amani-fix-008.txt. The build step adds the question.

=== assistant ===
An LSTM layer has four blocks of the same shape: the forget gate, the input gate, the output gate and the candidate cell state. Each block is a feedforward layer that reads the current input $x_t$ (size 128) and the previous hidden state $h_{t-1}$ (size 256) and produces 256 values. So each block has an input matrix of shape $256 \times 128$, a recurrent matrix of shape $256 \times 256$ and a bias vector of size 256.

**Step 1: the input matrix of one block.**

$256 \times 128 = 32{,}768$

**Step 2: the recurrent matrix of one block.**

$256 \times 256 = 65{,}536$

**Step 3: one block, with its bias of 256.**

$32{,}768 + 65{,}536 + 256 = 98{,}560$

**Step 4: the four blocks.**

$4 \times 98{,}560 = 394{,}240$

The weights are shared across time steps, so the count does not depend on the length of the sequence.

**Why the other options are wrong:**
- B, 295,680: $3 \times 98{,}560 = 295{,}680$. This counts the three gates but forgets the candidate cell state, which has its own weights and bias.
- C, 98,560: this is one block only. It is the size of a simple RNN layer with the same input and hidden sizes, not of an LSTM.
- D, 393,216: $4 \times (32{,}768 + 65{,}536) = 4 \times 98{,}304 = 393{,}216$. This leaves out the biases, but the question gives each gate a bias vector, which adds $4 \times 256 = 1{,}024$ parameters.

**Correct Answer:** A. 394,240

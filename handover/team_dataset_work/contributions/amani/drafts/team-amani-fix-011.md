id: team-amani-fix-011
slot: AMA-C11
record_type: correction
task_type: calculation
chapter: 8
lo_ids: ["8.5"]
topic: RNN and LSTM Parameters
structure: table of the three parameter blocks (W, U, b) with shapes and counts, sum, then comparison with an LSTM and PyTorch
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 328192
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [5, 6, 7]}]
original.id: v3-calc-rnn_params-3777ddb7
original.defects: ["packed_step"]
original.change: Listed W, U and b with their shapes and counts in a table before the sum, and compared the total with an LSTM of the same sizes and with the PyTorch count.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Write the values between packed operations (family rnn_params). Use another layout or route than in the first correction of this family.
# The question and the V3.1 answer are in shown/team-amani-fix-011.txt. The build step adds the question.

=== assistant ===
A simple RNN computes its hidden state as $h_t = g(U h_{t-1} + W x_t + b)$. Its trainable parameters are the input matrix $W$, the recurrent matrix $U$ and the bias $b$. With input size 128 and hidden size 512:

| block | role | shape | parameters |
|---|---|---|---|
| $W$ | reads the input $x_t$ | $512 \times 128$ | $512 \times 128 = 65{,}536$ |
| $U$ | reads the previous state $h_{t-1}$ | $512 \times 512$ | $512 \times 512 = 262{,}144$ |
| $b$ | bias | $512$ | $512$ |

Adding the last column:

$65{,}536 + 262{,}144 + 512 = 328{,}192$

The same $W$, $U$ and $b$ are used at every time step, so the count does not depend on the length of the sequence. An output layer on top of the hidden states would have its own weights and is not part of this count.

**Comparison.** A simple RNN has one such transformation. An LSTM with the same sizes has four (three gates and the candidate cell state), so it would have $4 \times 328{,}192 = 1{,}312{,}768$ parameters.

**A note on PyTorch.** `nn.RNN` keeps two bias vectors instead of one, so it reports $328{,}192 + 512 = 328{,}704$. The question asks for one bias vector.

**Result:** $328{,}192$

id: team-amani-fix-010
slot: AMA-C10
record_type: correction
task_type: calculation
chapter: 8
lo_ids: ["8.5"]
topic: RNN and LSTM Parameters
structure: shape of one transformation, its three parts, times four, then the PyTorch variant
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 1312768
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [5, 7, 31, 32]}]
original.id: v3-calc-rnn_params-34a529f4
original.defects: ["packed_step"]
original.change: Wrote the input matrix, the recurrent matrix and the bias of one transformation as separate steps before their sum, and gave the PyTorch count with its own computation.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Write the values between packed operations (family rnn_params).
# The question and the V3.1 answer are in shown/team-amani-fix-010.txt. The build step adds the question.

=== assistant ===
An LSTM has four transformations of the same shape: the forget, input and output gates and the candidate cell state. Each one maps the input $x_t$ (size $d_x = 128$) and the previous hidden state $h_{t-1}$ (size $d_h = 512$) to $d_h = 512$ values.

**Step 1: the input matrix of one transformation** ($d_x \times d_h$).

$128 \times 512 = 65{,}536$

**Step 2: the recurrent matrix of one transformation** ($d_h \times d_h$).

$512 \times 512 = 262{,}144$

**Step 3: one transformation, with its bias of 512.**

$65{,}536 + 262{,}144 + 512 = 328{,}192$

**Step 4: the four transformations of the LSTM.**

$4 \times 328{,}192 = 1{,}312{,}768$

The same matrices are used at every time step, so the count does not depend on the length of the sequence.

**A note on PyTorch.** `nn.LSTM` keeps two bias vectors per transformation instead of one. That adds $4 \times 512 = 2{,}048$ parameters, so PyTorch reports $1{,}312{,}768 + 2{,}048 = 1{,}314{,}816$. The question asks for one bias vector per transformation.

**Result:** $1{,}312{,}768$

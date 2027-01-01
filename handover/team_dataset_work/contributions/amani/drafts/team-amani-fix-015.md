id: team-amani-fix-015
slot: AMA-C15
record_type: correction
task_type: multi_step_exercise
chapter: 8
lo_ids: ["8.4", "8.5"]
topic: Stacked and Bidirectional RNNs
structure: what each layer reads, layer 1 in steps (two matrices, bias, one gate, four gates), layer 2 by the same shape, then the total
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 263168
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [25, 31, 32, 33]}]
original.id: v3-prio-rnn_v3-1b82738b
original.defects: ["packed_step"]
original.change: Wrote the input matrix, the recurrent matrix, one gate and the four gates of layer 1 as separate steps, explained why layer 2 has the same count, and added the two layers.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: Author check covers 84f8fb7. Codex edits await independent review.

# TASK: Write the values between packed operations (family rnn_v3.stack_params).
# The question and the V3.1 answer are in shown/team-amani-fix-015.txt. The build step adds the question.

=== assistant ===
In a stacked LSTM, layer 1 reads the embeddings (size $d = 128$), and layer 2 reads the hidden states of layer 1 (size $h = 128$). Each layer has 4 gate computations, and each gate computation has an input matrix ($h \times$ input size), a recurrent matrix ($h \times h$) and a bias ($h$). The recurrent part does not include the embedding table or an output layer.

**Layer 1** (input size 128).

Input matrix: $128 \times 128 = 16{,}384$

Recurrent matrix: $128 \times 128 = 16{,}384$

One gate computation, with its bias of 128:

$16{,}384 + 16{,}384 + 128 = 32{,}896$

Four gate computations:

$4 \times 32{,}896 = 131{,}584$

**Layer 2** (input size $h = 128$). Its input is the hidden state of layer 1, which here has the same size as the embeddings. Its matrices have the same shapes as in layer 1, so it also has 131,584 parameters.

**Total.**

$131{,}584 + 131{,}584 = 263{,}168$

The question describes no bidirectional layers, so each layer is counted with one direction. A bidirectional stack would have two sets of weights per layer, and layer 2 would read vectors of size $2h$.

**Result:** $263{,}168$ parameters

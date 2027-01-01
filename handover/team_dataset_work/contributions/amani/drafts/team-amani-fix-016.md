id: team-amani-fix-016
slot: AMA-C16
record_type: correction
task_type: multi_step_exercise
chapter: 8
lo_ids: ["8.4", "8.5"]
topic: Stacked and Bidirectional RNNs
structure: table with one row per layer (input size, two matrices, bias, one gate, four gates), then the sum of the layers
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 354816
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [25, 31, 32, 33]}]
original.id: v3-prio-rnn_v3-1d8fa94e
original.defects: ["packed_step"]
original.change: Put the input size, both matrices, the bias, one gate and the four gates of each layer in a table, and added the three layer totals as a separate step.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: Author check covers 84f8fb7. Codex edits await independent review.

# TASK: Write the values between packed operations (family rnn_v3.stack_params). Use another layout or route than in the first correction of this family.
# The question and the V3.1 answer are in shown/team-amani-fix-016.txt. The build step adds the question.

=== assistant ===
Only the first layer of a stacked LSTM reads the embeddings ($d = 50$). Layers 2 and 3 read the hidden states of the layer below ($h = 128$). In every layer, each of the 4 gate computations has an input matrix ($h \times$ input size), a recurrent matrix ($h \times h$) and a bias ($h$):

| layer | input size | input matrix | recurrent matrix | one gate, with bias 128 | four gates |
|---|---|---|---|---|---|
| 1 | 50 | $128 \times 50 = 6{,}400$ | $128 \times 128 = 16{,}384$ | $6{,}400 + 16{,}384 + 128 = 22{,}912$ | $4 \times 22{,}912 = 91{,}648$ |
| 2 | 128 | $128 \times 128 = 16{,}384$ | $128 \times 128 = 16{,}384$ | $16{,}384 + 16{,}384 + 128 = 32{,}896$ | $4 \times 32{,}896 = 131{,}584$ |
| 3 | 128 | $128 \times 128 = 16{,}384$ | $128 \times 128 = 16{,}384$ | $16{,}384 + 16{,}384 + 128 = 32{,}896$ | $4 \times 32{,}896 = 131{,}584$ |

Adding the last column:

$91{,}648 + 131{,}584 + 131{,}584 = 354{,}816$

Layer 1 is the smallest because its input matrix reads only 50 values. Layers 2 and 3 have equal parameter counts because each reads 128 values. They learn separate weights. Each layer is counted with one direction, since the question describes no bidirectional layers; the embedding table and any output layer are not part of the recurrent part.

**Result:** $354{,}816$ parameters

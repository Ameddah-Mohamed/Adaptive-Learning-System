id: sample-extension_exercise
slot: SAMPLE
record_type: extension
task_type: multi_step_exercise
chapter: 4
lo_ids: ["4.7"]
topic: Classifier evaluation from predicted labels
structure: labels to confusion counts to decision
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 0.75
provenance.author: lead
provenance.created: 2026-12-25
provenance.method: program_generated
provenance.ai_tool: ChatGPT
provenance.sources: [{"doc": "ch04", "pdf_pages": [57, 58, 61]}]
verification.status: draft
verification.author_check: 
verification.notes: AI-authored illustrative draft; source page extraction checked by AI, pending lead verification and independent human review.

=== user ===
A detector marks documents about hiking as positive. For seven documents, the gold labels are [P, N, P, P, N, P, N] and predicted labels are [P, P, N, P, N, P, N]. A deployment criterion requires recall of at least 0.75. Compute recall, determine whether the detector meets the criterion, and give recall as the final number.

=== assistant ===
First align each prediction with its gold label.

| Document | Gold | Prediction | Category |
|---|---|---|---|
| 1 | P | P | TP |
| 2 | N | P | FP |
| 3 | P | N | FN |
| 4 | P | P | TP |
| 5 | N | N | TN |
| 6 | P | P | TP |
| 7 | N | N | TN |

The true-positive count is 3 and the false-negative count is 1.

Recall is $R=\frac{TP}{TP+FN}$.

Count the actual positives: $3+1=4$.

Substitute: $R=\frac{3}{4}$.

Evaluate $3/4=0.75$.

The criterion is inclusive, so the detector meets the recall requirement exactly. This does not establish whether its precision is sufficient.

**Result:** 0.75


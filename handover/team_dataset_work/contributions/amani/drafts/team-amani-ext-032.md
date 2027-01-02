id: team-amani-ext-032
slot: AMA-E32
record_type: extension
task_type: tutoring_dialogue
chapter: 9
lo_ids: ["9.3"]
topic: Multi-head attention: why, shapes, concatenation, W^O, parameter counts
structure: tutoring_dialogue:wrong_method
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 1048576
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [22, 31, 53, 54, 68]}]
dialogue.student_state: wrong_method
dialogue.misconception: Gives every head full-size projections W^Q, W^K, W^V of shape d × d instead of d × d_k, as if each head produced a vector of the model dimension.
dialogue.depends_on_earlier_turn: The tutor's last answer corrects the student's per-head count of 3 × 512 × 512 from turn 1 using the d_k = 64 the student found in turn 2.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student shows work with a wrong idea. Name the idea, ask a question that exposes it, let the student repair the work, then confirm.

=== user ===
multi-head attention with d = 512, h = 8 heads, d_k = d_v = 64, no biases. count the parameters. each head has W^Q, W^K, W^V that map the 512 embedding to 512, so 3 × 512 × 512 = 786,432 per head, times 8 = 6,291,456, plus W^O. is that right?

=== assistant ===
You have the right list of matrices: three projections per head and one output matrix $W^O$. But check the shape of one projection.

A head computes $q_i = x_i W^Q$. You were given $d_k = 64$. How long is the query vector $q_i$, and what shape must $W^Q$ have to turn a 512-dimensional $x_i$ into it?

=== user ===
q has length d_k = 64, so W^Q is 512 × 64, not 512 × 512. same for K and V. so per head 3 × 512 × 64

=== assistant ===
Exactly. Each head works in a smaller space of size 64; that is why 8 heads cost about as much as one full-size head.

Now the output. The slides concatenate the 8 head outputs into a vector of size $h d_v$, and $W^O$ has shape $h d_v \times d$. Finish the count: the three projections of all heads, then $W^O$.

=== user ===
per head 3 × 32,768 = 98,304, times 8 = 786,432. W^O is 512 × 512 = 262,144. total 1,048,576

=== assistant ===
All correct:

- one projection: $512 \times 64 = 32768$
- one head: $3 \times 32768 = 98304$
- all heads: $8 \times 98304 = 786432$
- $W^O$: $(8 \times 64) \times 512 = 512 \times 512 = 262144$
- total: $786432 + 262144 = 1048576$

Your first count was 8 times too large for the projections, because $d_k = d / h$: the heads split the model dimension between them. A quick check: the total equals $4 d^2$, the cost of four $512 \times 512$ matrices.

**Result:** the multi-head attention layer has 1,048,576 parameters

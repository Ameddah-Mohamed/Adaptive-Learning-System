id: team-amani-fix-009
slot: AMA-C09
record_type: correction
task_type: calculation_mcq
chapter: 8
lo_ids: ["8.5"]
topic: LSTM Cell Parameter Counting
structure: count by kind of parameter (all input matrices, all recurrent matrices, all biases), check by blocks, then each wrong option recomputed
difficulty: intermediate
request_style: none
answer_key.type: choice
answer_key.choice: A
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [5, 31, 32, 33]}]
original.id: v3-bank-EX-LSTM-PARAM-02
original.defects: ["packed_step"]
original.change: Counted the four input matrices, the four recurrent matrices and the four biases separately, checked the total block by block, and recomputed each wrong option with numbers.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: Author check covers 84f8fb7. Codex edits await independent review.

# TASK: Write the values between packed operations (family EX-LSTM-PARAM). Use another layout or route than in the first correction of this family.
# The question and the V3.1 answer are in shown/team-amani-fix-009.txt. The build step adds the question.

=== assistant ===
An LSTM layer computes four things from the input $x_t$ (size 256) and the previous hidden state $h_{t-1}$ (size 512): the forget, input and output gates and the candidate cell state. Each of the four has its own input matrix ($512 \times 256$), recurrent matrix ($512 \times 512$) and bias (512). Here we count the parameters by kind.

**All input matrices.** One has $512 \times 256 = 131{,}072$ weights, and there are four:

$4 \times 131{,}072 = 524{,}288$

**All recurrent matrices.** One has $512 \times 512 = 262{,}144$ weights, and there are four:

$4 \times 262{,}144 = 1{,}048{,}576$

**All biases.** Four vectors of size 512:

$4 \times 512 = 2{,}048$

**Total.**

$524{,}288 + 1{,}048{,}576 + 2{,}048 = 1{,}574{,}912$

**Check, block by block.** One block has $131{,}072 + 262{,}144 + 512 = 393{,}728$ parameters, and $4 \times 393{,}728 = 1{,}574{,}912$, the same total.

**Why the other options are wrong:**
- B, 1,572,864: $524{,}288 + 1{,}048{,}576 = 1{,}572{,}864$. These are the weight matrices without the 2,048 biases, but the question gives each gate a bias vector.
- C, 393,728: this is one block only, the size of a simple RNN layer with the same sizes, not of an LSTM.
- D, 1,181,184: $3 \times 393{,}728 = 1{,}181{,}184$. This counts the three gates but forgets the candidate cell state.

**Correct Answer:** A. 1,574,912

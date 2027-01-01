id: team-amani-fix-022
slot: AMA-C22
record_type: correction
task_type: calculation
chapter: 9
lo_ids: ["9.4"]
topic: Transformer Block Parameters
structure: attention projections, the two feedforward layers and the two layer norms, each matrix and bias as its own step, then the total and the shares
difficulty: advanced
request_style: none
answer_key.type: number
answer_key.value: 2102784
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [39, 40, 54]}]
original.id: v3-calc-block_params-dc821365
original.defects: ["packed_step"]
original.change: Split each packed product into a matrix step and a bias step, wrote the subtotals of the attention, feedforward and layer-norm parts, added them in two steps and computed the shares.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Write the values between packed operations (family block_params).
# The question and the V3.1 answer are in shown/team-amani-fix-022.txt. The build step adds the question.

=== assistant ===
One encoder block has three groups of parameters: the multi-head attention, the feedforward network and two layer norms. In multi-head attention the heads share out the 512 dimensions, so the query, key and value projections of all heads, together with the output projection $W^O$, are four $512 \times 512$ matrices with a bias of 512 each, whatever the number of heads.

**Step 1: one attention projection.**

$512 \times 512 = 262{,}144$

$262{,}144 + 512 = 262{,}656$

**Step 2: the four projections $W^Q$, $W^K$, $W^V$ and $W^O$.**

$4 \times 262{,}656 = 1{,}050{,}624$

**Step 3: the first feedforward layer, from 512 to 1024.**

$512 \times 1024 = 524{,}288$

$524{,}288 + 1{,}024 = 525{,}312$

**Step 4: the second feedforward layer, from 1024 back to 512.**

$1024 \times 512 = 524{,}288$

$524{,}288 + 512 = 524{,}800$

**Step 5: the feedforward network.**

$525{,}312 + 524{,}800 = 1{,}050{,}112$

**Step 6: the two layer norms.** Each has a gain $\gamma$ and an offset $\beta$ of size 512.

$2 \times 512 = 1{,}024$ per layer norm

$2 \times 1{,}024 = 2{,}048$ for both

**Step 7: the block.**

$1{,}050{,}624 + 1{,}050{,}112 = 2{,}100{,}736$

$2{,}100{,}736 + 2{,}048 = 2{,}102{,}784$

**Shares.** Feedforward: $\frac{1{,}050{,}112}{2{,}102{,}784} \approx 0.4994$, about 50%. Attention: $\frac{1{,}050{,}624}{2{,}102{,}784} \approx 0.4996$, also about 50%. With $d_{ff} = 1024 = 2 \times 512$ the two parts are almost equal. With the $d_{ff} = 2048$ of the original Transformer the feedforward network would hold about two thirds of the block.

**Result:** $2{,}102{,}784$ parameters

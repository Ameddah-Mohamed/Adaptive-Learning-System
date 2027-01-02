id: team-amani-fix-055
slot: AMA-C55
record_type: correction
task_type: misconception_correction
chapter: 10
lo_ids: ["10.7", "10.5"]
topic: LoRA
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: the 4-bit weights are the frozen base model; only the small LoRA matrices are trained, and they are kept in higher precision.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [56, 57, 58, 60]}]
original.id: v3-concept-lora-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right about 4-bit weights in QLoRA, which matrices are trained, a counterexample with the slide example, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: QLoRA is not on the slides; the cited pages cover LoRA (frozen W, trained A and B) and the r = 8 example. The 4-bit base and 16-bit adapters follow the QLoRA paper (Dettmers et al., 2023).

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-055.txt. The build step adds the question.

=== assistant ===
You are right that QLoRA uses 4-bit weights, and that they take part in training: every forward and backward pass computes with them. But they are not what gets trained.

QLoRA is LoRA applied to a quantised model. As on the LoRA slides:

- the pretrained matrix $W$ is **frozen**: it receives no update;
- two small matrices $A$ (shape $d \times r$) and $B$ (shape $r \times d_k$) are trained instead, and the layer computes $h = xW + xAB$.

QLoRA adds one change: the frozen $W$ is stored in 4 bits to save memory. The gradients flow through $W$ to reach $A$ and $B$, but only $A$ and $B$ are updated, and they are kept in 16-bit precision. They have to be: a typical update is far smaller than the gap between two of the only 16 values a 4-bit number can take, so it would be rounded away.

**A counterexample.** Take the slide example: $d_{model} = 512$, $d_k = 64$, rank $r = 8$. For the query matrix, the trained parameters are $512 \times 8 + 8 \times 64 = 4096 + 512 = 4608$, all in 16 bits. The 32,768 entries of $W^Q$ are the 4-bit ones, and at the end of finetuning every one of them has the same value as at the start.

**Check yourself:** after QLoRA finetuning, which of $W$, $A$ and $B$ have changed, and in which precision is each one stored?

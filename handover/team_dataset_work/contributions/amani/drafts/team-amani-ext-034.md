id: team-amani-ext-034
slot: AMA-E34
record_type: extension
task_type: tutoring_dialogue
chapter: 10
lo_ids: ["10.7"]
topic: Parameter-efficient finetuning: LoRA
structure: tutoring_dialogue:wrong_method
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 6144
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [56, 57, 58, 60]}]
dialogue.student_state: wrong_method
dialogue.misconception: Counts the frozen pretrained matrix W among the trainable LoRA parameters, and so concludes that LoRA saves almost nothing.
dialogue.depends_on_earlier_turn: The tutor's last answer compares the student's total 595,968 from turn 1 with the corrected 6,144 and the size of W.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student shows work with a wrong idea. Name the idea, ask a question that exposes it, let the student repair the work, then confirm.

=== user ===
LoRA on one 768 × 768 matrix W with rank r = 4. trainable parameters: W has 589,824, A is 768 × 4 = 3,072, B is 4 × 768 = 3,072, total 595,968. so LoRA only saves like nothing?

=== assistant ===
Your sizes for $W$, $A$ and $B$ are all right. The question is which of them are trained.

During LoRA finetuning, which matrices receive gradient updates? Look at what the slides say happens to $W$.

=== user ===
W is frozen. only A and B get updated. so W shouldnt be in the count of trainable ones

=== assistant ===
Exactly. $W$ is still used in the forward pass, $h = xW + xAB$, but it never changes, so it needs no gradients and no optimizer state. The trainable parameters are only those of $A$ and $B$.

Count them again, and compare with the 589,824 entries that full finetuning would update.

=== user ===
3,072 + 3,072 = 6,144. that's about 1% of 589,824

=== assistant ===
Correct:

- trainable: $768 \times 4 + 4 \times 768 = 3072 + 3072 = 6144$
- share of full finetuning: $\frac{6144}{589824} \approx 0.0104$, about 1%

So LoRA trains about 96 times fewer parameters for this matrix. The saving grows with the matrix size, because $A$ and $B$ grow only linearly with $d$ while $W$ grows with $d^2$.

**Result:** 6,144 trainable parameters, about 1% of the 589,824 of $W$

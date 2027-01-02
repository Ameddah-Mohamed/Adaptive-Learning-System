id: team-amani-ext-026
slot: AMA-E26
record_type: extension
task_type: tutoring_dialogue
chapter: 6
lo_ids: ["6.6"]
topic: Word2vec skip-gram with negative sampling: classifier, training data, loss, gradients, two embeddings
structure: tutoring_dialogue:wrong_method
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: L = -[log σ(2) + log σ(-1) + log σ(-0.5)] ≈ 0.127 + 1.313 + 0.974 ≈ 2.414; the negatives need σ(-c·w).
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch06", "pdf_pages": [73, 84, 85]}]
dialogue.student_state: wrong_method
dialogue.misconception: Uses σ(c_neg · w) for the negative samples, as for the positive context word, so the loss rewards similarity to the negatives.
dialogue.depends_on_earlier_turn: The tutor's question uses the student's term for the first negative sample from turn 1, and the last answer compares the student's loss 0.914 with the corrected one.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student shows work with a wrong idea. Name the idea, ask a question that exposes it, let the student repair the work, then confirm.

=== user ===
skip-gram with negative sampling: c_pos·w = 2, and two negatives with c_neg1·w = 1 and c_neg2·w = 0.5. my loss: -[log σ(2) + log σ(1) + log σ(0.5)] = 0.127 + 0.313 + 0.474 = 0.914. is that right?

=== assistant ===
Your positive term is right, and so are the logs you computed. But the negative terms have the same form as the positive one, and that cannot be right: the model should be rewarded for being **similar** to the real context word and **dissimilar** to the negatives.

Test your formula. Suppose training goes badly and the first negative becomes more similar to $w$: $c_{neg1} \cdot w$ grows from 1 to 3. What happens to your term $-\log \sigma(c_{neg1} \cdot w)$? Should the loss go up or down?

=== user ===
σ(3) = 0.953 so -log is 0.049, smaller than 0.313. so my loss goes down when the model gets worse. that's backwards. so for negatives it should be σ of minus the dot product?

=== assistant ===
Yes. For a negative sample the classifier should say "not a neighbour", and the probability of that is $1 - \sigma(c \cdot w) = \sigma(-c \cdot w)$. So the loss is

$L = -[\log \sigma(c_{pos} \cdot w) + \sum_i \log \sigma(-c_{neg_i} \cdot w)]$

Recompute the two negative terms with this formula and the total.

=== user ===
σ(-1) = 0.269 so -log = 1.313. σ(-0.5) = 0.378 so -log = 0.974. total 0.127 + 1.313 + 0.974 = 2.414

=== assistant ===
All correct:

$L \approx 0.127 + 1.313 + 0.974 = 2.414$

Your first loss was 0.914; the corrected one is much larger, because both negatives have positive dot products with $w$, so the model is still too similar to them. Minimising this loss pushes $c_{pos} \cdot w$ up and both $c_{neg} \cdot w$ down, which is what the slides ask for: maximise the similarity with the real context words, minimise it with the sampled non-neighbours. With the corrected formula, your test case $c_{neg1} \cdot w = 3$ now costs $-\log \sigma(-3) \approx 3.049$ instead of 0.049.

**Result:** the loss is $\approx 2.414$

id: team-amani-ext-024
slot: AMA-E24
record_type: extension
task_type: tutoring_dialogue
chapter: 5
lo_ids: ["5.6"]
topic: Multinomial LR and softmax; features in multinomial LR
structure: tutoring_dialogue:wrong_method
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: Softmax of (2, 1, -1) is about (0.705, 0.259, 0.035); dividing the raw scores by their sum is not softmax.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch05", "pdf_pages": [69, 73, 74, 76]}]
dialogue.student_state: wrong_method
dialogue.misconception: Turns scores into probabilities by dividing each score by the sum of the scores, without exponentials.
dialogue.depends_on_earlier_turn: The tutor's questions refer to the student's value -0.5 for class 3 from turn 1, and the last answer checks the student's exponentials from turn 3.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student shows work with a wrong idea. Name the idea, ask a question that exposes it, let the student repair the work, then confirm.

=== user ===
my 3-class logistic regression gives scores z = (2, 1, -1). to get probabilities i divide by the sum, which is 2: so (1, 0.5, -0.5). they sum to 1 so it should be fine?

=== assistant ===
They do sum to 1, but that is not enough for a probability distribution. Look at your value for class 3: what does a probability of $-0.5$ mean?

And a second test: what would your method give if the scores were $(1, -1, 0)$?

=== user ===
a negative probability makes no sense. and (1, -1, 0) sums to 0 so i cant even divide. so dividing by the sum is wrong. the slides use e to the z right?

=== assistant ===
Yes. Softmax first makes every score positive with the exponential, then divides by the sum of the exponentials:

$P(y = k) = \frac{e^{z_k}}{\sum_j e^{z_j}}$

Since $e^{z}$ is always positive, every probability is between 0 and 1, and the order of the scores is kept. Compute the three exponentials, their sum, and the three probabilities.

=== user ===
e^2 = 7.389, e^1 = 2.718, e^-1 = 0.368. sum = 10.475. so 0.705, 0.259, 0.035

=== assistant ===
All correct:

- $e^{2} \approx 7.389$, $e^{1} \approx 2.718$, $e^{-1} \approx 0.368$
- $7.389 + 2.718 + 0.368 = 10.475$
- $\frac{7.389}{10.475} \approx 0.705$, $\frac{2.718}{10.475} \approx 0.259$, $\frac{0.368}{10.475} \approx 0.035$

Compare with your first try: class 1 now gets much more than half, because the exponential stretches the gaps between the scores. The negative score gives a small positive probability instead of a negative one.

**Result:** the softmax probabilities are about $(0.705, 0.259, 0.035)$

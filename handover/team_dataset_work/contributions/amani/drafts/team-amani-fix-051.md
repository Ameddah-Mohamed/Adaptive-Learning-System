id: team-amani-fix-051
slot: AMA-C51
record_type: correction
task_type: misconception_correction
chapter: 8
lo_ids: ["8.2"]
topic: Teacher Forcing
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: teacher forcing needs the reference output, which does not exist at test time; there the decoder feeds back its own predictions.
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [17, 49]}]
original.id: v3-concept-teacher-forcing-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what teacher forcing does during training, why it cannot run at test time, a counterexample, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-051.txt. The build step adds the question.

=== assistant ===
You are right that teacher forcing is part of how the decoder learns. But it needs the correct output sequence, and at test time that sequence is exactly what the model is asked to produce.

During training, at step $t$ the decoder receives the gold token $y_{t-1}$ as its input, whatever it predicted itself. Its own prediction is used only to compute the loss at that step. This keeps training stable: one early mistake cannot derail the rest of the sentence.

At inference there is no reference. The decoder feeds back its own output: the token it generated at step $t - 1$ becomes the input at step $t$, until it produces the end-of-sentence token.

**A counterexample.** Translate a sentence that nobody has translated before. To force the decoder, you would have to give it the second word of the correct translation before it produces the third. But that translation does not exist yet: producing it is the task.

The switch from gold inputs to the model's own inputs also explains why errors can build up at test time: during training the decoder only saw correct histories, and now it sees its own, possibly wrong, ones.

**Check yourself:** during training the decoder predicts *chat* at step 3, but the reference has *chien*. With teacher forcing, which word is fed in at step 4? At test time, with the same prediction, which word would be fed in?

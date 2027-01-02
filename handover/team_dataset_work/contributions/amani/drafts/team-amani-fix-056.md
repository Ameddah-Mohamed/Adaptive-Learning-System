id: team-amani-fix-056
slot: AMA-C56
record_type: correction
task_type: misconception_correction
chapter: 11
lo_ids: ["11.3", "11.2"]
topic: Masked Language Modelling
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: every token takes part in attention, but the loss is computed only on the sampled tokens, about 15% of the input.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch11", "pdf_pages": [13, 14, 15, 17]}]
original.id: v3-concept-mlm-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right about the role of every token, which tokens enter the loss and why, the slide counterexample, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-056.txt. The build step adds the question.

=== assistant ===
You are right that every token of the sentence is used during training: all of them are embedded and take part in self-attention. But only a sample of them enters the loss.

In BERT, about 15% of the input tokens are sampled for learning. Of these sampled tokens:

- 80% are replaced by `[MASK]`,
- 10% are replaced by a random token,
- 10% are left unchanged.

The model then predicts the original token at each sampled position, and the cross-entropy loss is averaged over these positions only. The other 85% of the tokens serve as context.

There is a reason for this. The encoder is bidirectional, so the output at an unmasked position can see its own input token. Predicting it would only teach the model to copy; hiding the sampled tokens is what forces it to use the context.

Note also that the loss is not only on the `[MASK]` tokens: the sampled tokens that were replaced or left unchanged count as well.

**A counterexample.** On the slides, an 8-token sequence is used for training. Three tokens are sampled: *long* and *thanks* are masked, and *the* is replaced by *apricot*. The loss is computed from the predictions at these three positions; as the slide says, the other 5 words do not play a role in the training loss.

**Check yourself:** a training sequence has 200 tokens. About how many of them contribute to the loss, and about how many are replaced by `[MASK]`?

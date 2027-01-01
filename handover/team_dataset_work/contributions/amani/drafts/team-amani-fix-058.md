id: team-amani-fix-058
slot: AMA-C58
record_type: correction
task_type: misconception_correction
chapter: 12
lo_ids: ["12.1"]
topic: Retrieval-Augmented Generation
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: the weights do not change; the retrieved passages are added to the prompt, so their influence ends with that question.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch12", "pdf_pages": [5, 38, 40, 41]}]
original.id: v3-concept-rag-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right about the effect of the retrieved documents, how RAG conditions on them in the prompt, a counterexample, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-058.txt. The build step adds the question.

=== assistant ===
You are right that the retrieved documents change the answer: that is the purpose of RAG. But they change it through the **prompt**, not through the weights.

RAG has two parts, the retriever and the reader. For each question:

1. the retriever finds passages likely to contain the answer;
2. the passages are placed in the prompt, before the question, with an instruction such as "Based on these texts, answer this question:";
3. the language model generates the answer token by token, each token conditioned on this prompt.

The slides write this as $p(x_i | R(q); prompt; Q:; q; A:; x_{<i})$: the passages $R(q)$ are part of what the model conditions on. No loss is computed and nothing is updated. Some systems finetune the retriever or the reader once, in advance, but that is separate training: answering with RAG updates nothing.

This is also why the slides recommend RAG for proprietary data and for recent events: a new document can be used as soon as it is indexed, without retraining the model.

**A counterexample.** A company's RAG assistant answers questions about an internal memo written after the model was trained. When the memo is retrieved, the answer is correct. Ask the same question with the retriever turned off: the model does not know the memo. If retrieval had trained the memo into the weights, the answer would still be there.

**Check yourself:** an internal memo, written after the model was trained, is deleted from the document collection. The same question is asked again. Can the answer still come from that memo? Why?

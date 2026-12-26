id: team-malak-ext-063
slot: MAL-E63
record_type: extension
task_type: tutoring_dialogue
chapter: 12
lo_ids: ["12.1"]
topic: QA with LLMs: problems of prompting (hallucination, private/stale data); why RAG
structure: tutoring_dialogue:changed_question, public factoid questions, then internal documents, then weekly updates
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: for public factoid questions prompting can work but may hallucinate without warning and shows no evidence; for internal documents prompting cannot work and RAG retrieves passages and conditions the generation on them; for weekly updates a static model is stale, while RAG only needs the collection updated
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch12", "pdf_pages": [3, 4, 5, 6, 38, 40, 41]}]
dialogue.student_state: changed_question
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Answer 2 keeps the two problems of answer 1 and adds proprietary data; answer 3 keeps the RAG design of answer 2 and adds documents that change.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: 

=== user ===
I'm building a QA system that prompts an LLM with "Q: <question> A:". The questions are about well-known facts, like where the Louvre is. Is plain prompting enough?

=== assistant ===
It can work for many such factoid questions. The model has read a lot of facts during pretraining, presumably including where the Louvre is, and encoded them in its parameters. Answering is conditional generation after the prefix `Q: q A:`.

But it is not a complete solution, for two reasons that hold even here:

1. **Hallucination.** LLMs can make up answers that sound reasonable. Dahl et al. (2024) found hallucination rates of 69% to 88% on questions about legal cases.
2. **No warning and no evidence.** LLMs aren't well calibrated: their confidence does not track whether they are right, so a wrong answer comes without any hedging. And the answer comes without any text supporting it.

=== user ===
Now suppose the questions are about our company's internal documents instead.

=== assistant ===
Points 1 and 2 still hold, and a new problem makes plain prompting fail entirely: the model has never seen your **proprietary data**, so its parameters can't contain the answers.

This is the case for **retrieval-augmented generation (RAG)**:

1. A **retriever** uses IR techniques to find the passages of your documents most likely to help with the question.
2. A **reader**, the LLM, generates the answer conditioned on them. The retrieved passages R(q) go in front of the prompt:

$p(x_1, \dots, x_n) = \prod_{i=1}^{n} p(x_i \mid R(q); \text{prompt}; Q{:}; q; A{:}; x_{<i})$

It also helps with point 2: the answer is grounded in a curated set of documents, and the system can show the passage it came from, so users can check it or spot an error.

=== user ===
And if those documents change every week?

=== assistant ===
RAG is still the right design, and this change strengthens the case. A static LLM only knows the information from before its release, so it can't answer about something that happened last week. With RAG, the knowledge sits in the retrieved documents rather than in the parameters, so keeping the collection and its index up to date lets the answers follow the changes.

What doesn't change: answers are only as good as retrieval. RAG requires a successful retriever, often with a second stage that reranks the results, and some complex questions need several rounds of retrieval, called multi-hop.

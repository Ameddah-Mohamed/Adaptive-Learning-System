id: sample-extension_grounded
slot: SAMPLE
record_type: extension
task_type: grounded_answer
chapter: 4
lo_ids: ["4.5"]
topic: Binary multinomial Naive Bayes within-document counts
structure: numbered source material then evidence-based example
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: deduplicate within documents but retain counts across documents
provenance.author: lead
provenance.created: 2026-12-25
provenance.method: program_generated
provenance.ai_tool: ChatGPT
provenance.sources: [{"doc":"ch04","pdf_pages":[39,40,41,42]}]
verification.status: draft
verification.author_check:
verification.notes: AI-authored illustrative draft, assembled programmatically. Passages are original paraphrases of extracted course pages; human source and content verification pending.

=== user ===
### Course material (numbered):
[1] Binary multinomial Naive Bayes treats repeated appearances of a word inside a single training document as one occurrence. After this transformation, counts are aggregated across the documents in each class.
[2] At prediction time, repeated tokens are likewise reduced to one occurrence per word in the input document before evaluating the class scores.

### Student question:
My positive training class contains two short messages: "smooth smooth finish" and "smooth polish". I want to train binary multinomial Naive Bayes. A teammate says that the aggregated count of "smooth" should be one because the model is binary. Is that correct? Explain what happens to "smooth smooth polish" at prediction time too, using only the supplied passages.

=== assistant ===
No. The binary transformation applies separately to each document, not to the entire class [1].

For the first training message, the retained tokens are "smooth" and "finish". For the second, they are "smooth" and "polish". Each message contributes one occurrence of "smooth", giving an aggregated positive-class count of two. A count greater than one is therefore possible.

For the test message, the repeated occurrences of "smooth" are reduced to a single occurrence, leaving "smooth" and "polish" as the tokens used to compute the class scores [2].

The important distinction is that repetition within one document is removed, while occurrences in different training documents still contribute separately.

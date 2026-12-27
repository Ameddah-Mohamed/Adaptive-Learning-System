id: team-malak-ext-010
slot: MAL-E10
record_type: extension
task_type: concept_explanation
chapter: 4
lo_ids: ["4.8"]
topic: Harms in classification: representational harms, censorship, performance disparities
structure: the three kinds of harm, one of them shown on a concrete study
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: representational harms, censorship and performance disparities; for example sentiment systems scoring sentences with African American names more negatively
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch04", "pdf_pages": [68, 69, 70, 71, 72]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
What does the course mean by "harms" of a text classifier? Can you explain with one example?

=== assistant ===
A harm is damage that a classifier causes to people, beyond simply making errors. The slides stress that this applies to any classifier, Naive Bayes or another one, and they distinguish three kinds.

**The example: representational harm.** Kiritchenko and Mohammad (2018) tested 200 sentiment analysis systems on pairs of sentences that were identical except for a first name, such as *"I talked to Shaniqua yesterday"* and *"I talked to Stephanie yesterday"*. The systems gave lower sentiment and more negative emotion to the sentences with African American names. Nothing in the sentences was negative: the only difference was the name. The harm is that the system perpetuates a stereotype, and that people with these names are treated differently wherever such tools are used, for instance in marketing research or mental health studies.

**The other two kinds:**

- **Censorship:** toxicity detectors, used for content moderation, wrongly flag harmless sentences that merely mention identities, such as the word *blind*. Posts by those groups then become less visible, and writers may avoid the words altogether.
- **Performance disparities:** classifiers work worse for languages with little data, and even for varieties of English. Language identification, often the first step of a pipeline, detects English less well for African American writers or writers from India.

**Causes:** biases in the training data, which systems then amplify, problems in the labels, and the algorithms themselves, for example what they are trained to optimize. The slides add that there is no general fix yet: mitigation is an active research area, with benchmarks to measure some of these harms.

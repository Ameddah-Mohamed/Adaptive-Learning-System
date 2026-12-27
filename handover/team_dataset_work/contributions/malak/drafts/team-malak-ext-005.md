id: team-malak-ext-005
slot: MAL-E05
record_type: extension
task_type: claim_check
chapter: 1
lo_ids: ["1.4"]
topic: Models and algorithms (state machines, rules, probabilistic models, search, ML)
structure: claim_check
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: partly right: machine learning is a major approach, but training produces a model, and hand-written models such as regular expressions are still used
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch01", "pdf_pages": [50, 51, 52, 53]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
A classmate said: "Modern NLP uses machine learning, so the models on the slides, like state machines and grammars, are history. Today the algorithm learns everything, so there's no separate model anymore." Is that right?

=== assistant ===
It is partly right.

**What is right:** machine learning is one of the main ways to handle language today. The slides list it as an approach of its own (train models on large corpora), and the algorithms slide names classifiers, sequence models and transformers.

**What is wrong:** learning does not remove the model; it produces one. When you train on a corpus, the training algorithm estimates a model: a probabilistic model or vector representations such as word embeddings. Both appear on the slides' list of models. You still have two parts: the model that holds the knowledge, and the algorithms that train it and then use it.

**"History" is also too strong.** Hand-written models are still used where they are reliable and cheap. Regular expressions, from the production-rules family, are the standard tool for tasks such as tokenization and finding patterns like dates or prices, which you will see in chapter 2.

A more accurate version of the claim: "Much of modern NLP learns its models from data instead of writing them by hand, but there is still a model, and hand-written rules remain useful for well-defined patterns."

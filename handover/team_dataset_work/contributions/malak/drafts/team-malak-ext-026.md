id: team-malak-ext-026
slot: MAL-E26
record_type: extension
task_type: concept_explanation
chapter: 11
lo_ids: ["11.1"]
topic: Bidirectional encoders vs causal LMs; architecture
structure: intuition, then one sentence seen by both kinds of model
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: a causal language model sees only the words before each position and predicts the next word; a bidirectional encoder such as BERT sees the words on both sides and is trained to guess masked words, so it builds representations of the input rather than generating text
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch11", "pdf_pages": [3, 5, 6, 12]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
What's the difference between a bidirectional encoder like BERT and a normal language model like GPT? Keep it simple.

=== assistant ===
The difference is **which words each position is allowed to look at**.

- A **causal language model** (GPT-style) reads left to right. Each word can only use the words before it, and the model is trained to predict the next word.
- A **bidirectional encoder** (BERT) looks at the whole sentence at once. Each word can use the words on both sides.

**One example.** Take *The ___ barked at the mailman.*

- A causal model at the gap has only seen *The*. It must guess the next word from that alone, so *cat*, *man* and *dog* are all plausible.
- A bidirectional encoder also sees *barked at the mailman* on the right, so *dog* becomes the obvious answer.

**This changes how they are trained.** A causal model can't be trained to predict the next word if it can already see it, and a bidirectional model can. So BERT is trained differently: some words are hidden with a special [MASK] token, and the model learns to guess them from both sides. This is called masked language modelling.

**It also changes what they are used for.** A causal model generates text word by word. A bidirectional encoder produces a contextual vector for every word of its input, which is useful for tasks like classification or tagging, but it is generally not used to write running text.

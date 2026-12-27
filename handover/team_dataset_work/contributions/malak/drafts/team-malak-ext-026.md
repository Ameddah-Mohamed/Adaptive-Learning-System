id: team-malak-ext-026
slot: MAL-E26
record_type: extension
task_type: concept_explanation
chapter: 11
lo_ids: ["11.1"]
topic: Bidirectional encoders vs causal LMs; architecture
structure: intuition, then one sentence seen by both kinds of model, with the query position and the target kept apart
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: in a causal model the token at position i attends to positions j <= i and predicts the unseen token at i + 1; a bidirectional encoder attends to all positions and is trained to guess masked words, so it builds representations of the input rather than generating text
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
The difference is **which positions each token is allowed to look at**.

- In a **causal language model** (GPT-style), the token at position i attends to the positions j ≤ i: itself and the tokens before it. From that, the model predicts the **next** token, at position i + 1, which it has not seen.
- In a **bidirectional encoder** (BERT), every position attends to all the positions, before and after it.

**One example:** *The ___ was delicious, so I ordered another slice.*

- In a causal model, the blank is predicted from the position of *The*. That position attends only to itself, so the prediction rests on *The* alone: *cake*, *soup* and *dog* are all possible next words.
- In a bidirectional encoder, the blank can be a [MASK] token, and its position attends to the whole sentence, including *was delicious, so I ordered another slice*. Words like *cake* or *pizza* become far more likely.

**This changes how they are trained.** A causal model learns by predicting the next word, which it cannot see. A bidirectional model sees every word, so predicting the next one would be trivial. Instead, BERT hides some words with [MASK] and learns to guess them from both sides: masked language modelling.

**It also changes what they are used for.** A causal model generates text word by word. A bidirectional encoder produces a contextual vector for every token of its input, which is useful for tasks like classification or tagging, but it is generally not used to write running text.

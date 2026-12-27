id: team-malak-ext-013
slot: MAL-E13
record_type: extension
task_type: concept_explanation
chapter: 9
lo_ids: ["9.1"]
topic: Static vs contextual embeddings; intuition of attention
structure: intuition, then the bank example, then which words a causal and a bidirectional model can use
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: a static embedding gives a word the same vector in every sentence; a contextual embedding is computed for each occurrence from the surrounding words by attention; a causal model can only use the word and the words before it, so when the deciding word comes later, as in the chicken sentences, only a bidirectional encoder gives the pronoun different vectors
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [10, 12, 13, 14, 15, 16, 18]}, {"doc": "ch11", "pdf_pages": [5]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
What's the difference between static and contextual embeddings? Please keep it simple.

=== assistant ===
A **static** embedding, like word2vec, gives each word one fixed vector, used in every sentence.

A **contextual** embedding gives each occurrence of a word its own vector, computed from the words around it.

**Example: *bank*.**

1. *I paid the cash into the bank.*
2. *We sat on the grass by the river bank.*

A static embedding gives *bank* the same vector in both: a mix of the money sense and the river sense. A contextual embedding can give *bank* a vector close to money words in sentence 1 and close to river words in sentence 2, because the deciding words, *cash* and *river*, are in the sentence.

**How is it computed?** With attention. To build the vector for *bank*, the model gives large weights to the helpful words, like *cash* or *river*, and mixes their information into the new vector. A transformer repeats this layer after layer.

**Which words can it use? That depends on the model.**

- A left-to-right (causal) transformer computes the vector of a word from that word and the words before it. In the *bank* sentences the deciding words come first, so this works.
- When the deciding word comes later, it doesn't. In the slides' *The chicken didn't cross the road because it was too tired / too wide*, the two sentences are identical up to *it*, so a causal model computes the same vector for *it* in both. A bidirectional encoder such as BERT also uses the words after *it*, so *tired* and *wide* can give *it* different vectors.

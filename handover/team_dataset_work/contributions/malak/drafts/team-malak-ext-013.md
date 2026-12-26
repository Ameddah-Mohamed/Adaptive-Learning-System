id: team-malak-ext-013
slot: MAL-E13
record_type: extension
task_type: concept_explanation
chapter: 9
lo_ids: ["9.1"]
topic: Static vs contextual embeddings; intuition of attention
structure: intuition, then the chicken and road sentences
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: a static embedding gives a word the same vector in every sentence; a contextual embedding changes with the surrounding words, and attention builds it by mixing in information from the relevant words
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [10, 11, 12, 13, 15, 16]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
What's the difference between static and contextual embeddings? Please keep it simple.

=== assistant ===
A **static** embedding, like word2vec, gives each word one fixed vector. Whatever sentence the word appears in, it gets the same vector.

A **contextual** embedding gives a word a different vector in each sentence, depending on the words around it.

The slides' example shows why this matters:

1. *The chicken didn't cross the road because **it** was too tired.*
2. *The chicken didn't cross the road because **it** was too wide.*

In sentence 1, *it* means the chicken; in sentence 2, it means the road. A static embedding gives *it* the same vector in both, so at best it encodes something general, like "a pronoun for animals and things". A contextual embedding can give *it* a vector close to *chicken* in the first sentence and close to *road* in the second.

**How is it computed?** With attention. To build the vector for *it*, the model looks at the other words and mixes in information from the ones that help most. The slides picture this as *it* "attending to" *chicken* and *road*: those words get large weights, and the new vector for *it* is a weighted combination. A transformer repeats this layer after layer, so the representations become richer and more context-aware at each layer.

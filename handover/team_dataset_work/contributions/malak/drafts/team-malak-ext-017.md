id: team-malak-ext-017
slot: MAL-E17
record_type: extension
task_type: concept_comparison
chapter: 9
lo_ids: ["9.7"]
topic: Language modelling head, unembedding, weight tying, final model
structure: embedding layer compared with the unembedding layer
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: the embedding matrix E maps a word to a d-dimensional vector at the input; the unembedding E transposed maps the final vector to |V| logits at the output; with weight tying they share the same weights
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [62, 63, 64, 65]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
What's the difference between the embedding layer and the unembedding layer? They sound like opposites.

=== assistant ===
They are opposites in direction, and with weight tying they even share their weights.

| | Embedding layer | Unembedding layer |
|---|---|---|
| Where | at the bottom, before the first layer | in the language modelling head, after the last layer |
| Input | a word (a token of the vocabulary) | the final vector of the last token, shape [1 × d] |
| Output | its embedding, shape [1 × d] | one logit per vocabulary word, shape [1 × \|V\|] |
| Matrix | $E$, shape [\|V\| × d] | $E^T$, shape [d × \|V\|] |
| Question it answers | "what vector represents this word?" | "how well does each word fit as the next word?" |

So the embedding goes from the vocabulary to the vector space, and the unembedding goes back from the vector space to the vocabulary. The output of the unembedding is not yet a word: the logits still go through a softmax to become probabilities.

**Weight tying** means the unembedding layer is not a separate matrix: it is the transpose of the same $E$. One set of weights does both mappings, and during training $E$ is optimized to be good at both. Intuitively, a word's embedding is then both how the model reads the word and the direction the final vector must point in for the model to predict that word.

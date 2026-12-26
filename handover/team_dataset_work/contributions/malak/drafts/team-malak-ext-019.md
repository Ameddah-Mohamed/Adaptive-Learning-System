id: team-malak-ext-019
slot: MAL-E19
record_type: extension
task_type: claim_check
chapter: 9
lo_ids: ["9.7"]
topic: Language modelling head, unembedding, weight tying, final model
structure: claim_check
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: partly right: the head does map the final vector to the vocabulary, but it is one linear layer, often tied to the embedding matrix, followed by a softmax, and it outputs probabilities rather than a word
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [62, 63, 64, 65]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
My friend says: "The language modelling head is a separate big neural network on top of the transformer that turns the last layer's output into the next word." Is that right?

=== assistant ===
Partly right.

**What is right:** the language modelling head is the last component of the transformer, and its job is to turn the output of the final layer into a prediction of the next word.

**What is wrong:**

1. **It is not a big network.** It is one linear layer, the unembedding layer, followed by a softmax. The linear layer multiplies the final vector of the last token, of shape [1 × d], by a matrix of shape [d × |V|] to get one score per vocabulary word.
2. **It is often not separate either.** With weight tying, that matrix is the transpose of the input embedding matrix, $E^T$, so the head reuses the model's embeddings instead of having its own weights.
3. **It does not output a word.** It outputs a probability distribution over the whole vocabulary. A word is then chosen from it, for example by sampling.

A more accurate version: "The language modelling head is a linear layer, often tied to the embedding matrix, plus a softmax, that turns the last token's final vector into probabilities for the next word."

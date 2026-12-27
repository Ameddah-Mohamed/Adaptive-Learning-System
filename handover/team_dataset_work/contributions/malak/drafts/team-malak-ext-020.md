id: team-malak-ext-020
slot: MAL-E20
record_type: extension
task_type: concept_mcq
chapter: 9
lo_ids: ["9.7"]
topic: Language modelling head, unembedding, weight tying, final model
structure: concept_mcq
difficulty: intermediate
request_style: none
answer_key.type: choice
answer_key.choice: A
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [62, 63, 64]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
In a transformer language model that uses weight tying, what is the unembedding layer?

A. The transpose of the input embedding matrix, used to turn the final vector into one score per vocabulary word
B. A separate matrix, trained only to produce the output words
C. The softmax function that turns scores into probabilities
D. The feedforward layer of the last transformer block

=== assistant ===
With weight tying, the same weights are used for two matrices. The embedding matrix $E$, of shape [|V| × d], turns words into vectors at the input, and its transpose $E^T$, of shape [d × |V|], is the unembedding layer: it multiplies the last token's final vector, of shape [1 × d], to give one logit per vocabulary word.

Why the others are wrong:

- **B** describes a model without weight tying. Tying means precisely that there is no separate output matrix.
- **C** is the step after the unembedding: the softmax turns the logits into probabilities, but it has no weights of its own.
- **D** is part of the last transformer block, which produces the final vector; the unembedding comes after that block.

**Correct Answer:** A. The transpose of the input embedding matrix, used to turn the final vector into one score per vocabulary word

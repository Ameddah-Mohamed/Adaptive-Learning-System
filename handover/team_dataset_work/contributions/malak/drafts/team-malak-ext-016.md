id: team-malak-ext-016
slot: MAL-E16
record_type: extension
task_type: concept_explanation
chapter: 9
lo_ids: ["9.7"]
topic: Language modelling head, unembedding, weight tying, final model
structure: intuition, then a three-word vocabulary worked through
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: the head multiplies the last token's final vector by the transposed embedding matrix to get one logit per word, and a softmax turns the logits into next-word probabilities: 0.386, 0.472 and 0.142 in the example
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [62, 63, 64]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: Values checked in Python: logits 2, 2.2, 1; probabilities 0.386, 0.472, 0.142.

=== user ===
How does a transformer actually turn its last layer into a next word? A small example would help.

=== assistant ===
The last step is the **language modelling head**. It takes the output of the final layer at the last position, a vector $h$ of size d, and turns it into a probability for every word of the vocabulary. It works in two steps:

1. **Unembedding:** multiply $h$ by the transpose of the embedding matrix, $E^T$. This gives one score per word, called a logit: $u = h E^T$.
2. **Softmax:** turn the logits into probabilities that sum to 1: $y = \text{softmax}(u)$.

**A tiny example.** Take a vocabulary of three words with embeddings of size 2: *cat* = (1, 0), *dog* = (0.8, 0.6), *car* = (0, 1). Suppose the final vector is $h = (2, 1)$.

Logits, one dot product per word:

- *cat*: $2 \times 1 + 1 \times 0 = 2$
- *dog*: $2 \times 0.8 + 1 \times 0.6 = 2.2$
- *car*: $2 \times 0 + 1 \times 1 = 1$

Softmax: $e^{2} \approx 7.389$, $e^{2.2} \approx 9.025$, $e^{1} \approx 2.718$, and their sum is $7.389 + 9.025 + 2.718 = 19.132$. So:

- $P(\text{cat}) = 7.389 / 19.132 \approx 0.386$
- $P(\text{dog}) = 9.025 / 19.132 \approx 0.472$
- $P(\text{car}) = 2.718 / 19.132 \approx 0.142$

*dog* is the most likely next word, because its embedding points most in the direction of $h$. The model then picks or samples a word from these probabilities.

The same matrix $E$ turns words into vectors at the input and scores words at the output. This is called weight tying.

id: team-malak-ext-015
slot: MAL-E15
record_type: extension
task_type: concept_explanation
chapter: 9
lo_ids: ["9.1"]
topic: Static vs contextual embeddings; intuition of attention
structure: what the simplified attention computes precisely, and what it cannot do
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: attention is a weighted sum with softmax weights over the current and earlier tokens; the simplified version uses one vector for three roles, which queries, keys and values separate; contextual vectors exist only per occurrence, and a token's vector cannot use later words
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [15, 17, 18, 19, 20, 22, 23]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
I understand the intuition of attention. Can you state precisely what the simplified version computes, and what its limits and consequences are?

=== assistant ===
**What it computes.** For a token i with embedding $x_i$, the simplified attention of the slides produces

$a_i = \sum_{j \le i} \alpha_{ij} x_j$, with $\alpha_{ij} = \text{softmax}_j(x_i \cdot x_j)$

Three precise points:

- **It is a weighted sum.** The slides' formal definition of attention is exactly this: a method for computing a weighted sum of vectors.
- **The weights are a distribution.** The softmax makes them positive and sum to 1, so $a_i$ is an average of the vectors it attends to, the "self-attention distribution".
- **The sum runs over $j \le i$ only.** Attention here is left to right: the vector of token i cannot use any later token.

**Its limit.** In this simplified form, each vector plays three roles at once: it is the thing being compared ($x_i$), the thing compared against ($x_j$), and the content being summed ($x_j$ again). One vector cannot be optimized for all three. The actual attention head fixes this by projecting every token into three separate vectors with learned matrices $W^Q$, $W^K$ and $W^V$: a query for the current token, keys for the tokens it is compared with, and values for what gets summed. Similarity becomes $q_i \cdot k_j$, and the sum is over the $v_j$.

**Consequences:**

1. **A contextual embedding belongs to an occurrence, not to a word.** You cannot store one vector per word, as with word2vec: the vector of *it* has to be computed for each sentence.
2. **Distance does not matter.** A helpful word far away in the sentence contributes as directly as a neighbour, because every earlier token is scored.
3. **Layers build on each other.** Each layer combines a token's representation from the previous layer with information from its neighbours, so representations become more contextual layer by layer.

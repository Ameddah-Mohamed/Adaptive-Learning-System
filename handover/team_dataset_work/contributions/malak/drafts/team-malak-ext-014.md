id: team-malak-ext-014
slot: MAL-E14
record_type: extension
task_type: grounded_answer
chapter: 9
lo_ids: ["9.1"]
topic: Static vs contextual embeddings; intuition of attention
structure: two numbered passages, then an answer that cites them
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: attention computes the vector for it as a weighted sum of the vectors of it and the words before it, with weights from a softmax over dot-product scores, so chicken can get a large weight; it cannot look at tired, which comes later
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [10, 14, 17, 18, 19]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
### Course material (numbered):
[1] Static embeddings such as word2vec give a word one fixed vector. In "The chicken didn't cross the road because it was too tired", "it" gets the same vector as in "... because it was too wide", although it means the chicken in one and the road in the other. Having read only "... because it", a model cannot yet know which one "it" refers to.
[2] Attention computes a token's new vector as a weighted sum. In its simplest form, the vector a_i for token i combines the embeddings x_j of token i and the tokens before it (j ≤ i): each x_j is scored by its dot product with x_i, a softmax turns the scores into weights, and a_i is the weighted sum of the x_j. Attention works left to right: a token never uses later tokens.

### Student question:
In "The chicken didn't cross the road because it was too tired", how can a model give "it" a representation connected to "chicken"? And can "it" use the word "tired" to decide?

=== assistant ===
**How "it" gets connected to "chicken".** A static embedding cannot do it, because "it" has the same vector in every sentence [1]. Attention computes a new vector for "it" instead [2]:

1. Each token up to and including "it" (*The*, *chicken*, …, *because*, *it*) is scored by the dot product of its embedding with that of "it".
2. A softmax turns the scores into weights.
3. The new vector is the weighted sum of those embeddings.

If *chicken* gets a large weight, the new vector for "it" carries much of *chicken*'s information, which connects the two.

**Can "it" use "tired"?** Not at its own position. Attention works left to right, so the vector for "it" combines only "it" and earlier words [2], and *tired* comes later. This matches [1]: at "it", the model cannot yet tell whether it refers to the chicken or the road. The deciding word, *tired* or *wide*, is only available to the tokens from that point on [2].

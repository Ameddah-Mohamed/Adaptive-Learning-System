id: team-malak-ext-057
slot: MAL-E57
record_type: extension
task_type: tutoring_dialogue
chapter: 9
lo_ids: ["9.5"]
topic: Parallel attention with matrices, causal masking, quadratic cost
structure: tutoring_dialogue:changed_question, 4 tokens with a causal mask, then 8 tokens, then no mask
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: 4 tokens give 16 scores, 6 masked and 10 kept; 8 tokens give 64 scores, 28 masked and 36 kept, four times as many; without the mask all 64 are used
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [45, 46, 47, 48, 49, 50, 51]}]
dialogue.student_state: changed_question
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Answer 2 repeats the counting of answer 1 with N = 8 instead of 4; answer 3 removes the mask from the 8-token case of answer 2.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
For one attention head in a causal language model, a sequence has 4 tokens. How many attention scores does QKᵀ contain, and how many does the mask remove?

=== assistant ===
Packing the N = 4 token embeddings as rows of a matrix X, the head computes Q and K for all tokens at once, and one matrix product $QK^T$ gives every query-key score. Its shape is [N × N], so:

$4 \times 4 = 16$ scores

Row i holds the scores of token i against every token, including the ones after it. In a language model, a token must not see the future: guessing the next word is easy if you already know it. So the mask adds $-\infty$ to every cell above the diagonal, and the softmax turns those cells into 0.

The cells above the diagonal: row 1 has 3, row 2 has 2, row 3 has 1, row 4 has 0, so $3 + 2 + 1 = 6$ are masked, and $16 - 6 = 10$ are kept.

Then the scores are divided by $\sqrt{d_k}$, passed through the softmax and multiplied by V, giving one attention vector per token.

=== user ===
and if the sequence has 8 tokens instead?

=== assistant ===
The method is the same; only N changes from 4 to 8.

- Scores: $8 \times 8 = 64$
- Masked cells above the diagonal: rows 1 to 7 have 7, 6, …, 1 of them. That is half of the $8 \times 7$ off-diagonal cells: $8 \times 7 / 2 = 28$
- Kept: $64 - 28 = 36$

Doubling the length multiplied the number of scores by $64 / 16 = 4$. This is what the slides mean by attention being quadratic in the input length: N tokens need N × N scores, which makes very long documents, like entire novels, expensive to process, even though modern models do handle contexts of thousands or tens of thousands of tokens.

=== user ===
what if the model is not a causal language model and doesn't use the mask at all?

=== assistant ===
Then nothing is removed: every token may attend to every token, before and after it, and all 64 scores of the 8-token sequence are used. The cost stays quadratic, because $QK^T$ is still an [8 × 8] matrix; the mask never made the matrix smaller, it only set some cells to $-\infty$ before the softmax. Dropping the mask makes sense only when the model is not predicting the next word, because otherwise each token could simply look at the word it has to predict.

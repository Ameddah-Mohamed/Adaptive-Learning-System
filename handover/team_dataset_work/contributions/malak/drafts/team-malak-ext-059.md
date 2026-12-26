id: team-malak-ext-059
slot: MAL-E59
record_type: extension
task_type: tutoring_dialogue
chapter: 10
lo_ids: ["10.6"]
topic: Evaluation (perplexity), scaling laws, estimating parameter counts (KV cache: NOT on slides)
structure: tutoring_dialogue:changed_question, GPT-3 estimate, then a smaller feedforward layer, then Llama 3.1
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: per layer 2d(2 d_attn + d_ff), which is 12 d squared under the slides' assumption: about 174 billion for GPT-3; with d_ff = 2d it becomes 8 d squared, about 116 billion; for Llama 3.1, 126 layers and d = 16,384 give about 406 billion against the stated 405 billion, embeddings excluded
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [52, 55]}]
dialogue.student_state: changed_question
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Answer 2 keeps the formula of answer 1 and reuses its product 96 x 12288^2, changing only d_ff; answer 3 returns to the assumption of answer 1 with Llama's numbers.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: Arithmetic checked in Python: 173,946,175,488; 115,964,116,992; 405,874,409,472; 128,000 x 16,384 = 2,097,152,000.

=== user ===
How does the slides' formula estimate GPT-3's non-embedding parameters? Show every approximation.

=== assistant ===
The formula, ignoring biases, is

$N \approx 2 d \, n_{layer} (2 d_{attn} + d_{ff})$

where d is the model dimension, $d_{attn}$ the self-attention size and $d_{ff}$ the feedforward size. Embeddings are not counted.

**Approximation 1:** biases are ignored. **Approximation 2:** the slides assume $d_{attn} = d$ and $d_{ff} = 4d$. Then each layer has $2d(2d + 4d) = 12 d^2$ parameters, so $N \approx 12 \, n_{layer} \, d^2$.

For GPT-3, $n_{layer} = 96$ and d = 12,288:

- $12288^2 = 150{,}994{,}944$
- $96 \times 150{,}994{,}944 = 14{,}495{,}514{,}624$
- $12 \times 14{,}495{,}514{,}624 = 173{,}946{,}175{,}488$, about 173.9 billion

This is close to the official 175 billion.

=== user ===
What if the feedforward layer were only 2d instead of 4d?

=== assistant ===
Approximation 1, the general formula and $d_{attn} = d$ still hold; only $d_{ff}$ changes. Each layer now has $2d(2d + 2d) = 8 d^2$ parameters instead of $12 d^2$.

Reusing $96 \times 12288^2 = 14{,}495{,}514{,}624$ from before:

$8 \times 14{,}495{,}514{,}624 = 115{,}964{,}116{,}992$, about 116.0 billion

That is two thirds of the previous estimate, because the feedforward part went from $8d^2$ to $4d^2$ per layer while attention stayed at $4d^2$.

=== user ===
Back to the slides' assumption: what does it give for Llama 3.1 405B?

=== assistant ===
The slides give 126 layers and d = 16,384, so with $N \approx 12 \, n_{layer} \, d^2$:

- $16384^2 = 268{,}435{,}456$
- $126 \times 268{,}435{,}456 = 33{,}822{,}867{,}456$
- $12 \times 33{,}822{,}867{,}456 = 405{,}874{,}409{,}472$, about 405.9 billion

This is close to the stated 405 billion. Treat that closeness with some caution: the estimate is only as good as the assumption on $d_{attn}$ and $d_{ff}$, which the slides do not confirm for Llama. The embeddings are left out too: a 128K vocabulary times 16,384 dimensions is roughly 2.1 billion more parameters.

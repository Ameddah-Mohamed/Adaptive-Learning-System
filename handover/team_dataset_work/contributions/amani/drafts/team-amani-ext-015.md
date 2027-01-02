id: team-amani-ext-015
slot: AMA-E15
record_type: extension
task_type: multi_step_exercise
chapter: 10
lo_ids: ["10.6"]
topic: Evaluation (perplexity), scaling laws, estimating parameter counts (KV cache: NOT on slides)
structure: origin of the rule, substitution, embeddings, list of approximations
difficulty: beginner
request_style: none
answer_key.type: number
answer_key.value: 84934656
provenance.author: amani
provenance.created: 2027-01-01
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [52, 55]}]
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Estimate the number of parameters of a GPT-style model from its width and number of layers. State every approximation.

=== user ===
A GPT-style decoder has $n = 12$ layers and width $d = 768$.

1. Estimate its non-embedding parameters with $N \approx 2 d n (2 d_{attn} + d_{ff})$, using $d_{attn} = d$ and $d_{ff} = 4d$. Explain where the rule comes from.
2. Add token embeddings for a vocabulary of 50,257 and position embeddings for 1,024 positions.
3. State every approximation.

=== assistant ===
**1. Where the rule comes from.** Per layer, attention has four $d \times d_{attn}$ matrices ($W^Q$, $W^K$, $W^V$, $W^O$), which is $4 d d_{attn} = 2d \cdot 2 d_{attn}$. The feedforward layer has two matrices, $d \times d_{ff}$ and $d_{ff} \times d$, which is $2 d d_{ff}$. Together $2d(2 d_{attn} + d_{ff})$ per layer, times $n$ layers.

With $d_{attn} = d$ and $d_{ff} = 4d$: $2d + 4d = 6d$, and $2d \cdot 6d = 12 d^2$ per layer.

$d^2 = 768 \times 768 = 589{,}824$

$12 \times 589{,}824 = 7{,}077{,}888$ per layer

$7{,}077{,}888 \times 12 = 84{,}934{,}656$, about 85 million

**Check.** With $n = 96$ and $d = 12{,}288$ the same rule gives the slide's 175 billion for GPT-3.

**2. Embeddings.**

Tokens: $50{,}257 \times 768 = 38{,}597{,}376$

Positions: $1{,}024 \times 768 = 786{,}432$

$84{,}934{,}656 + 38{,}597{,}376 = 123{,}532{,}032$

$123{,}532{,}032 + 786{,}432 = 124{,}318{,}464$, about 124 million

With a tied language-model head the output layer adds nothing; an untied one would add another 38.6 million.

**3. Approximations.**

- Biases and layer-norm parameters are ignored: $4d$ attention biases, $5d$ feedforward biases and $4d$ layer-norm weights, so $13 \times 768 = 9{,}984$ per layer and $9{,}984 \times 12 = 119{,}808$ in all, about 0.14% of $N$.
- All heads together have width $d$ ($d_{attn} = d$) and the feedforward layer has $4d$ units.
- Embeddings are counted separately, and the head is tied to them.

**Result:** $N \approx 12 n d^2 = 84{,}934{,}656$ (about 85 million) non-embedding parameters; with embeddings about $124{,}318{,}464$.

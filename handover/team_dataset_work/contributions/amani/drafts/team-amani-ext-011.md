id: team-amani-ext-011
slot: AMA-E11
record_type: extension
task_type: multi_step_exercise
chapter: 9
lo_ids: ["9.5"]
topic: Parallel attention with matrices, causal masking, quadratic cost
structure: count per row, sum, general formula, doubling
difficulty: beginner
request_style: none
answer_key.type: number
answer_key.value: 21
provenance.author: amani
provenance.created: 2027-01-01
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [49, 50, 51]}]
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Count the positions a token may attend to in a causal model of N tokens, in total and per row, and see what happens when N doubles.

=== user ===
A causal transformer processes $N$ tokens. Token $i$ may attend to itself and to every earlier token.

1. For $N = 6$: how many positions may each row of the score matrix use, how many (query, key) pairs are allowed in total, and how many cells are masked?
2. Give formulas for $N$ tokens.
3. What happens to the allowed pairs and to the full score matrix when $N$ doubles to 12?

=== assistant ===
**Why a mask.** $QK^T$ holds a score for every (query, key) pair, including keys that come later. The causal mask adds $-\infty$ to those cells, in the upper triangle, so the softmax gives them weight 0.

**1. $N = 6$.** Row $i$ may use positions 1 to $i$, so the rows allow 1, 2, 3, 4, 5 and 6 positions.

$1 + 2 + 3 = 6$

$6 + 4 + 5 = 15$

$15 + 6 = 21$ allowed pairs

The full matrix has $6 \times 6 = 36$ cells, so $36 - 21 = 15$ are masked.

**2. Formulas.** The allowed pairs are $1 + 2 + \dots + N = N(N + 1) / 2$ and the masked cells $N(N - 1) / 2$.

Check with $N = 6$: $6 \cdot 7 = 42$ and $42 / 2 = 21$; $6 \cdot 5 = 30$ and $30 / 2 = 15$.

**3. $N = 12$.**

$12 \cdot 13 = 156$ and $156 / 2 = 78$ allowed pairs

$12 \times 12 = 144$ cells in the full matrix

Growth: $78 / 21 \approx 3.71$ and $144 / 36 = 4$.

Doubling $N$ multiplies the score matrix by 4: attention cost is quadratic in the length. The mask removes a bit less than half of the cells, but the allowed pairs still grow almost fourfold, and the ratio approaches 4 as $N$ grows.

**Result:** the rows allow 1 to 6 positions, 21 allowed pairs and 15 masked cells out of 36; in general $N(N + 1)/2$ allowed and $N(N - 1)/2$ masked; at $N = 12$, 78 allowed pairs (about 3.7 times as many) in a matrix of 144 cells (4 times as many).

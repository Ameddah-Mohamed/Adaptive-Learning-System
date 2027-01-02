id: team-amani-ext-009
slot: AMA-E09
record_type: extension
task_type: multi_step_exercise
chapter: 9
lo_ids: ["9.2"]
topic: Attention head: Q, K, V projections, scaled dot product, softmax weights
structure: shapes, projections by row selection, dot products, scaling, mask
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: q1 = (2, 1), q2 = (1, 2), k1 = (1, 1), k2 = (2, 0), v1 = (2, 1), v2 = (1, 3); scaled scores about [[2.1213, 2.8284], [2.1213, 1.4142]]; a causal mask removes entry (1, 2)
provenance.author: amani
provenance.created: 2027-01-01
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [20, 22, 23, 29, 50]}]
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Two token vectors and small matrices W_Q, W_K, W_V: compute Q, K, V and the scaled score matrix.

=== user ===
Two tokens have embeddings of size $d = 3$: $x_1 = (1, 0, 1)$ and $x_2 = (0, 1, 1)$, as row vectors. One attention head with $d_k = 2$ uses

$W^Q$ with rows $(1, 0)$, $(0, 1)$, $(1, 1)$; $W^K$ with rows $(0, 1)$, $(1, 0)$, $(1, 0)$; and $W^V$ with rows $(1, 0)$, $(0, 2)$, $(1, 1)$.

1. Compute $q_i = x_i W^Q$, $k_i = x_i W^K$ and $v_i = x_i W^V$ for both tokens.
2. Compute the scaled score matrix with entries $q_i \cdot k_j / \sqrt{d_k}$, to four decimals.
3. Which entry does a causal model mask?

=== assistant ===
**Shapes.** $(1 \times 3)(3 \times 2)$ gives $1 \times 2$ vectors; the scores are $2 \times 2$, queries by keys. Dividing by $\sqrt{d_k}$ stops them growing with the dimension.

**1. Projections.** With 0/1 entries, $x W$ is the sum of the rows of $W$ where $x$ has a 1: rows 1 and 3 for $x_1$, rows 2 and 3 for $x_2$.

$q_1 = (1, 0) + (1, 1) = (2, 1)$ and $q_2 = (0, 1) + (1, 1) = (1, 2)$

$k_1 = (0, 1) + (1, 0) = (1, 1)$ and $k_2 = (1, 0) + (1, 0) = (2, 0)$

$v_1 = (1, 0) + (1, 1) = (2, 1)$ and $v_2 = (0, 2) + (1, 1) = (1, 3)$

**2. Dot products.** Multiply matching entries, then add. In full for one entry:

$q_1 \cdot k_2 = 2 \cdot 2 + 1 \cdot 0 = 4 + 0 = 4$

The others the same way: $q_1 \cdot k_1 = 2 + 1 = 3$, $q_2 \cdot k_1 = 1 + 2 = 3$, $q_2 \cdot k_2 = 2 + 0 = 2$.

So $QK^T$ has rows $(3, 4)$ and $(3, 2)$. Scale by $\sqrt{2} \approx 1.41421$:

$3 / 1.41421 \approx 2.1213$, $4 / 1.41421 \approx 2.8284$, $2 / 1.41421 \approx 1.4142$

Check: $2.1213 \cdot 1.41421 \approx 3.0000$.

**3. Mask.** Token 1 must not see token 2: entry (1, 2) gets $-\infty$, so weight 0. It is row 1's largest score; unmasked, token 1 would look mostly at the future.

**Result:** $q = (2, 1), (1, 2)$; $k = (1, 1), (2, 0)$; $v = (2, 1), (1, 3)$; scaled scores $\approx$ rows $(2.1213, 2.8284)$ and $(2.1213, 1.4142)$; the mask removes entry (1, 2).

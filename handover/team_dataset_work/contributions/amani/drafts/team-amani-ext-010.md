id: team-amani-ext-010
slot: AMA-E10
record_type: extension
task_type: multi_step_exercise
chapter: 9
lo_ids: ["9.3"]
topic: Multi-head attention: why, shapes, concatenation, W^O, parameter counts
structure: split, concatenate, one entry in full, shape check
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: d_k = d_v = 2, each W_i is 4 x 2 and W^O is 4 x 4; concatenation rows (1, 0, 2, 1) and (0, 1, 0, -1); output A rows (3, 0, 1, 2) and (0, 1, 0, -1), shape 2 x 4
provenance.author: amani
provenance.created: 2027-01-01
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [53, 54, 67]}]
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Two heads on two tokens with d = 4: split, one output per head (given), concatenate, multiply by W_O.

=== user ===
Multi-head attention with model width $d = 4$ and $h = 2$ heads runs on $N = 2$ tokens.

1. What is $d_k = d_v$ per head, and what are the shapes of each head's $W^Q_i$, $W^K_i$, $W^V_i$ and of $W^O$?
2. The heads give these outputs (rows are tokens): head 1 has rows $(1, 0)$ and $(0, 1)$; head 2 has rows $(2, 1)$ and $(0, -1)$. Concatenate them.
3. $W^O$ has rows $(1, 0, 0, 1)$, $(0, 1, 1, 0)$, $(1, 0, 0, 0)$, $(0, 0, 1, 1)$. Compute $A = \text{Concat} \cdot W^O$ and check its shape.

=== assistant ===
**1. Split.** The heads share the model width: $d_k = d_v = 4 / 2 = 2$. Each head projects a 4-dimensional token to 2 dimensions, so $W^Q_i$, $W^K_i$ and $W^V_i$ are $4 \times 2$, and each head outputs $N \times d_v = 2 \times 2$. $W^O$ maps the concatenated $h d_v = 4$ features back to $d = 4$: it is $4 \times 4$.

**2. Concatenate** along the features, token by token:

- token 1: $(1, 0)$ then $(2, 1)$, giving $(1, 0, 2, 1)$
- token 2: $(0, 1)$ then $(0, -1)$, giving $(0, 1, 0, -1)$

The result is $2 \times 4$, that is $N \times h d_v$.

**3. Multiply.** Entry $(i, j)$ of $A$ is row $i$ of the concatenation times column $j$ of $W^O$. The columns of $W^O$ are $(1, 0, 1, 0)$, $(0, 1, 0, 0)$, $(0, 1, 0, 1)$ and $(1, 0, 0, 1)$. In full for one entry:

$A_{11}$: the products are $1 \cdot 1 = 1$, $0 \cdot 0 = 0$, $2 \cdot 1 = 2$ and $1 \cdot 0 = 0$, so $A_{11} = 1 + 2 = 3$

The others keep only the products with two non-zero factors:

Token 1: $A_{12} = 0$, $A_{13} = 0 + 1 = 1$, $A_{14} = 1 + 1 = 2$

Token 2: $A_{21} = 0$, $A_{22} = 1$, $A_{23} = 1 + (-1) = 0$, $A_{24} = 0 + (-1) = -1$

**Why $W^O$.** It mixes the heads: $A_{11} = 3$ combines head 1's value 1 with head 2's value 2.

**Shape check.** $(2 \times 4)(4 \times 4)$ gives $2 \times 4 = N \times d$, the shape of the input, so the residual connection can add $A$ to it.

**Result:** $d_k = d_v = 2$; $W^Q_i$, $W^K_i$, $W^V_i$ are $4 \times 2$ and $W^O$ is $4 \times 4$; the concatenation has rows $(1, 0, 2, 1)$ and $(0, 1, 0, -1)$; $A$ has rows $(3, 0, 1, 2)$ and $(0, 1, 0, -1)$, shape $2 \times 4$.

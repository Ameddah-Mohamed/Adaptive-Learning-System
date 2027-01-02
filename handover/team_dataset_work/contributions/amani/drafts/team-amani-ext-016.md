id: team-amani-ext-016
slot: AMA-E16
record_type: extension
task_type: derivation
chapter: 10
lo_ids: ["10.7"]
topic: Parameter-efficient finetuning: LoRA
structure: shape check, two justified steps, consequences, numerical check
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: (xA)B = x(AB) by associativity and xW + x(AB) = x(W + AB) by distributivity, so LoRA is one layer with weight W + AB: train only A and B, then merge W' = W + AB for inference at no extra cost; the check gives (-1, 1) both ways
provenance.author: amani
provenance.created: 2027-01-01
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [57, 58, 60]}]
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Derive why xW + (xA)B equals x(W + AB), and what this means for training and for merging a LoRA adapter.

=== user ===
LoRA keeps a pretrained matrix $W$ ($d \times d_k$) frozen and trains $A$ ($d \times r$) and $B$ ($r \times d_k$). For a row vector $x$ ($1 \times d$) the forward pass computes $h = xW + xAB$.

1. Check that every term has shape $1 \times d_k$.
2. Derive $xW + (xA)B = x(W + AB)$, naming the rule behind each step.
3. What does the identity mean for training, and for using the adapter after training?
4. Verify it with $x = (1, 2)$, $W$ the $2 \times 2$ identity, $A = (1, -1)^T$ and $B = (2, 1)$.

=== assistant ===
**1. Shapes.** $xW$: $(1 \times d)(d \times d_k)$ gives $1 \times d_k$. $xA$: $(1 \times d)(d \times r)$ gives $1 \times r$, and $(xA)B$: $(1 \times r)(r \times d_k)$ gives $1 \times d_k$. $AB$ is $(d \times r)(r \times d_k)$, that is $d \times d_k$: the shape of $W$, so $W + AB$ is defined. (The slide also writes $BA$; with these shapes only $AB$ fits.)

**2. Derivation.**

$xW + (xA)B$

$= xW + x(AB)$, because matrix multiplication is associative when the shapes chain

$= x(W + AB)$, because multiplication distributes over addition: $xP + xQ = x(P + Q)$ for $P$ and $Q$ of the same shape

So LoRA is exactly one linear layer with weight $W + AB$. The update $AB$ has rank at most $r$, because it passes through $r$ dimensions.

**3. Consequences.**

- Training: gradients reach only $A$ and $B$. There are $r(d + d_k)$ trainable parameters instead of $d d_k$. For the slide's $d = 512$, $d_k = 64$, $r = 8$: $512 + 64 = 576$ and $8 \times 576 = 4{,}608$, against $512 \times 64 = 32{,}768$.
- After training: compute $W' = W + AB$ once and use it in place of $W$. Inference is one matrix product of the original shape, with no extra cost. For another task, subtract $AB$ and add a different adapter.

**4. Numerical check.**

Left side: $xW = (1, 2)$, and $xA = 1 \cdot 1 + 2 \cdot (-1) = 1 + (-2) = -1$

$(xA)B = -1 \cdot (2, 1) = (-2, -1)$

$(1, 2) + (-2, -1) = (-1, 1)$

Right side: $AB$ has rows $1 \cdot (2, 1) = (2, 1)$ and $-1 \cdot (2, 1) = (-2, -1)$, so $W + AB$ has rows $(3, 1)$ and $(-2, 0)$.

First entry: $1 \cdot 3 + 2 \cdot (-2) = 3 + (-4) = -1$

Second entry: $1 \cdot 1 + 2 \cdot 0 = 1 + 0 = 1$

Both sides give $(-1, 1)$.

**Result:** $(xA)B = x(AB)$ by associativity and $xW + x(AB) = x(W + AB)$ by distributivity; train only $A$ and $B$, then merge $W' = W + AB$ for inference at no extra cost; the check gives $(-1, 1)$ both ways.

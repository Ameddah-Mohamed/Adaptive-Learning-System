id: team-amani-ext-004
slot: AMA-E04
record_type: extension
task_type: derivation
chapter: 7
lo_ids: ["7.6"]
topic: Training: loss, computation graphs, chain rule, backpropagation
structure: local derivatives, chain rule node by node, numbers, finite-difference check
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: dL/dv = a - y; dL/dw = (a - y)x, dL/db = a - y, dL/dx = (a - y)w; at w = 0.5, x = 2, b = -1, y = 1 these are -1, -0.5 and -0.25
provenance.author: amani
provenance.created: 2027-01-01
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch07", "pdf_pages": [67, 72, 74, 76, 84]}]
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Derive all gradients of a small computation graph with the chain rule, from the loss back to the inputs.

=== user ===
A single sigmoid unit is trained with the cross-entropy loss. Its computation graph is

$u = w x$, $v = u + b$, $a = \sigma(v)$, $L = -[y \log a + (1 - y) \log(1 - a)]$.

1. Derive $\partial L / \partial a$ and $\partial a / \partial v$, and from them $\partial L / \partial v$.
2. Use the chain rule to derive $\partial L / \partial w$, $\partial L / \partial b$ and $\partial L / \partial x$.
3. Evaluate all of them for $w = 0.5$, $x = 2$, $b = -1$ and $y = 1$.

=== assistant ===
**Why the chain rule.** $L$ reaches $w$ only through $a$, $v$ and $u$, so $\partial L / \partial w$ is the product of the local derivatives on that path, built from the loss backwards.

**1. From $L$ back to $v$.**

$\log a$ has derivative $1/a$; $\log(1 - a)$ has derivative $-1/(1 - a)$ (inner derivative $-1$). So

$\frac{\partial L}{\partial a} = -\frac{y}{a} + \frac{1 - y}{1 - a}$

Since $\sigma' = \sigma(1 - \sigma)$, $\frac{\partial a}{\partial v} = a(1 - a)$. Multiply, term by term:

$\frac{y}{a} \cdot a(1 - a) = y(1 - a)$ and $\frac{1 - y}{1 - a} \cdot a(1 - a) = (1 - y)a$

$\frac{\partial L}{\partial v} = -y(1 - a) + (1 - y)a$

$= -y + ya + a - ya$

$= a - y$

The gradient at $v$ is prediction minus target.

**2. Back to the inputs.** Local derivatives: $v = u + b$ gives 1 for both $u$ and $b$; $u = wx$ gives $x$ for $w$ and $w$ for $x$.

Write $g_v$ for $\partial L / \partial v$, and so on.

$g_b = g_v \cdot 1 = a - y$ and $g_u = g_v \cdot 1 = a - y$

$g_w = g_u \cdot x = (a - y)x$ and $g_x = g_u \cdot w = (a - y)w$

**3. Numbers.** Forward pass first, since the gradients need $a$.

$u = 0.5 \cdot 2 = 1$

$v = 1 + (-1) = 0$

$e^{0} = 1$, so $a = 1 / (1 + 1) = 0.5$

$g_v = g_b = 0.5 - 1 = -0.5$

$g_w = -0.5 \cdot 2 = -1$

$g_x = -0.5 \cdot 0.5 = -0.25$

**Check.** The prediction 0.5 is below the target 1, so all gradients are negative. Finite difference: $L \approx 0.68320$ at $w = 0.51$ and $0.69315$ at $w = 0.5$, a slope of $-0.00995 / 0.01 \approx -0.995 \approx g_w$.

**Result:** $g_v = a - y$, so $g_w = (a - y)x$, $g_b = a - y$, $g_x = (a - y)w$; here $g_w = -1$, $g_b = -0.5$, $g_x = -0.25$.

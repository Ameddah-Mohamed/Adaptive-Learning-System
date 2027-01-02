id: team-amani-ext-005
slot: AMA-E05
record_type: extension
task_type: multi_step_exercise
chapter: 8
lo_ids: ["8.1"]
topic: RNN recurrence, inference, unrolling, training (BPTT)
structure: shapes, unrolled table, count and sharing
difficulty: beginner
request_style: none
answer_key.type: number
answer_key.value: 9
provenance.author: amani
provenance.created: 2027-01-01
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [5, 6, 7]}]
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Unroll an RNN over three words: list every matrix product with its shapes and say which matrices are shared.

=== user ===
An RNN reads the three words "I like tea". Each word enters as an embedding $x_t$ of size 4, the hidden state has size 3, and the output layer gives scores over a vocabulary of 6 words. The network computes $h_t = g(U h_{t-1} + W x_t)$ and $y_t = f(V h_t)$, with $h_0 = 0$ and no biases.

1. Give the shapes of $W$, $U$ and $V$.
2. Unroll the network over the three words and list every matrix-vector product with its shapes.
3. How many matrix-vector products are there, and which matrices are shared? How many weights does the network have?

=== assistant ===
**1. Shapes.** A matrix mapping size $m$ to size $n$ is $n \times m$.

- $W$ maps the input (4) to the hidden state (3): $3 \times 4$.
- $U$ maps the previous hidden state (3) to the hidden state (3): $3 \times 3$.
- $V$ maps the hidden state (3) to the vocabulary scores (6): $6 \times 3$.

**2. Unrolled over three steps.** Every step does the same three products.

| step | word | product | shapes | result |
|---|---|---|---|---|
| 1 | I | $W x_1$ | $(3 \times 4)(4 \times 1)$ | $3 \times 1$ |
| 1 | | $U h_0$ | $(3 \times 3)(3 \times 1)$ | $3 \times 1$ |
| 1 | | $V h_1$ | $(6 \times 3)(3 \times 1)$ | $6 \times 1$ |
| 2 | like | $W x_2$ | $(3 \times 4)(4 \times 1)$ | $3 \times 1$ |
| 2 | | $U h_1$ | $(3 \times 3)(3 \times 1)$ | $3 \times 1$ |
| 2 | | $V h_2$ | $(6 \times 3)(3 \times 1)$ | $6 \times 1$ |
| 3 | tea | $W x_3$ | $(3 \times 4)(4 \times 1)$ | $3 \times 1$ |
| 3 | | $U h_2$ | $(3 \times 3)(3 \times 1)$ | $3 \times 1$ |
| 3 | | $V h_3$ | $(6 \times 3)(3 \times 1)$ | $6 \times 1$ |

At each step the two $3 \times 1$ vectors are added and $g$ gives $h_t$, which feeds $U$ at the next step: the recurrence. $U h_0$ is zero but has the same form.

**3. Count and sharing.** Three products per step over three steps:

$3 \times 3 = 9$ products

The same $W$, $U$ and $V$ are used at every step. Only $h_t$ and $y_t$ are new at each step.

Weights: $3 \times 4 = 12$ in $W$, $3 \times 3 = 9$ in $U$ and $6 \times 3 = 18$ in $V$.

$12 + 9 = 21$

$21 + 18 = 39$

**Check.** Ten words would need $3 \times 10 = 30$ products but still 39 weights, so one RNN reads sequences of any length.

**Result:** $W$ is $3 \times 4$, $U$ is $3 \times 3$, $V$ is $6 \times 3$; unrolling gives 9 matrix-vector products that all reuse the same three matrices, with 39 weights in total.

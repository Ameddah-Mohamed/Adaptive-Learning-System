id: team-amani-ext-001
slot: AMA-E01
record_type: extension
task_type: multi_step_exercise
chapter: 7
lo_ids: ["7.1"]
topic: Neural unit: weighted sum, bias, activations (sigmoid, tanh, ReLU)
structure: weighted sum then three activations then comparison
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: z = -0.25; sigmoid 0.4378, tanh -0.2449, ReLU 0
provenance.author: amani
provenance.created: 2026-12-29
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch07", "pdf_pages": [5, 6, 12]}]
verification.status: author_checked
verification.author_check: Recomputed z and all three activations with a small program and compared the definitions with the cited slides.
verification.notes: Amani checked the original at 89c46bc. Codex edited the explanation after submission. Independent human review remains pending.

# TASK: One neuron, the same weighted sum, three activations (sigmoid, tanh, ReLU). Compare the three outputs.

=== user ===
A neural unit has two inputs $x_1 = 2$ and $x_2 = -1$, weights $w_1 = 0.5$ and $w_2 = 1.5$, and bias $b = 0.25$.

1. Compute the weighted sum $z = w_1 x_1 + w_2 x_2 + b$.
2. Compute the output of the unit for each of the three activations sigmoid, tanh and ReLU. Round to four decimals.
3. The three outputs differ although $z$ is the same. Explain why.

=== assistant ===
**1. Weighted sum.** Multiply each input by its weight, then add the bias.

$w_1 x_1 = 0.5 \times 2 = 1$

$w_2 x_2 = 1.5 \times (-1) = -1.5$

$z = 1 + (-1.5) + 0.25 = -0.25$

The same $z = -0.25$ now goes into each activation.

**2a. Sigmoid.** $\sigma(z) = \frac{1}{1 + e^{-z}}$. With $z = -0.25$ the exponent is $-z = 0.25$.

$e^{0.25} \approx 1.2840$

$1 + 1.2840 = 2.2840$

$\sigma(-0.25) \approx \frac{1}{2.2840} \approx 0.4378$

**2b. tanh.** $\tanh(z) = \frac{e^{z} - e^{-z}}{e^{z} + e^{-z}}$. We need $e^{-0.25}$ and $e^{0.25}$.

$e^{-0.25} \approx 0.7788$

Numerator: $0.7788 - 1.2840 = -0.5052$

Denominator: $0.7788 + 1.2840 = 2.0628$

$\tanh(-0.25) \approx \frac{-0.5052}{2.0628} \approx -0.2449$

**2c. ReLU.** $\text{ReLU}(z) = \max(0, z)$.

$\max(0, -0.25) = 0$

**3. Why the outputs differ.** Each activation maps $z$ to a different range.

- Sigmoid squeezes every $z$ into $(0, 1)$, and $\sigma(0) = 0.5$. Our $z$ is a little below 0, so the output is a little below 0.5. The output is never negative.
- tanh squeezes $z$ into $(-1, 1)$ and is centred at 0. It keeps the sign: a negative $z$ gives a negative output. For a $z$ this close to 0, the output $-0.2449$ is almost $z$ itself.
- ReLU passes positive values unchanged and sets every negative value to 0. Here the unit is switched off: it outputs exactly 0, whatever the size of the negative $z$.

So the weights and the bias decide $z$, but the activation decides what the next layer receives: a value between 0 and 1, a signed value, or exactly zero in this ReLU example.

**Result:** $z = -0.25$; sigmoid $\approx 0.4378$, tanh $\approx -0.2449$, ReLU $= 0$

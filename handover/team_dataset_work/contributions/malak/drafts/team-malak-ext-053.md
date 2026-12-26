id: team-malak-ext-053
slot: MAL-E53
record_type: extension
task_type: tutoring_dialogue
chapter: 7
lo_ids: ["7.1"]
topic: Neural unit: weighted sum, bias, activations (sigmoid, tanh, ReLU)
structure: tutoring_dialogue:changed_question, one unit with sigmoid, then tanh and ReLU, then a new bias
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: z = 0.2 gives sigmoid 0.55, tanh 0.197 and ReLU 0.2; with bias -0.6, z = -0.2 gives sigmoid 0.45, tanh -0.197 and ReLU 0
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch07", "pdf_pages": [4, 5, 6, 7, 9, 12]}]
dialogue.student_state: changed_question
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Answer 2 keeps z = 0.2 from answer 1 and changes only the activation; answer 3 keeps the sum 0.4 of the products from answer 1 and changes only the bias.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: Values checked in Python: sigmoid(0.2) = 0.550, tanh(0.2) = 0.197, sigmoid(-0.2) = 0.450.

=== user ===
A neural unit has weights w = [0.4, −0.6, 1.0] and bias b = −0.2. For input x = [1.0, 0.5, 0.3], what's its output with a sigmoid activation?

=== assistant ===
A unit first computes the weighted sum plus the bias, $z = w \cdot x + b$, then applies the activation.

**Weighted sum**, one product at a time:

- $0.4 \times 1.0 = 0.4$
- $-0.6 \times 0.5 = -0.3$
- $1.0 \times 0.3 = 0.3$

$0.4 - 0.3 + 0.3 = 0.4$, and adding the bias: $0.4 - 0.2 = 0.2$. So $z = 0.2$.

**Sigmoid:** $\sigma(z) = 1 / (1 + e^{-z})$. With $e^{-0.2} \approx 0.819$:

$\sigma(0.2) = 1 / (1 + 0.819) = 1 / 1.819 \approx 0.55$

The output is about 0.55. Since z is close to 0, the sigmoid gives a value close to its midpoint 0.5.

=== user ===
same unit, but what if it used tanh instead? and ReLU?

=== assistant ===
The weighted sum does not depend on the activation, so $z = 0.2$ stays; only the last step changes.

**tanh:** $\tanh(z) = (e^{z} - e^{-z}) / (e^{z} + e^{-z})$. With $e^{0.2} \approx 1.221$ and $e^{-0.2} \approx 0.819$:

$\tanh(0.2) = (1.221 - 0.819) / (1.221 + 0.819) = 0.402 / 2.040 \approx 0.197$

**ReLU:** $\text{ReLU}(z) = \max(z, 0) = \max(0.2, 0) = 0.2$

So: sigmoid 0.55, tanh about 0.197, ReLU 0.2. The sigmoid maps everything into (0, 1), tanh into (−1, 1) and centred on 0, which is why tanh gives a value near 0 here, while ReLU simply passes positive values through.

=== user ===
now change the bias to −0.6. what happens to the three outputs?

=== assistant ===
The three products and their sum 0.4 stay the same; only the bias changes:

$z = 0.4 - 0.6 = -0.2$

Now redo the activations with $z = -0.2$:

- **Sigmoid:** $e^{0.2} \approx 1.221$, so $\sigma(-0.2) = 1 / (1 + 1.221) = 1 / 2.221 \approx 0.45$.
- **tanh:** tanh is symmetric around 0, so $\tanh(-0.2) \approx -0.197$.
- **ReLU:** $\max(-0.2, 0) = 0$.

The bias shifted z below zero. Sigmoid moved just below 0.5 and tanh just below 0, but ReLU dropped to exactly 0: for any negative z, a ReLU unit outputs nothing.

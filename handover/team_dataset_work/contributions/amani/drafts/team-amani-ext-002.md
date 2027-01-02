id: team-amani-ext-002
slot: AMA-E02
record_type: extension
task_type: multi_step_exercise
chapter: 7
lo_ids: ["7.3"]
topic: Feedforward networks: notation, layers, softmax output, parameter counts
structure: shapes, hidden layer, logits, softmax, parameter count
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 0.7311
provenance.author: amani
provenance.created: 2027-01-01
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch07", "pdf_pages": [12, 26, 30, 31]}]
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Forward pass through a network with two inputs, two hidden ReLU units and a softmax over two classes.

=== user ===
A small classifier has two inputs, one hidden layer of two ReLU units and a softmax output over two classes. It computes $z^{[1]} = W^{[1]} x + b^{[1]}$, $a^{[1]} = \text{ReLU}(z^{[1]})$, $z^{[2]} = W^{[2]} a^{[1]} + b^{[2]}$ and $\hat{y} = \text{softmax}(z^{[2]})$.

The input is $x = (1, 2)^T$. $W^{[1]}$ has the rows $(0.5, -1)$ and $(1, 0.5)$, and $b^{[1]} = (0.5, -1)^T$. $W^{[2]}$ has the rows $(1, 2)$ and $(-1, 0.5)$, and $b^{[2]} = (0, 0.5)^T$.

1. Compute the hidden layer $a^{[1]}$.
2. Compute the two logits and the class probabilities, to four decimals.
3. How many parameters does the network have?

=== assistant ===
**1. Hidden layer.** Rows of $W^{[1]}$ are hidden units, columns are inputs. Each unit takes its row times $x$, plus its bias.

Unit 1: $0.5 \cdot 1 = 0.5$ and $(-1) \cdot 2 = -2$

$z^{[1]}_1 = 0.5 + (-2) + 0.5 = -1$

Unit 2: $1 \cdot 1 = 1$ and $0.5 \cdot 2 = 1$

$z^{[1]}_2 = 1 + 1 + (-1) = 1$

ReLU: $\max(0, -1) = 0$ and $\max(0, 1) = 1$, so $a^{[1]} = (0, 1)^T$; unit 1 is switched off.

**2. Output layer.** Rows of $W^{[2]}$ are classes.

Class 1: $1 \cdot 0 = 0$ and $2 \cdot 1 = 2$, so $z^{[2]}_1 = 0 + 2 + 0 = 2$

Class 2: $(-1) \cdot 0 = 0$ and $0.5 \cdot 1 = 0.5$, so $z^{[2]}_2 = 0 + 0.5 + 0.5 = 1$

Softmax turns logits into a distribution over the classes.

$e^{2} \approx 7.3891$ and $e^{1} \approx 2.7183$

$7.3891 + 2.7183 = 10.1074$

$\hat{y}_1 \approx 7.3891 / 10.1074 \approx 0.7311$

$\hat{y}_2 \approx 2.7183 / 10.1074 \approx 0.2689$

**Check.** $0.7311 + 0.2689 = 1$, and for two classes $\sigma(2 - 1) \approx 0.7311$ too.

**3. Parameters.** Per layer $2 \times 2 = 4$ weights and 2 biases: $4 + 2 = 6$, and two layers give $6 + 6 = 12$.

**Result:** $a^{[1]} = (0, 1)$, logits $(2, 1)$, $P(\text{class 1}) \approx 0.7311$ and $P(\text{class 2}) \approx 0.2689$; 12 parameters.

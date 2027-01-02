id: team-amani-fix-049
slot: AMA-C49
record_type: correction
task_type: misconception_correction
chapter: 7
lo_ids: ["7.6"]
topic: Backpropagation
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: backpropagation only computes the gradients; the optimiser, such as SGD or Adam, uses them to update the weights.
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch07", "pdf_pages": [63, 64, 66, 70, 74]}]
original.id: v3-concept-backprop-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right in the belief, the three parts of a training step, a counterexample with two learning rates, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-049.txt. The build step adds the question.

=== assistant ===
You are right that backpropagation is at the heart of training, and people often say "backprop" for the whole training step; even the slide summary says "run backward computation to update weights". Strictly, though, backpropagation is one part of that step, and it changes no weight.

A training step has three parts:

1. **Forward pass**: compute the output $\hat{y}$ and the loss $L(\hat{y}, y)$.
2. **Backward pass, or backpropagation**: apply the chain rule backwards through the computation graph to get $\frac{\partial L}{\partial w}$ for every weight in every layer.
3. **Update**: the optimiser moves each weight against its gradient; for gradient descent, $w \leftarrow w - \eta \frac{\partial L}{\partial w}$.

Backpropagation answers "how does the loss change with each weight?". The optimiser decides what to do with that answer.

**A counterexample.** Give the same gradients to plain gradient descent with $\eta = 0.1$ and with $\eta = 0.001$. Backpropagation returns exactly the same gradients in both cases, yet every weight moves $\frac{0.1}{0.001} = 100$ times further in the first. And with $\eta = 0$, backpropagation still runs in full, but no weight changes. If backpropagation itself updated the weights, the optimiser's settings could not make this difference.

**Check yourself:** you compute all the gradients of a network with backpropagation but forget to call the optimiser step. After this training iteration, have the weights changed?

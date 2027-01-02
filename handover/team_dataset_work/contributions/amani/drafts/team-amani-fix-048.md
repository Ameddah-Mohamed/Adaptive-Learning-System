id: team-amani-fix-048
slot: AMA-C48
record_type: correction
task_type: misconception_correction
chapter: 7
lo_ids: ["7.1"]
topic: Neural Networks
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: a stack of linear layers equals one linear layer; only non-linear activations between the layers add expressive power.
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch07", "pdf_pages": [5, 6, 14, 20]}]
original.id: v3-concept-nonlinearity-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right about depth, the algebra that collapses linear layers into one, the XOR counterexample, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-048.txt. The build step adds the question.

=== assistant ===
You are right that depth gives neural networks their power. But that power comes from the non-linear activation functions between the layers, not from the number of layers alone.

Without activations, each layer computes a linear function $h = Wx + b$. Two such layers in a row give

$W^{[2]}(W^{[1]}x + b^{[1]}) + b^{[2]} = (W^{[2]}W^{[1]})x + (W^{[2]}b^{[1]} + b^{[2]})$

which is a single layer with the weight matrix $W' = W^{[2]}W^{[1]}$ and the bias $b' = W^{[2]}b^{[1]} + b^{[2]}$. The same argument works for any number of layers, so a deep linear network computes exactly what one linear layer can, and nothing more.

**A counterexample.** XOR. A single linear unit cannot compute it, because no straight line separates the inputs (0, 1) and (1, 0) from (0, 0) and (1, 1). The slides solve XOR with a two-layer network of ReLU units. Remove the ReLU, and the two layers collapse into one linear layer, which fails at XOR again.

**Check yourself:** a network has three layers with weight matrices $W^{[1]}$, $W^{[2]}$ and $W^{[3]}$, no biases and no activation functions. Which single matrix does the same job? Can this network learn XOR?

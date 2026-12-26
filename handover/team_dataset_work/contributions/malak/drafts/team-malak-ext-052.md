id: team-malak-ext-052
slot: MAL-E52
record_type: extension
task_type: tutoring_dialogue
chapter: 7
lo_ids: ["7.2"]
topic: XOR problem, perceptrons, need for hidden layers
structure: tutoring_dialogue:follow_up, the slides' XOR network on one input, then the role of h2, then the new representation
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: for (1, 1) the network gives h1 = 2, h2 = 1 and y = 0; h2 is active only when both inputs are 1 and cancels h1 through the weight -2; in the hidden space the XOR points become linearly separable
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch07", "pdf_pages": [14, 18, 19, 20, 21]}]
dialogue.student_state: follow_up
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Turn 2 asks about h2 from the computation of answer 1; answer 2 compares (0, 1) with the (1, 1) result of answer 1; answer 3 tabulates the hidden values computed in answers 1 and 2.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
can you walk me through the XOR network from the slides for input (1, 1)? the one with h1 and h2 and ReLU

=== assistant ===
In that network, both hidden units add the two inputs with weights 1; h1 has bias 0 and h2 has bias −1. The output unit computes $1 \cdot h_1 - 2 \cdot h_2 + 0$. All three units use ReLU, $\max(z, 0)$.

For $x_1 = 1, x_2 = 1$:

- $h_1 = \text{ReLU}(1 + 1) = \text{ReLU}(2) = 2$
- $h_2 = \text{ReLU}(1 + 1 - 1) = \text{ReLU}(1) = 1$
- $y = \text{ReLU}(2 - 2 \times 1) = \text{ReLU}(0) = 0$

The output is 0, which is right: XOR of (1, 1) is 0.

=== user ===
ok and what's the point of h2? h1 alone already adds the inputs

=== assistant ===
h1 alone cannot tell (0, 1) from (1, 1) in the right way: it gives 1 for one input on and 2 for both on, and the output would have to switch off for the larger value. That is what h2 is for. Because of its bias −1, h2 is 0 unless both inputs are 1; it behaves like AND.

Then the weight −2 does the work. Compare with (1, 1) from before:

- For (0, 1): $h_1 = \text{ReLU}(0 + 1) = \text{ReLU}(1) = 1$ and $h_2 = \text{ReLU}(0 + 1 - 1) = \text{ReLU}(0) = 0$, so $y = \text{ReLU}(1 - 0) = \text{ReLU}(1) = 1$.
- For (1, 1): h2 switched on and subtracted $2 \times 1 = 2$, exactly cancelling $h_1 = 2$.

So the network computes roughly "at least one input is on, minus a penalty when both are on", which is XOR.

=== user ===
the slide says the h space is "linearly separable". what does that mean here?

=== assistant ===
Write each input as the point $(h_1, h_2)$ it produces:

| Input | $(h_1, h_2)$ | XOR |
|---|---|---|
| (0, 0) | (0, 0) | 0 |
| (0, 1) | (1, 0) | 1 |
| (1, 0) | (1, 0) | 1 |
| (1, 1) | (2, 1) | 0 |

In the original x space, no straight line separates the 1s from the 0s, which is why a single perceptron, a linear classifier, cannot compute XOR. In the h space, the two inputs with XOR = 1 land on the same point (1, 0), and a straight line can separate it from (0, 0) and (2, 1). The output unit is exactly such a linear boundary, followed by ReLU.

So the hidden layer's job is to transform the input into a representation where the problem becomes linear. Here the weights were set by hand; with learning, hidden layers find useful representations themselves.

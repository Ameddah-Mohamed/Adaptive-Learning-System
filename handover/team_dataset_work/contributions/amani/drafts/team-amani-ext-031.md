id: team-amani-ext-031
slot: AMA-E31
record_type: extension
task_type: tutoring_dialogue
chapter: 9
lo_ids: ["9.2"]
topic: Attention head: Q, K, V projections, scaled dot product, softmax weights
structure: tutoring_dialogue:stuck
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: Weights ≈ (0.330, 0.670) from the scaled scores 1.414 and 2.121; output ≈ (0.330, 1.340).
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [20, 23, 29]}]
dialogue.student_state: stuck
dialogue.misconception: 
dialogue.depends_on_earlier_turn: The tutor builds on the dot products 2 and 3 from turn 2 and the softmax weights from turn 3 to form the output.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student does not know how to start or go on. Give hints that become stronger; the result comes only in the last answer.

=== user ===
attention head: query q = (1, 2), two keys k1 = (2, 0) and k2 = (1, 1), values v1 = (1, 0) and v2 = (0, 2), d_k = 2. i need the output for this query and i'm lost

=== assistant ===
An attention head works in three stages, and each stage uses different vectors:

1. **scores**: compare the query with each key;
2. **weights**: turn the scores into numbers that sum to 1;
3. **output**: combine the values with these weights.

Start with stage 1. The comparison is a dot product, $q \cdot k_j$, divided by $\sqrt{d_k}$. What are the two dot products?

=== user ===
q·k1 = 1×2 + 2×0 = 2, q·k2 = 1×1 + 2×1 = 3. divided by sqrt(2) so 1.414 and 2.121

=== assistant ===
Both right. Stage 2 is a softmax over the two scaled scores: take $e$ to the power of each, then divide each by their sum. Keep four significant digits.

=== user ===
e^1.414 = 4.113, e^2.121 = 8.342, sum 12.455. weights 0.330 and 0.670

=== assistant ===
Correct: $\frac{4.113}{12.455} \approx 0.330$ and $\frac{8.342}{12.455} \approx 0.670$. The second key is more similar to the query, so the second token gets about two thirds of the attention.

Stage 3 uses the **values**, not the keys: $a = 0.330\, v_1 + 0.670\, v_2$.

- first component: $0.330 \times 1 + 0.670 \times 0 = 0.330 + 0 = 0.330$
- second component: $0.330 \times 0 + 0.670 \times 2 = 0 + 1.340 = 1.340$

The keys decided how much each token counts; the values decided what it contributes.

**Result:** the weights are about $(0.330, 0.670)$ and the output is about $(0.330, 1.340)$

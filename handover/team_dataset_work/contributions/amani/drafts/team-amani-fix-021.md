id: team-amani-fix-021
slot: AMA-C21
record_type: correction
task_type: calculation
chapter: 9
lo_ids: ["9.2"]
topic: Scaled Dot-Product Attention
structure: table of dot products and scaled scores, weights from the difference of the two scores, then the output one component at a time
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: scores 2 and 2, scaled to 1.4142 each, weights (0.5, 0.5), output (0.5, 0.5)
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [23, 24, 29]}]
original.id: v3-calc-attention-35a21449
original.defects: ["no_computed_step"]
original.change: Put the dot products and scaled scores in a table, computed the weights from the difference of the two scores, and built the output one component at a time.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Show every computation (family attention). Use another layout or route than in the first correction of this family.
# The question and the V3.1 answer are in shown/team-amani-fix-021.txt. The build step adds the question.

=== assistant ===
The attention weights come from the softmax of the scaled scores $s_j = \frac{q \cdot k_j}{\sqrt{d_k}}$, and the output is $\alpha_1 v_1 + \alpha_2 v_2$. The keys have two components, so $d_k = 2$ and $\sqrt{2} \approx 1.4142$.

**Step 1: scores and scaled scores.**

| key | $q \cdot k_j$ | $s_j = q \cdot k_j / \sqrt{2}$ |
|---|---|---|
| $k_1 = (1, 0)$ | $2 \cdot 1 + 1 \cdot 0 = 2 + 0 = 2$ | $\frac{2}{1.4142} \approx 1.4142$ |
| $k_2 = (0, 2)$ | $2 \cdot 0 + 1 \cdot 2 = 0 + 2 = 2$ | $\frac{2}{1.4142} \approx 1.4142$ |

The keys point in different directions, but they tie: the query's 2 on the first axis meets the 1 of $k_1$, and the query's 1 on the second axis meets the 2 of $k_2$.

**Step 2: the weights.** With two keys the softmax depends only on the difference of the scores, $\alpha_1 = \frac{1}{1 + e^{s_2 - s_1}}$.

$s_2 - s_1 \approx 1.4142 - 1.4142 = 0$

$\alpha_1 = \frac{1}{1 + e^{0}} = \frac{1}{1 + 1} = \frac{1}{2} = 0.5$

$\alpha_2 = 1 - 0.5 = 0.5$

**Step 3: the output, one component at a time.**

First component: $0.5 \cdot 1 + 0.5 \cdot 0 = 0.5 + 0 = 0.5$

Second component: $0.5 \cdot 0 + 0.5 \cdot 1 = 0 + 0.5 = 0.5$

With equal weights the output is the plain average of $v_1$ and $v_2$.

**Result:** weights $(0.5, 0.5)$, output $(0.5, 0.5)$

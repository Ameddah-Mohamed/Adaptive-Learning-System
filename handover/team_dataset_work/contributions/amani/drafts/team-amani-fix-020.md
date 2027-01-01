id: team-amani-fix-020
slot: AMA-C20
record_type: correction
task_type: calculation
chapter: 9
lo_ids: ["9.2"]
topic: Scaled Dot-Product Attention
structure: formula, dot products, scaling, softmax weights, weighted sum of the values, one step each
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: scores 2 and 2, scaled to ≈ 1.4142 each, weights (0.5, 0.5), output (0.5, 0.5)
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [23, 24, 29]}]
original.id: v3-calc-attention-2510c95b
original.defects: ["no_computed_step"]
original.change: Wrote each dot product term by term, the scaling by the square root of 2, the softmax weights and the weighted sum of the values as separate steps, and explained why equal scores give equal weights.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Show every computation (family attention).
# The question and the V3.1 answer are in shown/team-amani-fix-020.txt. The build step adds the question.

=== assistant ===
Scaled dot-product attention compares the query with every key, scales the scores, turns them into weights with a softmax and averages the values with those weights:

$\alpha_j = \text{softmax}_j\left(\frac{q \cdot k_j}{\sqrt{d_k}}\right), \qquad \text{output} = \sum_j \alpha_j v_j$

The keys have two components, so $d_k = 2$.

**Step 1: the dot products of the query with each key.**

$q \cdot k_1 = 2 \cdot 1 + 0 \cdot 0 = 2 + 0 = 2$

$q \cdot k_2 = 2 \cdot 1 + 0 \cdot 1 = 2 + 0 = 2$

The query has a 0 in its second component, so the extra 1 in $k_2$ adds nothing: both keys get the same score.

**Step 2: divide by $\sqrt{d_k}$.**

$\sqrt{2} \approx 1.4142$

$\frac{2}{\sqrt{2}} \approx \frac{2}{1.4142} \approx 1.4142$

Both scaled scores are $1.4142$.

**Step 3: the softmax weights.**

$e^{1.4142} \approx 4.1133$

$\alpha_1 \approx \frac{4.1133}{4.1133 + 4.1133} = \frac{4.1133}{8.2266} = 0.5$

$\alpha_2 = 1 - 0.5 = 0.5$

Two equal scores always give equal weights, whatever the scaling. The scaling matters only when the scores differ: it keeps large dot products from pushing the softmax towards a single key.

**Step 4: the weighted sum of the values.**

$0.5 \cdot v_1 = 0.5 \cdot (1, 0) = (0.5, 0)$

$0.5 \cdot v_2 = 0.5 \cdot (0, 1) = (0, 0.5)$

$\text{output} = (0.5 + 0, 0 + 0.5) = (0.5, 0.5)$

**Result:** weights $(0.5, 0.5)$, output $(0.5, 0.5)$

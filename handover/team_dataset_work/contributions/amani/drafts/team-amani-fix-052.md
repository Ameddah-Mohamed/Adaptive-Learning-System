id: team-amani-fix-052
slot: AMA-C52
record_type: correction
task_type: misconception_correction
chapter: 9
lo_ids: ["9.2"]
topic: Self-Attention
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: the keys only decide the weights, through their dot products with the query; the output is the weighted average of the value vectors.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [20, 22, 23, 29]}]
original.id: v3-concept-qkv-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right about the keys, the separate roles of query, key and value, a small numeric counterexample, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-052.txt. The build step adds the question.

=== assistant ===
You are right that the keys take part in computing the output, and that the output is a weighted average. But the vectors being averaged are the **values**, not the keys.

Each input $x_j$ is projected three times, with three different learned matrices: a query $q_j = x_j W^Q$, a key $k_j = x_j W^K$ and a value $v_j = x_j W^V$. The slides give each a separate role:

1. the query $q_i$ of the current token is compared with every key $k_j$ by a dot product, scaled by $\sqrt{d_k}$;
2. a softmax turns these scores into weights $\alpha_{ij}$ that sum to 1;
3. the output is $a_i = \sum_j \alpha_{ij} v_j$.

So the keys are used only in steps 1 and 2: they decide **how much** each token counts. The values decide **what** each token contributes.

**A counterexample.** Suppose the weights for two tokens come out as 0.5 and 0.5, with values $v_1 = (5, 5)$ and $v_2 = (1, 3)$. The output is the average of the values:

- first component: $0.5 \times 5 + 0.5 \times 1 = 2.5 + 0.5 = 3$
- second component: $0.5 \times 5 + 0.5 \times 3 = 2.5 + 1.5 = 4$

The output is $(3, 4)$, whatever the keys were. Since $W^K$ and $W^V$ are different matrices, the keys are in general different vectors, and averaging them would give a different result.

**Check yourself:** a head gives the weights 0.25 and 0.75 to two tokens whose values are $v_1 = (4, 0)$ and $v_2 = (0, 8)$. What is the output of the head?

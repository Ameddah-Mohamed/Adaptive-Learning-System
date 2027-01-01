id: team-amani-fix-053
slot: AMA-C53
record_type: correction
task_type: misconception_correction
chapter: 9
lo_ids: ["9.4"]
topic: Transformer Blocks
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: the feedforward layer is applied to each position separately with the same weights; only attention moves information between tokens.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [36, 37, 38, 39]}]
original.id: v3-concept-block-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right about the transformer block, why the feedforward layer works position by position, a counterexample, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-053.txt. The build step adds the question.

=== assistant ===
You are right that tokens exchange information inside a transformer block, and that the feedforward layer changes every token's vector. But the exchange happens in the attention layer, not in the feedforward layer.

The slides describe the block as one **residual stream** per token position $i$. Each component reads from the stream of position $i$ and adds its output back to it:

- the attention layer computes the output for position $i$ from the keys and values of **other** positions, so it moves information between streams;
- the feedforward layer is a 2-layer network applied to the vector of position $i$ **alone**, with the same weights at every position. Its output for position $i$ depends only on that one vector.

The layer norms also work on one vector at a time. So within a block, attention is the only step where a token can read from another token.

The feedforward layer does work on information that came from other tokens: attention has already added it to the stream. But it only transforms what is already in that one vector.

**A counterexample.** Take the vectors that enter the feedforward layer at positions 1 to 5 and change the vector at position 3 only. Because the same function is applied to each vector separately, the outputs at positions 1, 2, 4 and 5 stay exactly the same. If the layer let tokens exchange information, a change at position 3 could reach the others.

**Check yourself:** in one block, you change only the vector that enters the feedforward layer at position 7. Which positions' feedforward outputs change, and which layer of the next block can pass the change on to other positions?

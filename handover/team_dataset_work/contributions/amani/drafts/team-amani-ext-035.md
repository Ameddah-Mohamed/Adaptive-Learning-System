id: team-amani-ext-035
slot: AMA-E35
record_type: extension
task_type: tutoring_dialogue
chapter: 11
lo_ids: ["11.3"]
topic: Masked language modelling (80/10/10), NSP, training data
structure: tutoring_dialogue:stuck
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: 60 tokens are sampled (15% of 400): 48 become [MASK], 6 random tokens, 6 unchanged; the loss covers all 60.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch11", "pdf_pages": [13, 14, 15, 17]}]
dialogue.student_state: stuck
dialogue.misconception: 
dialogue.depends_on_earlier_turn: The tutor uses the student's 60 sampled tokens from turn 2 to split them 80/10/10 and to answer which tokens enter the loss.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student does not know how to start or go on. Give hints that become stronger; the result comes only in the last answer.

=== user ===
BERT masking on a training sequence of 400 tokens. how many get [MASK], how many random, how many unchanged, and how many are in the loss? i dont know where these numbers come from

=== assistant ===
BERT first chooses which tokens will be used for learning, and only then decides what to do with each of them.

The slides give the first step: a fixed share of the input tokens is sampled for learning. What share is it, and how many tokens is that out of 400?

=== user ===
15%, so 0.15 × 400 = 60 tokens

=== assistant ===
Right. Now the second step: each of these sampled tokens is treated in one of three ways, with fixed shares: replaced by `[MASK]`, replaced by a random token, or left unchanged. Do you remember the three shares? Apply them to the sampled tokens, not to all 400.

=== user ===
80% mask, 10% random, 10% unchanged. 0.8 × 60 = 48, 0.1 × 60 = 6, and 6. but are the unchanged ones in the loss? nothing happened to them

=== assistant ===
Your split is right, and yes, the unchanged ones are in the loss. The model has to predict the original token at **all** sampled positions; it does not know which ones were left unchanged. That is why they are kept: at test time there is no `[MASK]`, so the model must also produce good outputs for normal tokens.

- sampled: $0.15 \times 400 = 60$
- `[MASK]`: $0.8 \times 60 = 48$; random: $0.1 \times 60 = 6$; unchanged: 6
- in the loss: all 60 sampled positions; the other 340 tokens take part in attention only.

**Result:** 48 `[MASK]`, 6 random, 6 unchanged, and 60 tokens in the loss

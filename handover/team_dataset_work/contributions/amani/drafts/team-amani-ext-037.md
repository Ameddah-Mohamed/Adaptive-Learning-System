id: team-amani-ext-037
slot: AMA-E37
record_type: extension
task_type: tutoring_dialogue
chapter: 12
lo_ids: ["12.5"]
topic: IR evaluation: precision/recall, PR curve, interpolated precision, MAP
structure: tutoring_dialogue:stuck
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: Interpolated precision: 1.0 at recall 0.25, 0.75 at recall 0.5, and 0 at recall 1.0 (never reached).
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch12", "pdf_pages": [22, 24, 25, 26, 27]}]
dialogue.student_state: stuck
dialogue.misconception: 
dialogue.depends_on_earlier_turn: The tutor uses the precision and recall table the student builds in turn 2 to read off every interpolated value.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student does not know how to start or go on. Give hints that become stronger; the result comes only in the last answer.

=== user ===
ranked results: R, N, R, R, N, N (R = relevant), and the collection has 4 relevant documents. i need the interpolated precision at recall 0.25, 0.5 and 1.0. no idea how to start

=== assistant ===
Interpolated precision is read from a table of precision and recall **at each rank**, so build that first. Go down the list one document at a time and keep two numbers:

- precision at rank $r$: relevant documents so far, divided by $r$;
- recall at rank $r$: relevant documents so far, divided by 4, the number of relevant documents in the collection.

What are the six pairs?

=== user ===
rank 1: P 1, R 0.25. rank 2: 0.5, 0.25. rank 3: 0.667, 0.5. rank 4: 0.75, 0.75. rank 5: 0.6, 0.75. rank 6: 0.5, 0.75

=== assistant ===
All six are right. Notice that precision goes up and down while recall never decreases.

Interpolation smooths this: the interpolated precision at a recall level $r$ is the **maximum** precision at any rank whose recall is $r$ or higher. For each of 0.25, 0.5 and 1.0, find the ranks that qualify and take the largest precision among them.

=== user ===
0.25: all ranks qualify, max is 1. 0.5: ranks 3 to 6, max is 0.75. 1.0: no rank has recall 1?

=== assistant ===
Right on all three:

- recall 0.25: maximum over ranks 1 to 6, so 1.0
- recall 0.5: maximum over ranks 3 to 6, so 0.75, not the 0.667 measured at rank 3
- recall 1.0: no rank reaches it, because one relevant document was never retrieved, so the interpolated precision is 0

The value at 0.5 shows what interpolation does: if going further down the list gives better precision at a higher recall, a user who wants recall 0.5 would accept that, so the curve is not allowed to dip.

**Result:** interpolated precision is 1.0 at recall 0.25, 0.75 at recall 0.5, and 0 at recall 1.0

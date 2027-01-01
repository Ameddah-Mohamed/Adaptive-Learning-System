id: team-amani-fix-039
slot: AMA-C39
record_type: correction
task_type: misconception_correction
chapter: 2
lo_ids: ["2.8"]
topic: Minimum Edit Distance
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: the table gives only the cost; the alignment needs a backtrace, following stored pointers from the last cell back to the first.
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch02", "pdf_pages": [80, 82, 84]}]
original.id: v3-concept-edit-dp-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right in the belief, how the backtrace works, a counterexample with two alignments of the same cost, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-039.txt. The build step adds the question.

=== assistant ===
You are right that the table holds what the alignment is built from: every cell is the minimum over three neighbours, so the path that produced the final distance runs through it. What the numbers give directly, though, is only the cost $D(N, M)$. The alignment needs one more pass, the **backtrace**:

- While filling the table, each cell remembers which neighbour gave its minimum: the cell above (a deletion), the cell to the left (an insertion) or the diagonal (a match or a substitution).
- At the end, you start from the last cell and follow these pointers back to $D(0, 0)$. Read in reverse, the moves are the alignment.

The backtrace is cheap, $O(n + m)$ steps against $O(nm)$ for the table, but it is extra work. Without stored pointers you have to recompute, cell by cell, which neighbour produced the minimum.

**A counterexample.** Align *ab* with *ba*, with cost 1 for an insertion or a deletion and 2 for a substitution. The distance is 2, and two different alignments reach it:

- delete *a*, keep *b*, insert *a*: `ab-` over `-ba`
- insert *b*, keep *a*, delete *b*: `-ab` over `ba-`

Both cost $1 + 0 + 1 = 2$, while two substitutions would cost $2 + 2 = 4$. The final number 2 does not say which operations were used: only the path of pointers does.

**Check yourself:** in one cell, $D(i-1, j) + 1$ and $D(i-1, j-1) + 2$ give the same minimum. How many pointers should that cell store, and what does this mean for the number of optimal alignments?

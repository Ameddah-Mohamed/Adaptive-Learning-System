id: team-amani-ext-017
slot: AMA-E17
record_type: extension
task_type: tutoring_dialogue
chapter: 2
lo_ids: ["2.8"]
topic: Minimum edit distance: DP table, backtrace, alignment, complexity, weighted variant
structure: tutoring_dialogue:stuck
difficulty: beginner
request_style: none
answer_key.type: number
answer_key.value: 2
provenance.author: amani
provenance.created: 2026-12-29
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch02", "pdf_pages": [74, 76, 77]}]
dialogue.student_state: stuck
dialogue.misconception: 
dialogue.depends_on_earlier_turn: The tutor builds on the first row and column the student filled in turn 2 and on the cell the student computed in turn 3; the last answer checks the student's own finished table.
verification.status: author_checked
verification.author_check: Filled the whole edit-distance table with a small program, confirmed substitution cost 2 on the cited slides, and checked every cell the student names.
verification.notes: 

# TASK: The student does not know how to start or go on. Give hints that become stronger; the result comes only in the last answer.

=== user ===
i have to find the min edit distance from cat to cut (insert 1, delete 1, substitute 2) with the table but i dont know where to start

=== assistant ===
Start with what one cell of the table means. Put *cat* down the side and *cut* along the top, each with an empty position in front. The cell in row $i$ and column $j$ holds the cheapest way to turn the first $i$ letters of *cat* into the first $j$ letters of *cut*.

Now the first row: it turns the empty word into "", "c", "cu" and "cut". What is the only kind of operation you can use there, and how many of them do you need for each cell?

=== user ===
only insertions? so first row is 0 1 2 3. and first column is deletions so 0 1 2 3 too. but then i dont get what goes in the middle

=== assistant ===
Both are right. Each inner cell can be reached from three neighbours, and you take the cheapest:

- from the **left**: one more insertion, so add 1
- from **above**: one more deletion, so add 1
- from the **diagonal**: add 0 if the two letters are the same, or 2 for a substitution if they differ

Try the first inner cell: row *c*, column *c*. Which neighbour wins there?

=== user ===
c and c are the same so diagonal 0 + 0 = 0. then next cell is c vs u: left 0 + 1 = 1, above 2 + 1 = 3, diagonal 1 + 2 = 3, so it's 1?

=== assistant ===
Yes, both cells are right, and you used the rule exactly as it is meant. Fill the rest of the table the same way, one row at a time from left to right. Every cell needs only the three cells you have already filled. When you reach the bottom-right cell, tell me the number and how you got there.

=== user ===
ok done. rows are 0 1 2 3 / 1 0 1 2 / 2 1 2 3 / 3 2 3 2. so the last cell is 2? that seems small

=== assistant ===
Your table is correct in every cell. The last cell is on the diagonal, because *t* and *t* match: it copies the 2 from the cell above-left of it, at no extra cost.

That 2 is small because the words differ in a single letter:

| c | a | t |
|---|---|---|
| c | u | t |
| keep | substitute | keep |

Keeping *c* and *t* costs nothing and substituting *a* by *u* costs 2. Deleting *a* and inserting *u* would also cost $1 + 1 = 2$, which is why two paths reach the same corner.

**Result:** the minimum edit distance from *cat* to *cut* is 2

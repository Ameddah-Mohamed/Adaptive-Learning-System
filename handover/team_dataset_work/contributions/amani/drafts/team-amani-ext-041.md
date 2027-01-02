id: team-amani-ext-041
slot: AMA-E41
record_type: extension
task_type: tutoring_dialogue
chapter: 14
lo_ids: ["14.3"]
topic: Transition-based (arc-standard) parsing: stack, buffer, SHIFT/LEFTARC/RIGHTARC
structure: tutoring_dialogue:stuck
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: SHIFT, SHIFT, LEFTARC, SHIFT, SHIFT, LEFTARC, RIGHTARC, RIGHTARC: 8 transitions for 4 words.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch14", "pdf_pages": [17, 18, 19, 20]}]
dialogue.student_state: stuck
dialogue.misconception: 
dialogue.depends_on_earlier_turn: The tutor continues from the stack the student reached in turn 2 ([ROOT, read]) and the configuration of turn 3.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student does not know how to start or go on. Give hints that become stronger; the result comes only in the last answer.

=== user ===
arc-standard parse of "she read old books". gold tree: read is the root, she and books depend on read, old depends on books. i dont know when to shift and when to make an arc

=== assistant ===
Start from the configuration: the stack holds only ROOT, and the buffer holds *she read old books*. The arc transitions look at the **top two** words of the stack, so with only ROOT there you can only SHIFT.

The rule of thumb: make an arc as soon as the top two words are head and dependent in the gold tree, and the dependent has already collected all its own dependents. Otherwise SHIFT. Shift twice: what is on the stack, and which arc can you make?

=== user ===
stack is ROOT she read. she depends on read, and read is on top, so LEFTARC? then stack is ROOT read

=== assistant ===
Yes: LEFTARC makes the top word the head of the second word, *read* → *she*, and removes *she*.

Now *read* and ROOT are the top two. *read* does depend on ROOT, but it still has a dependent waiting in the buffer. Should you RIGHTARC now? Continue until the buffer is empty.

=== user ===
no, books still needs read. so SHIFT old, SHIFT books. stack ROOT read old books. old depends on books so LEFTARC. then read → books is RIGHTARC, then ROOT → read RIGHTARC

=== assistant ===
All correct. The full sequence:

| step | transition | stack after | arc |
|---|---|---|---|
| 1 | SHIFT | ROOT she | |
| 2 | SHIFT | ROOT she read | |
| 3 | LEFTARC | ROOT read | read → she |
| 4 | SHIFT | ROOT read old | |
| 5 | SHIFT | ROOT read old books | |
| 6 | LEFTARC | ROOT read books | books → old |
| 7 | RIGHTARC | ROOT read | read → books |
| 8 | RIGHTARC | ROOT | ROOT → read |

Every word is shifted once and receives one head, so 4 words take $2 \times 4 = 8$ transitions. Your decision not to RIGHTARC *read* early was the important one: a RIGHTARC removes the dependent from the stack, so it can never receive another dependent.

**Result:** SHIFT, SHIFT, LEFTARC, SHIFT, SHIFT, LEFTARC, RIGHTARC, RIGHTARC

id: team-malak-ext-067
slot: MAL-E67
record_type: extension
task_type: tutoring_dialogue
chapter: 14
lo_ids: ["14.3"]
topic: Transition-based (arc-standard) parsing: stack, buffer, SHIFT/LEFTARC/RIGHTARC
structure: tutoring_dialogue:changed_question, a trace, then a longer noun phrase, then an early RIGHTARC
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: I booked a flight takes 8 transitions: SHIFT, SHIFT, LEFTARC, SHIFT, SHIFT, LEFTARC, RIGHTARC, RIGHTARC; adding morning changes only the part after booked and gives 10; an early RIGHTARC from root to booked would remove booked before flight gets its head, and the greedy parser cannot undo it
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch14", "pdf_pages": [17, 18, 19, 20, 26, 28]}]
dialogue.student_state: changed_question
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Answer 2 keeps steps 0 to 3 of answer 1 and redoes the rest for the longer sentence; answer 3 changes one action in the trace of answer 1.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: 

=== user ===
Trace the arc-standard parser with the training oracle on "I booked a flight". Gold tree: root → booked, booked → I, booked → flight, flight → a.

=== assistant ===
Reminders: LEFTARC makes the top of the stack the head of the second item and removes the second; RIGHTARC makes the second the head of the top and removes the top. The oracle tries LEFTARC, then RIGHTARC only if the top already has all its dependents, then SHIFT.

| step | stack | buffer | action | arc |
|---|---|---|---|---|
| 0 | root | I, booked, a, flight | SHIFT | |
| 1 | root, I | booked, a, flight | SHIFT | |
| 2 | root, I, booked | a, flight | LEFTARC | I ← booked |
| 3 | root, booked | a, flight | SHIFT | |
| 4 | root, booked, a | flight | SHIFT | |
| 5 | root, booked, a, flight | | LEFTARC | a ← flight |
| 6 | root, booked, flight | | RIGHTARC | booked → flight |
| 7 | root, booked | | RIGHTARC | root → booked |
| 8 | root | | done | |

At step 1, LEFTARC is not allowed because root is second. At step 3, root → booked is correct, but *booked* still lacks *flight*, so the oracle shifts. 4 SHIFTs and 4 arcs: 8 transitions.

=== user ===
Now the sentence is "I booked a morning flight", with flight → morning added.

=== assistant ===
Steps 0 to 3 are identical: nothing before *a* changed. The new word only lengthens the noun phrase:

| step | stack | buffer | action | arc |
|---|---|---|---|---|
| 4 | root, booked, a | morning, flight | SHIFT | |
| 5 | root, booked, a, morning | flight | SHIFT | |
| 6 | root, booked, a, morning, flight | | LEFTARC | morning ← flight |
| 7 | root, booked, a, flight | | LEFTARC | a ← flight |
| 8 | root, booked, flight | | RIGHTARC | booked → flight |
| 9 | root, booked | | RIGHTARC | root → booked |
| 10 | root | | done | |

At step 5, *morning* is not the head of *a*, so the oracle shifts. 5 SHIFTs and 5 arcs: 10 transitions.

=== user ===
What if, in the first sentence, the parser had done RIGHTARC at step 3?

=== assistant ===
It would add root → booked and remove *booked* from the stack. Later, *flight* could never get its head *booked*, so the tree would be wrong. The parser is greedy, with no backtracking, so it cannot undo this. This is why the oracle's RIGHTARC condition requires the top word to already have all its dependents.

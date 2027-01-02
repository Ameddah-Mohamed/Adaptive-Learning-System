id: team-amani-ext-042
slot: AMA-E42
record_type: extension
task_type: tutoring_dialogue
chapter: 14
lo_ids: ["14.4"]
topic: Training oracle and feature-based / neural classifiers
structure: tutoring_dialogue:wrong_method
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: At [ROOT, read, books] the oracle must SHIFT, because books still has the dependent cats; RIGHTARC only after all its dependents are attached.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch14", "pdf_pages": [27, 28]}]
dialogue.student_state: wrong_method
dialogue.misconception: The training oracle chooses RIGHTARC as soon as the relation is in the gold tree, without checking that the dependent on top of the stack has all its own dependents.
dialogue.depends_on_earlier_turn: The tutor's question follows the stack after the student's premature RIGHTARC from turn 1, and the last answer checks the corrected sequence of turn 3.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student shows work with a wrong idea. Name the idea, ask a question that exposes it, let the student repair the work, then confirm.

=== user ===
training oracle for "read books about cats". gold: ROOT → read, read → books, books → cats, cats → about. after SHIFT read, SHIFT books the stack is ROOT read books. read → books is in the gold tree, so my oracle says RIGHTARC. correct?

=== assistant ===
You checked the first condition the slides give for RIGHTARC: the relation is in the reference parse. But there is a second condition you skipped.

Follow your choice. After RIGHTARC, *books* is removed from the stack. Now *about* and *cats* come in from the buffer. In the gold tree, *cats* needs *books* as its head. Can the parser still make that arc?

=== user ===
no, books is gone from the stack, so cats can never attach to it. so i have to wait until books has its dependents?

=== assistant ===
Exactly. The slides' training oracle chooses RIGHTARC only if (1) the relation is correct and (2) all the dependents of the word on top of the stack have already been assigned. *books* still has *cats* waiting, so the right choice is SHIFT.

Now run the oracle to the end with both conditions, remembering that LEFTARC is checked first.

=== user ===
SHIFT about, SHIFT cats. stack ROOT read books about cats. cats → about is LEFTARC. stack ROOT read books cats. books → cats and cats has nothing left, RIGHTARC. then read → books RIGHTARC, then ROOT → read RIGHTARC

=== assistant ===
All correct. The full oracle sequence is SHIFT, SHIFT, SHIFT, SHIFT, LEFTARC, RIGHTARC, RIGHTARC, RIGHTARC: $2 \times 4 = 8$ transitions for 4 words. It produces all four gold arcs: cats → about, books → cats, read → books and ROOT → read.

This matters for training. The oracle is what creates the training examples: one (configuration, correct transition) pair per step. With your first rule, the examples would teach the classifier to RIGHTARC too early, and the trained parser would make exactly the mistake that cut *cats* off from *books*.

**Result:** at ROOT read books the oracle chooses SHIFT, not RIGHTARC, because *books* still has the dependent *cats*

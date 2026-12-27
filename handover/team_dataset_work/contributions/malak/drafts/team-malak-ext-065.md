id: team-malak-ext-065
slot: MAL-E65
record_type: extension
task_type: tutoring_dialogue
chapter: 13
lo_ids: ["13.4"]
topic: Structural ambiguity (attachment, coordination); Catalan counts are NOT on the slides
structure: tutoring_dialogue:changed_question, PP attachment, then a different PP, then coordination
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: in pyjamas can attach to the VP or the NP, giving two trees; with a rifle gives the same two trees, and only meaning prefers the VP one, which a grammar cannot see; old men and women has two bracketings from coordination; a parser needs CKY to find all parses and scoring to choose one
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch13", "pdf_pages": [34, 36, 37, 52]}]
dialogue.student_state: changed_question
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Answer 2 keeps the two trees of answer 1 and changes only the PP; answer 3 moves from attachment to coordination and repeats the conclusion of answers 1 and 2.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: 

=== user ===
Give the two parses of "I shot an elephant in my pyjamas" as brackets, and say what kind of ambiguity it is.

=== assistant ===
It is a **PP-attachment ambiguity**: the prepositional phrase *in my pyjamas* can attach at two places.

1. **To the VP** (I was wearing the pyjamas), with a rule like `VP → Verb NP PP`:
   [S [NP I] [VP [V shot] [NP an elephant] [PP in my pyjamas]]]
2. **To the NP** (the elephant was in the pyjamas), with a rule like `NP → NP PP`:
   [S [NP I] [VP [V shot] [NP [NP an elephant] [PP in my pyjamas]]]]

Both are grammatical, so the grammar assigns more than one parse: that is structural ambiguity.

=== user ===
What if the sentence is "I shot an elephant with a rifle"?

=== assistant ===
The structure doesn't change: *with a rifle* is again a PP after the object NP, so the same two rules give the same two trees, with *with a rifle* in place of *in my pyjamas*.

What changes is only which reading makes sense: here we naturally pick the VP attachment, since the rifle is the instrument, and an elephant holding a rifle is absurd. But that preference comes from meaning and world knowledge. The grammar can't see it, so it still produces both trees. This is the slides' point that naturally occurring sentences have many grammatically correct but semantically unreasonable parses.

=== user ===
And for "old men and women"?

=== assistant ===
This is a different kind: **coordination ambiguity**, about what *and* joins.

1. [old [men and women]]: both the men and the women are old.
2. [old men] and [women]: only the men are old.

As before, the grammar allows both, and only the meaning intended in context decides.

For a parser, the lesson is the same in all three sentences. An algorithm like CKY can efficiently build all the possible parses, but it doesn't say which one is correct. Choosing one needs extra information, such as the neural span scores of neural CKY, trained on treebank trees.

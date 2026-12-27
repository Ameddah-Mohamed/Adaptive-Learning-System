id: team-malak-ext-066
slot: MAL-E66
record_type: extension
task_type: tutoring_dialogue
chapter: 14
lo_ids: ["14.1"]
topic: Dependency grammars, head-dependent relations, Universal Dependencies
structure: tutoring_dialogue:follow_up, what a dependency is, then the relations in one sentence, then Universal Dependencies
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: a dependency is a directed labelled arc from a head word to a dependent word; in United canceled the flight, canceled is the root, with United as nsubj, flight as obj, and the as det of flight; Universal Dependencies annotates 100+ languages with 37 relations
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch14", "pdf_pages": [2, 3, 6, 7, 8]}]
dialogue.student_state: follow_up
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Turn 2 applies the head-dependent definition of answer 1 to a sentence; turn 3 asks where the labels of answer 2's table come from, and answer 3 refers back to that table.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
what is a dependency in dependency grammar?

=== assistant ===
A **dependency** is a directed relation between two words of a sentence:

- the **head** is the central, organising word;
- the **dependent** is a kind of modifier of it.

It is drawn as an arrow from the head to the dependent, with a label giving the grammatical function, such as subject or object. A dependency analysis of a sentence uses only these word-to-word arrows: there are no phrases like NP or VP. One word, the head of the whole sentence, hangs from a special **root** node.

=== user ===
can you show that on "United canceled the flight"?

=== assistant ===
Sure. The main verb *canceled* is the head of the whole sentence, so it hangs from root. Then:

| head | dependent | relation |
|---|---|---|
| root | canceled | root |
| canceled | United | nsubj (nominal subject) |
| canceled | flight | obj (direct object) |
| flight | the | det (determiner) |

So *United* and *flight* both depend on *canceled*, and *the* depends on *flight*. Every word has exactly one head.

This is also why dependency grammars are popular in NLP: the arrows are a good proxy for meaning (who canceled what), and they work well for languages with a freer word order.

=== user ===
where do labels like nsubj and obj come from?

=== assistant ===
They come from **Universal Dependencies (UD)**, an open community project that annotates sentences in more than 100 languages with the same set of 37 dependency relations.

The labels in my table are some of them. Others from the slides:

- **iobj**, indirect object: *her* in *We booked her the flight*;
- **amod**, adjectival modifier: *cheapest* in *Book the cheapest flight*;
- **case**, prepositions and similar markers: *through* in *the flight through Houston*.

Because the labels are shared across languages, the same analysis of *United canceled the flight* would use nsubj, obj and det in, say, French or Arabic too.

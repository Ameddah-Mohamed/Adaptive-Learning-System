id: team-malak-ext-033
slot: MAL-E33
record_type: extension
task_type: concept_explanation
chapter: 13
lo_ids: ["13.4"]
topic: Structural ambiguity (attachment, coordination); Catalan counts are NOT on the slides
structure: a clear answer with one example
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: structural ambiguity is when the grammar assigns more than one parse to a sentence; attachment ambiguity is a constituent that can attach at more than one place, as the gerundive VP flying to Paris; coordination ambiguity is a choice of what and joins
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch13", "pdf_pages": [34, 36, 37]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: 

=== user ===
What is structural ambiguity in parsing?

=== assistant ===
**Structural ambiguity** occurs when the grammar can assign more than one parse tree to a sentence. The words and their parts of speech can all be clear; what is ambiguous is how they group together. (Part-of-speech ambiguity, like *book* as a noun or a verb, is a different problem.)

**One example:** *We saw the Eiffel Tower flying to Paris.*

The phrase *flying to Paris*, a gerundive verb phrase, can attach in two places:

1. **To the verb phrase** headed by *saw*: we were flying to Paris when we saw the tower.
2. **To the noun phrase** *the Eiffel Tower*: the tower itself was flying to Paris.

Both trees are grammatical; only world knowledge tells us that the second is absurd. This is an **attachment ambiguity**: one constituent can be attached to the tree at more than one place. The best-known case is PP attachment, as in *I shot an elephant in my pyjamas*.

The other common kind is **coordination ambiguity**, about what *and* joins: *old men and women* can be [old [men and women]] or [old men] and [women].

**Why it matters:** naturally occurring sentences often have many grammatically correct but semantically unreasonable parses. CKY handles this efficiently by building all of them; choosing the right one needs extra machinery, such as neural span scoring.

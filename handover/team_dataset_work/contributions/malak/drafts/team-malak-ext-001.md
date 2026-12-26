id: team-malak-ext-001
slot: MAL-E01
record_type: extension
task_type: concept_explanation
chapter: 1
lo_ids: ["1.2"]
topic: Kinds of linguistic knowledge (phonetics … pragmatics, discourse)
structure: one example traced through all six kinds of knowledge
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: phonetics, morphology, syntax, semantics, pragmatics and discourse each resolve a different part of one utterance, and the levels must exchange information
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch01", "pdf_pages": [40, 41]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages and reran the examples.
verification.notes: 

=== user ===
We learned six kinds of linguistic knowledge (phonetics up to discourse). I know the definitions, but I don't see how they work together. Can you take one sentence a voice assistant might hear and show where each kind is needed?

=== assistant ===
Take this short exchange with a voice assistant:

> *I found a nice restaurant near the university.*
> *Can you book it for tomorrow's dinner?*

To act on the second sentence, the assistant needs all six kinds of knowledge:

- **Phonetics and phonology** (sounds): the audio has to be turned into words. *For* and *four* sound the same, so the sounds alone cannot decide between them.
- **Morphology** (meaningful parts of words): *tomorrow's* is *tomorrow* plus the possessive *'s*: the dinner of tomorrow.
- **Syntax** (structure between words): after *Can you*, the word *book* is a verb, not the noun of *a good book*; *it* is its object, and *for tomorrow's dinner* attaches to *book*. Syntax also settles *for* versus *four*: *four tomorrow's dinner* is not a well-formed phrase here.
- **Semantics** (meaning): *book* as a verb means *reserve*, and the parts combine into "reserve [it] for [the time of tomorrow's dinner]".
- **Pragmatics** (meaning and the speaker's goal): literally, *Can you…?* asks about ability, so "Yes, I can." would be a correct but useless reply. The speaker wants something done, so the assistant should make the reservation.
- **Discourse** (units larger than one utterance): *it* refers to the restaurant of the previous sentence. Nothing inside the second sentence tells you that.

The example also shows why the levels have to exchange information: the sound level leaves *for*/*four* open, and the syntax level closes it. The slides arrange the levels as a pipeline (morphological, syntactic, semantic, pragmatic analysis) and define interfaces so that the levels can communicate.

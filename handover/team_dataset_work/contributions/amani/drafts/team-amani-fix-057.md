id: team-amani-fix-057
slot: AMA-C57
record_type: correction
task_type: misconception_correction
chapter: 11
lo_ids: ["11.2", "11.4"]
topic: Sequence Labelling
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: only the first word of an entity gets a B- tag; the following words get I- tags, and two B- tags in a row mark two separate entities.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch11", "pdf_pages": [28, 29]}]
original.id: v3-concept-subword-labels-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right about B- tags, how B-, I- and O mark entity boundaries, a counterexample, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: BIO tagging is not on the slides; the cited pages cover token-level tagging with a classifier on BERT outputs. The B-/I-/O scheme follows the textbook chapter on sequence labelling.

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-057.txt. The build step adds the question.

=== assistant ===
You are right that every entity has a `B-` tag, and that it marks where the entity begins. But only its **first** word gets it.

In sequence labelling, as on the slides for BERT, each token receives one tag from a classifier. A per-token tag cannot say directly where an entity ends, so BIO tagging encodes the boundaries in the tags themselves:

- `B-` (begin): the first word of an entity, with its type, for example `B-LOC`;
- `I-` (inside): every following word of the same entity, `I-LOC`;
- `O` (outside): a word that belongs to no entity.

An entity is read as a `B-` tag followed by all the `I-` tags of the same type after it. A new `B-` tag always starts a new entity.

**A counterexample.** Tag "New York City" with `B-LOC I-LOC I-LOC`: this is one location of three words. With a `B-` tag on every word, `B-LOC B-LOC B-LOC`, the same words are read as three separate locations: *New*, *York* and *City*. The two taggings make different claims, so `B-` on every word cannot be right.

**Check yourself:** tag the sentence "Sundar Pichai visited New York" with BIO tags, using the types `PER` and `LOC`. How many entities does your tagging contain?

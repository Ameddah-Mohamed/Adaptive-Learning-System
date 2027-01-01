id: team-amani-fix-062
slot: AMA-C62
record_type: correction
task_type: misconception_correction
chapter: 14
lo_ids: ["14.2"]
topic: Projectivity
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: non-projective trees are valid structures; they are rare in English and more common in languages with freer word order.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch14", "pdf_pages": [14]}]
original.id: v3-concept-projective-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right about crossing arcs, the definition of projectivity, an English counterexample, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-062.txt. The build step adds the question.

=== assistant ===
You are right that non-projective trees are unusual in English, and that crossing arcs can be a sign of a mistake. But a crossing arc is often the correct analysis.

An arc from a head to a dependent is **projective** if there is a path from the head to every word between them. A tree is projective if all its arcs are, which is the same as being drawable with no crossing arcs. This is a property of the sentence's structure, not a rule that every correct tree must follow. The slides note that many valid constructions lead to non-projective trees, especially in languages with relatively free word order.

**A counterexample.** The slide sentence "JetBlue canceled our flight this morning which was already late" is correct English. The words "which was already late" describe *flight*, so the arc from *flight* to *late* passes over *this morning*. But *morning* depends on *canceled*: there is no path from *flight* to *this* or *morning*. The arc is non-projective, and it is still the right analysis. Drawing it projectively would make the relative clause describe the morning instead of the flight.

**Check yourself:** the transition-based parsers in the slides are used on this sentence. Can they output its correct tree? Why?

id: team-malak-ext-004
slot: MAL-E04
record_type: extension
task_type: concept_explanation
chapter: 1
lo_ids: ["1.4"]
topic: Models and algorithms (state machines, rules, probabilistic models, search, ML)
structure: how the choice of model limits the algorithm, with ambiguity as the test case
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: symbolic models can list analyses but not rank them; probabilistic models let the algorithm keep the most plausible or the n best; learned models need large corpora; a pipeline that commits early cannot repair an earlier wrong choice
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch01", "pdf_pages": [47, 49, 50, 51, 52, 53]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
I know the list of models and algorithms from chapter 1. What I don't get is how they constrain each other. Does the choice of model change what the algorithm can do, for example when a sentence is ambiguous?

=== assistant ===
Yes. The model decides what can be represented and what counts as an answer; the algorithm can only search or compute inside that space. Ambiguity shows the consequences clearly.

**Symbolic models** (state machines, grammars, logic) describe what is allowed. For an ambiguous sentence, an algorithm working on such a model can find every analysis the model permits, but the model itself gives no reason to prefer one. Something outside the model has to choose. The slides name two options: let the levels interact, so that knowledge from another level picks the analysis, or process in a pipeline that ignores the ambiguity and hopes a later level eliminates the wrong analyses.

**Probabilistic models** attach a degree of plausibility to each analysis. That changes the algorithm's job: instead of listing analyses, it can return the most plausible one, or pass the n best to the next level so that a later stage can still change its mind.

**Learned models** move the work to training: an algorithm estimates the model from a large corpus. The consequence is a dependence on data. The model is only as good as the examples it was trained on, which a hand-written grammar does not depend on.

**Vector-space models** (bag-of-words, TF-IDF, embeddings) represent words or documents as points, so they support graded similarity ("how close are these two?") rather than allowed-or-not.

Two precise points follow:

1. The pipeline of the slides (morphology, syntax, semantics, pragmatics) is a simplification. If an early level commits to one analysis, a later level cannot recover the ones it discarded. Keeping the n best is a compromise between committing early and keeping everything.
2. "Model" and "algorithm" are separate choices, but not independent ones: you cannot ask a pure grammar for "the most likely parse" unless you add probabilities to it.

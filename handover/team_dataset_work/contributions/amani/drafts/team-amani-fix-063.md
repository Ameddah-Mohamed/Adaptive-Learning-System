id: team-amani-fix-063
slot: AMA-C63
record_type: correction
task_type: misconception_correction
chapter: 14
lo_ids: ["14.3"]
topic: Transition-Based Parsing
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: it makes one local decision per step and never goes back; it is fast, but an early wrong decision can make it miss the best tree.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch14", "pdf_pages": [14, 17, 18, 20]}]
original.id: v3-concept-arc-standard-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right about the oracle, why the parser is greedy, a counterexample with an early RIGHTARC, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-063.txt. The build step adds the question.

=== assistant ===
You are right that the parser chooses carefully: at each step a trained oracle picks the transition it judges best. But it judges one step at a time, and it never compares complete trees.

The slides describe this parser as a straightforward **greedy** algorithm:

- at each step, the oracle gives a single transition (SHIFT, LEFTARC or RIGHTARC) for the current stack and buffer;
- the parser applies it and moves on: no other options are explored and there is no backtracking;
- a single tree is returned at the end.

This makes the parser fast: each word is shifted once and gets one head, so a sentence of $n$ words takes $2n$ transitions. The price is that a wrong decision cannot be undone. The slides also note that these parsers can only produce projective trees, so some trees are never reachable.

**A counterexample.** Parse "book the flight through Houston". After SHIFT, SHIFT, SHIFT and LEFTARC (*the* attached to *flight*), the stack holds *book* and *flight*. The right move is SHIFT, so that *Houston* can later be attached to *flight*. If the oracle chooses RIGHTARC instead, *flight* is attached to *book* and removed from the stack. It can no longer receive a dependent, so *Houston* ends up attached to *book*. The parser returns this tree without ever seeing the better one.

**Check yourself:** the parser is run on a sentence of 10 words. How many transitions does it make, and how many complete trees does it return?

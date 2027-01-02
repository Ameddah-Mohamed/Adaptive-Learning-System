id: team-amani-ext-018
slot: AMA-E18
record_type: extension
task_type: tutoring_dialogue
chapter: 2
lo_ids: ["2.6"]
topic: Byte-pair encoding: token learner and segmenter
structure: tutoring_dialogue:wrong_method
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: The three merges are e r, then er _, then w er_: the pairs must be recounted after every merge.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch02", "pdf_pages": [47, 49, 50, 51, 52, 55]}]
dialogue.student_state: wrong_method
dialogue.misconception: Takes all three merges from the first pair count instead of recounting the pairs after each merge.
dialogue.depends_on_earlier_turn: In the last answer the tutor checks the student's recount from turn 3 (er _ = 12, w er_ = 10) against the merge list the student gave in turn 1.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student shows work with a wrong idea. Name the idea, ask a question that exposes it, let the student repair the work, then confirm.

=== user ===
i need the first 3 BPE merges for this corpus: newer ×6, lower ×4, new ×3, wider ×2, very ×3, with _ at the end of each word. i counted all the pairs: e r = 15, r _ = 12, w e = 10, n e = 9, e w = 9, and the rest are smaller. so my merges are e r, r _, w e. is that right?

=== assistant ===
Your first count is right, and so is the first merge: e r with 15. The problem is the next two. You took them from the same table, but that table describes the corpus **before** any merge. After a merge, some pairs no longer exist.

Check it on one word. After the merge e r → er, how is *newer* written as symbols? Which pairs does it contain now?

=== user ===
n e w er _. so the pairs are n e, e w, w er, er _. oh there is no r _ anymore because r is stuck inside er

=== assistant ===
Exactly. Every *r* in this corpus came right after an *e*, so after the first merge there is no single *r* left, and *r _* has a count of 0, not 12. The same can happen to *w e*: in *newer* and *lower*, that *e* is now part of *er*.

So the rule is: merge, rewrite the corpus, then count the pairs again. Recount now, after the merge e r, and choose the second merge. Then merge it and recount once more for the third.

=== user ===
after e r: er _ = 6+4+2 = 12, w er = 6+4 = 10, n e = 9, e w = 9, so second merge is er _. then newer is n e w er_ and lower is l o w er_, so w er_ = 10 and n e = 9 still. third merge is w er_?

=== assistant ===
Yes, all three counts are right:

- after the merge e r, the most frequent pair is *er _* with $6 + 4 + 2 = 12$ (*newer*, *lower*, *wider*);
- after the merge er _, it is *w er_* with $6 + 4 = 10$, just ahead of *n e* and *e w* with 9.

Compare with your first list: *r _* and *w e* were counts of pairs that the merges had already destroyed. A learned merge always has to exist in the current corpus, which is why the slides recount after every step.

**Result:** the first three merges are e r, then er _, then w er_

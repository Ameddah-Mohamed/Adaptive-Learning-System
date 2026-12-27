id: team-malak-feedback-001
slot: MAL-F01
record_type: extension
task_type: work_feedback
chapter: 3
lo_ids: ["3.1"]
topic: Chain rule, Markov assumption, unigram/bigram/N-gram models
structure: work_feedback
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: correct: the histories are A for B and B for C, and P(B|A) times P(C|B) gives 0.4 x 0.25 = 0.1; P(C) is not part of a bigram product
provenance.author: malak
provenance.created: 2026-12-27
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch03", "pdf_pages": [6, 7, 9, 10, 13]}]
verification.status: author_checked
verification.author_check: Checked the student work and feedback against ch03 pages 6-13, recomputed 0.4 x 0.25 and confirmed the verdict. 
verification.notes: Checked: 0.4 x 0.25 = 0.1. Author check covers the original submission at 16b6f22. Subsequent Codex edits await independent human review.

# TASK: Write a short correct attempt and specific feedback. See FEEDBACK_PILOT.md.

=== user ===
Under a bigram model, after A, what is the probability of the continuation B C? P(B|A) = 0.4, P(C|B) = 0.25, P(C) = 0.6. Show the conditioning histories and the product.

My work:
B follows A, C follows B. Skip P(C).
P(B C | A) = P(B|A) × P(C|B) = 0.4 × 0.25 = 0.1

Is my reasoning correct?

=== assistant ===
Both conditioning histories are right: B is conditioned on A, and C on B, the word just before it. Multiplying the two is the right way to combine them, and $0.4 \times 0.25 = 0.1$.

Leaving out P(C) = 0.6 was also right. P(C) is the unigram probability of C, which ignores the context; in a bigram model C is predicted from the word before it, B, so P(C|B) is the factor to use.

Quick check: B followed by C can't be more likely than B alone, and 0.1 is below 0.4.

So yes, your reasoning is correct: P(B C | A) = 0.1.

id: team-malak-feedback-003
slot: MAL-F03
record_type: extension
task_type: work_feedback
chapter: 3
lo_ids: ["3.1"]
topic: Chain rule, Markov assumption, unigram/bigram/N-gram models
structure: work_feedback
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: incorrect: the histories and factors are right, but the two conditional probabilities must be multiplied, not added; 0.4 x 0.25 = 0.1, and the sum 0.65 is larger than P(B|A) itself
provenance.author: malak
provenance.created: 2026-12-27
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch03", "pdf_pages": [6, 7, 9, 10, 13]}]
verification.status: author_checked
verification.author_check: Checked the student work and feedback against ch03 pages 6-13, recomputed 0.4 x 0.25 and confirmed the verdict.
verification.notes: Checked: 0.4 x 0.25 = 0.1; the student's sum 0.65 exceeds P(B|A) = 0.4. Author check covers the original submission at 16b6f22. Subsequent Codex edits await independent human review.

# TASK: Write a short incorrect attempt and specific feedback. See FEEDBACK_PILOT.md.

=== user ===
Under a bigram model, after A, what is the probability of the continuation B C? P(B|A) = 0.4, P(C|B) = 0.25, P(C) = 0.6. Show the conditioning histories and the product.

My work:
B's history is A and C's history is B, so I need 0.4 and 0.25 (not P(C)).
Total: 0.4 + 0.25 = 0.65

Is my reasoning correct?

=== assistant ===
You picked the right two factors: B conditioned on A gives 0.4, C conditioned on B gives 0.25, and P(C) = 0.6 rightly plays no part.

The error is in how you combine them. You can add probabilities directly for mutually exclusive alternatives given the same history, such as B or D coming next after A. Here both must happen, B and then C, so the chain rule multiplies them: $P(B\,C \mid A) = P(B \mid A) \times P(C \mid B)$, and $0.4 \times 0.25 = 0.1$.

A check catches this: B followed by C can't be more likely than B alone, which is 0.4. Your 0.65 is above that, so it can't be right; 0.1 is below both factors.

So the reasoning isn't correct yet: the histories are right, but the answer is 0.1, not 0.65.

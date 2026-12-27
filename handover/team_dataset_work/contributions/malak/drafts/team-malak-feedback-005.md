id: team-malak-feedback-005
slot: MAL-F05
record_type: extension
task_type: work_feedback
chapter: 3
lo_ids: ["3.1"]
topic: Chain rule, Markov assumption, unigram/bigram/N-gram models
structure: work_feedback
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: partial: the histories, the exclusion of P(C) and the product of P(B|A) and P(C|B) are right, but 0.4 x 0.25 is 0.1, not 0.01
provenance.author: malak
provenance.created: 2026-12-27
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch03", "pdf_pages": [6, 7, 9, 10, 13]}]
verification.status: author_checked
verification.author_check: Checked the student work and feedback against ch03 pages 6-13, recomputed 0.4 x 0.25 and confirmed the verdict.
verification.notes: Checked: 0.4 x 0.25 = 0.1; 0.4 / 0.01 = 40.

# TASK: Write a short partial attempt and specific feedback. See FEEDBACK_PILOT.md.

=== user ===
Under a bigram model, after A, what is the probability of the continuation B C? P(B|A) = 0.4, P(C|B) = 0.25, P(C) = 0.6. Show the conditioning histories and the product.

My work:
Histories: B given A, C given B. P(C) isn't needed.
P(B C | A) = P(B|A) × P(C|B) = 0.4 × 0.25 = 0.01

Is my reasoning correct?

=== assistant ===
Your setup is right: B is conditioned on A, C is conditioned on B, and P(C) = 0.6 doesn't belong in a bigram product. Multiplying the two factors is the right method.

The slip is in the last multiplication: you got 0.01 for 0.4 × 0.25. Redo it: $0.4 \times 0.25 = 0.1$. One way to see it: multiplying by 0.25 takes a quarter, and a quarter of 0.4 is 0.1.

Check against the factors: your 0.01 is only a fortieth of 0.4, far smaller than a quarter of it, so it can't come from multiplying by 0.25.

So your method is correct, but the result is P(B C | A) = 0.1.

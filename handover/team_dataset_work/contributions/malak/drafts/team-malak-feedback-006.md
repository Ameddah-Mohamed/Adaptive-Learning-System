id: team-malak-feedback-006
slot: MAL-F06
record_type: extension
task_type: work_feedback
chapter: 3
lo_ids: ["3.1"]
topic: Chain rule, Markov assumption, unigram/bigram/N-gram models
structure: work_feedback
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: partial: the chain rule, the bigram histories and the exclusion of P(C) are right, but the product 0.4 x 0.25 is 0.1, not 0.01
provenance.author: malak
provenance.created: 2026-12-27
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch03", "pdf_pages": [6, 7, 9, 10, 13]}]
verification.status: author_checked
verification.author_check: Checked the student work and feedback against ch03 pages 6-13, recomputed 0.4 x 0.25 and confirmed the verdict.
verification.notes: Checked: 4 x 25 = 100; 0.4 x 0.25 = 0.1; 0.4 / 0.01 = 40. Author check covers the original submission at 16b6f22. Subsequent Codex edits await independent human review.

# TASK: Write a long partial attempt and specific feedback. See FEEDBACK_PILOT.md.

=== user ===
Under a bigram model, after A, what is the probability of the continuation B C? P(B|A) = 0.4, P(C|B) = 0.25, P(C) = 0.6. Show the conditioning histories and the product.

My work:
I use the chain rule first: P(B C | A) = P(B|A) × P(C|A B).
Then the bigram (Markov) assumption says each word only depends on the one before, so P(C|A B) ≈ P(C|B). The histories are A for B and B for C.
P(C) = 0.6 is a unigram probability without any history, so I don't need it here.
Now the numbers: P(B|A) = 0.4 and P(C|B) = 0.25.
0.4 × 0.25 = 0.01
So the probability of B C after A is 0.01.

Is my reasoning correct?

=== assistant ===
Your setup through the two numerical factors is correct. You started from the chain rule, applied the Markov assumption to reduce $P(C \mid A\,B)$ to $P(C \mid B)$, named the histories correctly (A for B, B for C) and gave the right reason for leaving out P(C) = 0.6: it carries no history.

The problem is the final multiplication: you got 0.01 for 0.4 × 0.25. Work it out with whole numbers:

- $4 \times 25 = 100$
- 0.4 has one decimal place and 0.25 has two, so the product has three: $100$ becomes $0.100$

So $0.4 \times 0.25 = 0.1$.

You can also check by reversing the operation. Multiplying 0.01 by 4 gives only 0.04, whereas 4 × 0.1 restores 0.4. The product cannot exceed either probability. Here both factors are strictly between 0 and 1, so the product is strictly smaller than each.

So your method is fully correct and only the arithmetic needs fixing: P(B C | A) = 0.1.

id: team-malak-feedback-004
slot: MAL-F04
record_type: extension
task_type: work_feedback
chapter: 3
lo_ids: ["3.1"]
topic: Chain rule, Markov assumption, unigram/bigram/N-gram models
structure: work_feedback
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: incorrect: the histories and factors are right, but the probability of both steps is their product, not their sum; 0.4 x 0.25 = 0.1, and 0.65 exceeds P(B|A) = 0.4, so it cannot be the continuation probability
provenance.author: malak
provenance.created: 2026-12-27
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch03", "pdf_pages": [6, 7, 9, 10, 13]}]
verification.status: author_checked
verification.author_check: Checked the student work and feedback against ch03 pages 6-13, recomputed 0.4 x 0.25 and confirmed the verdict. 
verification.notes: Checked: 0.4 x 0.25 = 0.1; 0.7 + 0.6 = 1.3 used only as an illustration that sums can exceed 1. Author check covers the original submission at 16b6f22. Subsequent Codex edits await independent human review.

# TASK: Write a long incorrect attempt and specific feedback. See FEEDBACK_PILOT.md.

=== user ===
Under a bigram model, after A, what is the probability of the continuation B C? P(B|A) = 0.4, P(C|B) = 0.25, P(C) = 0.6. Show the conditioning histories and the product.

My work:
The continuation B C has two steps, so I work out each step and then put them together.
Step 1: after A comes B. In a bigram model the history of B is just A, so I use P(B|A) = 0.4.
Step 2: after B comes C. The history of C is B (the word right before it), so I use P(C|B) = 0.25. P(C) = 0.6 isn't conditioned on anything, so the bigram model doesn't use it.
Step 3: the continuation needs both steps, so its probability is the two step probabilities combined: 0.4 + 0.25 = 0.65.
So P(B C | A) = 0.65, which makes B C a fairly likely continuation.

Is my reasoning correct?

=== assistant ===
Steps 1 and 2 are right. B's history is A, C's history is B, and you correctly set aside P(C) = 0.6, which ignores the context.

Step 3 is where it goes wrong. You say the continuation needs both steps, which is true, but "both" calls for multiplication, not addition. The chain rule writes the probability of B and then C as a product:

$P(B\,C \mid A) = P(B \mid A) \times P(C \mid A\,B)$

and the bigram assumption replaces $P(C \mid A\,B)$ by $P(C \mid B)$. So:

$0.4 \times 0.25 = 0.1$

Why adding fails: B and D are mutually exclusive choices for the next word after A, so you could add their probabilities given A. Here C must follow B. Extending a sequence cannot increase its probability because the next conditional probability is at most 1.

Two checks show 0.65 can't be right:

- B followed by C can't be more likely than B alone, but 0.65 is more than P(B|A) = 0.4.
- With other numbers, adding could even pass 1: two steps of 0.7 and 0.6 would give 1.3, which is not a probability.

So the reasoning isn't correct: your histories and factors are right, but P(B C | A) = 0.1, a much less likely continuation than 0.65 suggested.

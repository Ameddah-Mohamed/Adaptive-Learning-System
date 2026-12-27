id: team-malak-feedback-002
slot: MAL-F02
record_type: extension
task_type: work_feedback
chapter: 3
lo_ids: ["3.1"]
topic: Chain rule, Markov assumption, unigram/bigram/N-gram models
structure: work_feedback
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: correct: the chain rule gives P(B|A) x P(C|A B), the bigram assumption reduces the second factor to P(C|B), and 0.4 x 0.25 = 0.1; P(C) ignores the history and is not used
provenance.author: malak
provenance.created: 2026-12-27
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch03", "pdf_pages": [6, 7, 9, 10, 13]}]
verification.status: author_checked
verification.author_check: Checked the student work and feedback against ch03 pages 6-13, recomputed 0.4 x 0.25 and confirmed the verdict. 
verification.notes: Checked: 0.4 x 0.25 = 0.1. Author check covers the original submission at 16b6f22. Subsequent Codex edits await independent human review.

# TASK: Write a long correct attempt and specific feedback. See FEEDBACK_PILOT.md.

=== user ===
Under a bigram model, after A, what is the probability of the continuation B C? P(B|A) = 0.4, P(C|B) = 0.25, P(C) = 0.6. Show the conditioning histories and the product.

My work:
First I write the probability of the continuation with the chain rule:
P(B C | A) = P(B | A) × P(C | A B)
A bigram model only looks at the previous word (Markov assumption), so P(C | A B) becomes P(C | B). So the histories are A for B, and B for C.
Then the numbers: P(B | A) = 0.4 and P(C | B) = 0.25, so 0.4 × 0.25 = 0.1.
P(C) = 0.6 is the probability of C on its own, without looking at the word before. The bigram model doesn't use it, so it's not part of the answer.
So P(B C | A) = 0.1.

Is my reasoning correct?

=== assistant ===
You started from the chain rule, which is the right foundation: $P(B\,C \mid A) = P(B \mid A) \times P(C \mid A\,B)$.

Your next step applies the Markov assumption correctly. A bigram model keeps only the previous word, so $P(C \mid A\,B)$ is approximated by $P(C \mid B)$. That gives the two histories you named: A for B, and B for C.

The arithmetic holds: $0.4 \times 0.25 = 0.1$.

Your reason for ignoring P(C) = 0.6 is the right one. P(C) ignores the context entirely, while in a bigram model each word is conditioned on the word before it, so P(C) never enters this product.

Two checks agree with your result. First, 0.25 is a quarter, and a quarter of 0.4 is 0.1. Second, a product of two probabilities cannot exceed either factor. Here it is strictly smaller than both because each lies strictly between 0 and 1.

So your reasoning is correct, and P(B C | A) = 0.1.

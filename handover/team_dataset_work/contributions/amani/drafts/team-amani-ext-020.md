id: team-amani-ext-020
slot: AMA-E20
record_type: extension
task_type: tutoring_dialogue
chapter: 3
lo_ids: ["3.4"]
topic: Evaluation: train/dev/test, perplexity and its relation to probability/branching factor
structure: tutoring_dialogue:wrong_method
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: PP = (1/0.0025)^(1/4) = 400^(1/4) ≈ 4.472: the inverse probability must be normalised by the N-th root.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch03", "pdf_pages": [36, 37, 39, 40]}]
dialogue.student_state: wrong_method
dialogue.misconception: Takes the inverse probability of the test set as the perplexity, without the N-th root that normalises by length.
dialogue.depends_on_earlier_turn: The tutor's last answer uses the student's own two results from turn 2 (400 and 160,000) to show why the root is needed.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student shows work with a wrong idea. Name the idea, ask a question that exposes it, let the student repair the work, then confirm.

=== user ===
my model gives the 4 words of a test sentence the probabilities 0.2, 0.1, 0.5 and 0.25. the product is 0.0025, and perplexity is the inverse probability so PP = 1/0.0025 = 400. right?

=== assistant ===
Your product is right, and so is the idea of the inverse probability. But the slides define perplexity as the inverse probability **normalised by the number of words**, and your 400 is not normalised.

Here is a test. Suppose the test set is that same sentence twice, so 8 words, and the model gives the second copy the same four probabilities. Compute your formula again. Should the perplexity of the model change, when it is exactly as good on every word?

=== user ===
product is 0.0025 × 0.0025 = 0.00000625 and 1 over that is 160000. that's way bigger but the model is the same. so i need the 4th root? 400 to the 1/4

=== assistant ===
Yes. A longer text always has a smaller probability, so the plain inverse grows with length. The N-th root turns it into a per-word value: $PP(W) = P(w_1 \dots w_N)^{-1/N}$.

Compute $400^{1/4}$, and then check your 8-word case with the 8th root of 160,000. What do you get for each?

=== user ===
square root of 400 is 20 and square root of 20 is about 4.472. for 8 words i got 4.472 too

=== assistant ===
Both are right:

$400^{1/4} = \sqrt{\sqrt{400}} = \sqrt{20} \approx 4.472$

and the 8th root of 160,000 gives the same 4.472, because the model is equally good on both test sets. That is the point of the normalisation: perplexity can be compared across texts of different lengths. It also reads as a weighted average branching factor: on average, the model is as uncertain as if it chose among about 4.5 equally likely words.

**Result:** the perplexity is $400^{1/4} \approx 4.472$, not 400

id: team-amani-ext-019
slot: AMA-E19
record_type: extension
task_type: tutoring_dialogue
chapter: 3
lo_ids: ["3.7"]
topic: Smoothing: add-one/add-k, reconstituted counts
structure: tutoring_dialogue:stuck
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: P(want | i) = 3/11 ≈ 0.273 with add-one smoothing; reconstituted count c* = 9/11 ≈ 0.818, down from 2.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch03", "pdf_pages": [56, 58, 62, 64]}]
dialogue.student_state: stuck
dialogue.misconception: 
dialogue.depends_on_earlier_turn: The tutor reuses the student's add-one probability 3/11 from turn 2 to get the reconstituted count in the last answer.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student does not know how to start or go on. Give hints that become stronger; the result comes only in the last answer.

=== user ===
we have C(i want) = 2, C(i) = 3 and a vocabulary of V = 8 words. i have to give the add-one probability P(want | i) and the reconstituted count of "i want". i dont even know how to start

=== assistant ===
Start from the estimate without smoothing: $P(want | i) = \frac{C(i\ want)}{C(i)}$, the count of the bigram divided by the count of its first word.

Add-one smoothing pretends that every bigram was seen once more than it really was. So what happens to the numerator? And think about the denominator: the probabilities of all words that can follow *i* must still sum to 1. How many words can follow *i*, and how much did each of their counts grow?

=== user ===
numerator is 2 + 1 = 3. every one of the 8 words got +1 so the denominator is 3 + 8 = 11? so P = 3/11

=== assistant ===
Yes, that is the add-one estimate: $\frac{C(i\ want) + 1}{C(i) + V}$. Your $\frac{3}{11} \approx 0.273$ is right.

Now the reconstituted count. It answers this question: which count $c^*$, divided by the **original** denominator $C(i)$, gives the same smoothed probability? Write that as an equation with your 3/11 on one side, and solve it for $c^*$.

=== user ===
c* / 3 = 3/11 so c* = 3 × 3/11 = 9/11? that is less than 2, is that ok?

=== assistant ===
Yes, it is right, and it is supposed to be less than 2:

$c^* = 3 \times \frac{3}{11} = \frac{9}{11} \approx 0.818$

The bigram was seen 2 times, but after smoothing it behaves as if it had been seen only about 0.82 times. The missing mass went to the bigrams that were never seen: each of them now has $\frac{0 + 1}{11}$ instead of 0. The slides show the same effect on a large scale: add-one smoothing changes the counts of frequent bigrams a lot, which is why it is rarely used for n-gram models.

**Result:** $P(want | i) = \frac{3}{11} \approx 0.273$, and the reconstituted count is $\frac{9}{11} \approx 0.818$, down from 2

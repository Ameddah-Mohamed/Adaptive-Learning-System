id: team-amani-ext-021
slot: AMA-E21
record_type: extension
task_type: tutoring_dialogue
chapter: 4
lo_ids: ["4.3"]
topic: Training multinomial NB: priors, likelihoods, log space, Laplace smoothing, unknown/stop words
structure: tutoring_dialogue:stuck
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: Positive: P(+) P(great|+) P(plot|+) = 0.5 × 3/121 ≈ 0.0124 beats 0.5 × 2/121 ≈ 0.0083 for negative.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch04", "pdf_pages": [29, 32, 33, 38]}]
dialogue.student_state: stuck
dialogue.misconception: 
dialogue.depends_on_earlier_turn: The tutor builds on the token counts (5 and 5) and vocabulary size 6 that the student found in turn 2, and on the likelihoods of turn 3.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student does not know how to start or go on. Give hints that become stronger; the result comes only in the last answer.

=== user ===
training docs: + "fun great fun", + "great story", - "boring story", - "boring dull plot". i have to classify "great plot" with naive bayes and add-one smoothing. i dont know what to compute first

=== assistant ===
Naive Bayes needs two kinds of numbers for each class: a **prior** $P(c)$ and the **likelihoods** $P(w | c)$ of the test words.

Start with the easy parts. The prior is the fraction of training documents in the class. For the likelihoods with add-one smoothing you will need, for each class, the total number of word tokens in its documents, and the size of the vocabulary: the number of different words in all the training documents. What are these numbers?

=== user ===
priors are 2/4 = 0.5 for both. positive has 5 tokens (fun great fun great story), negative has 5 too. vocabulary is fun great story boring dull plot so 6

=== assistant ===
All correct. Now one likelihood:

$P(w | c) = \frac{count(w, c) + 1}{\text{tokens in } c + |V|}$

So for every likelihood here the denominator is $5 + 6 = 11$. Count how often *great* and *plot* appear in each class and compute the four likelihoods.

=== user ===
great: 2 in positive, 0 in negative. plot: 0 in positive, 1 in negative. so P(great|+) = 3/11, P(plot|+) = 1/11, P(great|-) = 1/11, P(plot|-) = 2/11

=== assistant ===
All four are right. Notice the +1: without it, $P(plot | +)$ would be 0 and the whole positive score would be 0 because of one unseen word.

Now multiply the prior by the likelihoods of the test words in each class:

- positive: $0.5 \times \frac{3}{11} \times \frac{1}{11} = 0.5 \times \frac{3}{121} \approx 0.0124$
- negative: $0.5 \times \frac{1}{11} \times \frac{2}{11} = 0.5 \times \frac{2}{121} \approx 0.0083$

The priors are equal, so the decision comes from the likelihoods: *great* counts for positive more strongly than *plot* counts for negative.

**Result:** "great plot" is classified as positive ($\approx 0.0124$ against $\approx 0.0083$)

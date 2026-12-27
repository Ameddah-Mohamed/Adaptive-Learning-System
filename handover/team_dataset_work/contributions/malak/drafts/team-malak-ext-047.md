id: team-malak-ext-047
slot: MAL-E47
record_type: extension
task_type: tutoring_dialogue
chapter: 4
lo_ids: ["4.6"]
topic: NB as a language model; NB for spam and language ID
structure: tutoring_dialogue:changed_question, class unigram models, then new priors, then a simpler explanation
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: pos has the higher likelihood (1e-6 against 3e-7), but with priors 0.2 and 0.8 the scores become 2e-7 against 2.4e-7, so neg wins
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch04", "pdf_pages": [53, 54, 55]}]
dialogue.student_state: changed_question
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Answer 2 reuses the two likelihoods computed in answer 1 and only multiplies them by the new priors; answer 3 restates the result of answer 2 at a simpler level.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: Arithmetic checked: 0.10 x 0.02 x 0.05 x 0.01 = 1e-6; 0.10 x 0.03 x 0.05 x 0.002 = 3e-7; 2e-7 against 2.4e-7.

=== user ===
My Naive Bayes classifier uses word features only. These are the probabilities of each word given the class:

| word | pos | neg |
|---|---|---|
| the | 0.10 | 0.10 |
| plot | 0.02 | 0.03 |
| was | 0.05 | 0.05 |
| great | 0.01 | 0.002 |

Which class gives the higher probability to "the plot was great"?

=== assistant ===
With word features only, each class is a unigram language model: the probability of the sentence given a class is the product of its word probabilities.

For pos, multiplying one word at a time:

$0.10 \times 0.02 = 0.002$, then $0.002 \times 0.05 = 0.0001$, then $0.0001 \times 0.01 = 1 \times 10^{-6}$

For neg:

$0.10 \times 0.03 = 0.003$, then $0.003 \times 0.05 = 0.00015$, then $0.00015 \times 0.002 = 3 \times 10^{-7}$

So $P(s \mid \text{pos}) = 1 \times 10^{-6}$ and $P(s \mid \text{neg}) = 3 \times 10^{-7}$.

So pos gives the higher probability, about 3.3 times higher. The words *the* and *was* have the same probability in both classes, so they do not affect the comparison; *plot* slightly favours neg, but *great* strongly favours pos.

=== user ===
wait, I forgot the priors: P(pos) = 0.2 and P(neg) = 0.8. does that change anything?

=== assistant ===
It can. What I computed was only the likelihood part of Naive Bayes; the full classifier multiplies each likelihood by the class prior. The likelihoods stay as they were, so only that last multiplication is new:

$\text{pos}: 1 \times 10^{-6} \times 0.2 = 2 \times 10^{-7}$

$\text{neg}: 3 \times 10^{-7} \times 0.8 = 2.4 \times 10^{-7}$

Now neg wins. The likelihood favoured pos by a factor of about 3.3, but the priors favour neg by a factor of 4, and 4 is larger.

=== user ===
can you say why in one simple sentence? I need it for my notes

=== assistant ===
The words made the review look positive, but negative reviews are four times more common in this data, and that was enough to tip the decision to negative.

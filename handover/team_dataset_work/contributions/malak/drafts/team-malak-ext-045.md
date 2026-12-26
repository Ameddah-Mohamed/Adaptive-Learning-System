id: team-malak-ext-045
slot: MAL-E45
record_type: extension
task_type: tutoring_dialogue
chapter: 3
lo_ids: ["3.8"]
topic: Backoff and interpolation; setting lambdas; EM
structure: tutoring_dialogue:changed_question, interpolation with an unseen trigram, then a seen trigram and backoff, then setting the lambdas
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: 0.0122 with the unseen trigram; 0.1322 with interpolation and 0.2 with simple backoff when the trigram is seen; the lambdas are set on held-out data, for example with EM
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch03", "pdf_pages": [67, 68, 69, 70]}]
dialogue.student_state: changed_question
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Answer 2 keeps the weights and the bigram and unigram terms of answer 1 and recomputes only the trigram term; it then applies backoff to the same estimates; answer 3 sets the weights used in answers 1 and 2.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: Arithmetic checked: 0.3 x 0.04 = 0.012, 0.1 x 0.002 = 0.0002, 0.6 x 0.2 = 0.12.

=== user ===
I have an interpolated trigram model with weights 0.6 (trigram), 0.3 (bigram) and 0.1 (unigram). For a word w, the trigram estimate is 0 because I never saw the trigram, the bigram estimate is 0.04 and the unigram estimate is 0.002. What's the interpolated probability?

=== assistant ===
Interpolation mixes the three estimates with weights that sum to 1 (I name them by order, because the slides number them differently on different pages):

$\hat{P}(w \mid u, v) = \lambda_{\text{tri}} P(w \mid u, v) + \lambda_{\text{bi}} P(w \mid v) + \lambda_{\text{uni}} P(w)$

With your numbers, term by term:

$0.6 \times 0 = 0$, $0.3 \times 0.04 = 0.012$, $0.1 \times 0.002 = 0.0002$

$0 + 0.012 + 0.0002 = 0.0122$

This is the point of interpolation: the unseen trigram contributes nothing, but the bigram and unigram still give w a non-zero probability.

=== user ===
ok, change of data: I actually did see the trigram, its estimate is 0.2. And my teammate says to use backoff instead of interpolation. What changes?

=== assistant ===
Two things change: one number, and then the method.

**Interpolation with the new trigram estimate.** The weights and the bigram and unigram terms are the same as before, so only the trigram term changes, from $0.6 \times 0 = 0$ to $0.6 \times 0.2 = 0.12$:

$0.12 + 0.012 + 0.0002 = 0.1322$

**Backoff.** Backoff does not mix: it uses the trigram if you have good evidence for it, otherwise the bigram, otherwise the unigram. Your trigram was seen, so simple backoff uses its estimate directly: 0.2. (Earlier, with the unseen trigram, it would have fallen back to the bigram estimate 0.04.) In this simple form, the probabilities are not renormalized.

The slides note that interpolation usually works better, because it never ignores the lower-order evidence.

=== user ===
last thing: how do I choose the weights? on my training set?

=== assistant ===
Not on the training set: there, the trigram estimates fit the data best, so the weights would favour the trigram and the model would overfit. Instead:

1. Estimate the N-gram probabilities on the training data and keep them fixed.
2. On a separate held-out set, search for the weights that give that set the highest probability.

A common way to do this search is the EM algorithm: start from initial weights that sum to 1, compute how much each model contributes to explaining the held-out words (E-step), update the weights in proportion (M-step), and repeat until they stop changing.

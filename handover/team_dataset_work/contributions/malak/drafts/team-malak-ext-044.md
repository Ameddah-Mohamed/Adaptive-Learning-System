id: team-malak-ext-044
slot: MAL-E44
record_type: extension
task_type: tutoring_dialogue
chapter: 3
lo_ids: ["3.1"]
topic: Chain rule, Markov assumption, unigram/bigram/N-gram models
structure: tutoring_dialogue:follow_up, counting whole sentences, then the chain rule, then the Markov assumption and its limit
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: the chain rule decomposes the sentence probability exactly but keeps long histories; the Markov assumption keeps only the last word or two; long-distance dependencies are lost
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch03", "pdf_pages": [7, 8, 9, 10, 14]}]
dialogue.student_state: follow_up
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Turn 2 asks about the last factor P(transparent | its water is so) from answer 1; answer 3 explains what the bigram approximation of answer 2 loses and why longer N-grams bring back the sparsity of answer 1.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
why can't we just get P(its water is so transparent) by counting how often the whole sentence appears in a corpus?

=== assistant ===
Because language is creative: there are so many possible sentences that most of them never appear in any corpus, even a huge one. Counting whole sentences would give probability 0 to almost everything new.

The chain rule rewrites the probability as a product of word-by-word conditional probabilities, without approximating anything:

$P(\text{its water is so transparent}) = P(\text{its}) \, P(\text{water} \mid \text{its}) \, P(\text{is} \mid \text{its water}) \, P(\text{so} \mid \text{its water is}) \, P(\text{transparent} \mid \text{its water is so})$

But look at the last factor: it still conditions on the whole history *its water is so*, so estimating it means counting long sequences again.

=== user ===
so how do you fix that last factor with the long history?

=== assistant ===
With the Markov assumption: the probability of a word depends only on the last few words, not on the whole history. With a bigram model, you keep only the previous word:

$P(\text{transparent} \mid \text{its water is so}) \approx P(\text{transparent} \mid \text{so})$

With a trigram model, you keep two: $P(\text{transparent} \mid \text{is so})$. Applied to every factor of the product above, this turns the sentence probability into a product of short conditional probabilities, and those you can estimate by counting pairs or triples of words, which appear far more often than whole sentences.

=== user ===
but doesn't that throw away information? like when the subject is far from the verb

=== assistant ===
Yes, and that is the main limit of N-gram models. The slides' example: *The computer which I had just put into the machine room on the fifth floor crashed.* What crashed is *the computer*, many words earlier, but a bigram model predicts *crashed* from *floor* alone. This is a long-distance dependency.

You can extend the context to trigrams, 4-grams or 5-grams, but each extra word brings back the problem from the start: longer sequences are rarer, so the counts get sparse again. N-gram models are an insufficient model of language in general, yet they often work well enough in practice.

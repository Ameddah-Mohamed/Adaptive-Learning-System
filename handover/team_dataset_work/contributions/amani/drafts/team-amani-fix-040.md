id: team-amani-fix-040
slot: AMA-C40
record_type: correction
task_type: misconception_correction
chapter: 3
lo_ids: ["3.1"]
topic: N-gram Language Models
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: the chain rule is exact; the approximation is the Markov assumption, which shortens each history to the last N-1 words.
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch03", "pdf_pages": [6, 7, 9, 10, 11]}]
original.id: v3-concept-markov-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right in the belief, the difference between the exact chain rule and the Markov assumption, a counterexample on the slide sentence, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-040.txt. The build step adds the question.

=== assistant ===
You are right that n-gram models rest on an approximation, and that the chain rule is where their computation starts. But the chain rule itself is exact.

The chain rule only rewrites a joint probability as a product of conditional probabilities, by applying $P(A, B) = P(A) P(B|A)$ again and again:

$P(w_1 \dots w_n) = P(w_1) P(w_2 | w_1) P(w_3 | w_1 w_2) \cdots P(w_n | w_1 \dots w_{n-1})$

Nothing is lost: each word is conditioned on its whole history. The trouble is practical: long histories such as "its water is so" are too rare to count reliably.

The approximation is the **Markov assumption**: each factor is replaced by one that looks only at the last $N - 1$ words. For a bigram model, $P(w_n | w_1 \dots w_{n-1}) \approx P(w_n | w_{n-1})$.

**A counterexample.** On the slides, $P(\text{its water is so transparent})$ equals $P(\text{its}) \times P(\text{water} | \text{its}) \times P(\text{is} | \text{its water}) \times P(\text{so} | \text{its water is}) \times P(\text{transparent} | \text{its water is so})$. This equality holds for any probability distribution: it is not an estimate. The error appears only when a bigram model replaces the last factor by $P(\text{transparent} | \text{so})$, which ignores that the sentence is about water.

**Check yourself:** a trigram model computes $P(\text{the cat sat on the mat})$; ignore the sentence-start symbols. Which factor of the chain-rule product is the first one that the trigram model changes, and what does it become?

id: team-amani-fix-046
slot: AMA-C46
record_type: correction
task_type: misconception_correction
chapter: 6
lo_ids: ["6.2", "6.6"]
topic: Word2Vec
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: a negative sample is a random non-neighbour paired with the target as a counter-example; sentiment plays no role.
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch06", "pdf_pages": [73, 82, 85]}]
original.id: v3-concept-skipgram-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what negative means in skip-gram training, how positive and negative pairs are built, counterexamples in both directions, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-046.txt. The build step adds the question.

=== assistant ===
You are right that a negative sample is something the model learns to push away. But in word2vec, *negative* describes the **training pair**, not the meaning of the word.

Skip-gram with negative sampling turns learning into a classification task: is word $c$ a real neighbour of the target word $t$?

- **Positive examples** pair $t$ with the words that actually occur in its context window.
- **Negative examples** pair $t$ with words drawn at random from the vocabulary, weighted by their frequency: $k$ of them for each positive pair.

The model raises the similarity of positive pairs and lowers it for negative pairs. Sentiment never enters.

**A counterexample, in both directions.** In the slide window "lemon, a [tablespoon of apricot jam, a] pinch", the target *apricot* forms positive pairs with *tablespoon*, *of*, *jam* and *a*. Its negative samples could be words like *aardvark*, *seven* or *forever*: neutral words, chosen only because they came up in the random draw. And a word with negative sentiment can form a positive pair: in "the movie was awful", the target *movie* and the context word *awful* form a positive example, because *awful* really occurs next to *movie*.

**Check yourself:** in "what a wonderful day", with target *wonderful* and a window of $\pm 2$ words, is (*wonderful*, *day*) a positive or a negative example? Could the word *happy* be drawn as a negative sample for *wonderful*?

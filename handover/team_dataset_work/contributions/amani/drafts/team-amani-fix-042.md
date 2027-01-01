id: team-amani-fix-042
slot: AMA-C42
record_type: correction
task_type: misconception_correction
chapter: 4
lo_ids: ["4.2", "4.5"]
topic: Sentiment Analysis
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: a stop list of frequent words can contain negation words such as not and no, and removing them reverses the meaning of negated phrases.
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch04", "pdf_pages": [35, 43, 44]}]
original.id: v3-concept-negation-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right about stop words, how negation words end up on a stop list, a counterexample review, the NOT_ method, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-042.txt. The build step adds the question.

=== assistant ===
You are right that most stop words carry no sentiment: *the*, *a* or *of* say almost nothing about whether a review is positive. But "always safe" goes too far, for two reasons:

- A stop list is often built automatically from the 10 or 50 most frequent words of the training set. Negation words such as *not* and *no* are very frequent, so they can end up on that list.
- Negation changes sentiment: "I really like this movie" and "I really don't like this movie" differ only by the negation.

**A counterexample.** With *not* on the stop list, the review "not good, not funny, not worth it" becomes "good, funny, worth it". The classifier now sees three positive cues in a negative review.

The slides also note that removing stop words does not usually help, so most Naive Bayes systems keep all words. For sentiment, negation needs the opposite of removal: the simple baseline adds NOT_ to every word after *n't*, *not*, *no* or *never* until the next punctuation mark. Then *NOT_good* becomes a feature of its own, which occurs mostly in negative reviews.

**Check yourself:** a review says "This film doesn't disappoint." What does the classifier see if *doesn't* is removed, and what does the NOT_ method turn the sentence into?

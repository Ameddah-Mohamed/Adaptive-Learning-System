id: team-amani-fix-041
slot: AMA-C41
record_type: correction
task_type: misconception_correction
chapter: 3
lo_ids: ["3.1", "3.5"]
topic: N-gram Language Models
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: fluent samples can be copied training text; generalisation is measured on unseen text, for example by test-set perplexity.
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch03", "pdf_pages": [30, 42, 48, 49, 54, 55]}]
original.id: v3-concept-lm-sampling-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what sampling does show, why fluent samples can be copied training text, a counterexample with a Shakespeare 4-gram model, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-041.txt. The build step adds the question.

=== assistant ===
You are right that samples tell us something: the slides call sampling an important way to see what knowledge a model holds, and the samples become more fluent from unigrams to bigrams to trigrams. But fluency shows how well the model reproduces its training text, not how well it predicts new text.

The reason is sparsity. With a large $N$, most histories were seen with very few continuations, often only one, so sampling follows the training corpus word for word. The Shakespeare slides show how sparse the counts are: 99.96% of the possible bigrams never occur in the corpus.

**A counterexample.** A 4-gram model trained on Shakespeare produces sentences that sound just like Shakespeare, and some of them are copied straight from the plays, because many histories have a single continuation. Now give the same model a new sentence. Any 4-gram it never saw gets probability 0, just as $P(\text{breakfast} | \text{ate}) = 0$ on the slides when the training set only had "ate lunch" and "ate dinner". One such zero makes the probability of the whole test set 0, and the perplexity cannot even be computed. Fluent samples, no generalisation.

Generalisation is measured on text the model has never seen: the perplexity on a held-out test set, where lower is better.

**Check yourself:** model A writes very fluent samples and has a perplexity of 900 on the test set. Model B writes rougher samples and has a test perplexity of 250. Which model generalises better, and why do the samples not settle the question?

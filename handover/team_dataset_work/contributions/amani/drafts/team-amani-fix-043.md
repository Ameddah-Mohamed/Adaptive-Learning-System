id: team-amani-fix-043
slot: AMA-C43
record_type: correction
task_type: misconception_correction
chapter: 4
lo_ids: ["4.1", "4.2"]
topic: Text Classification
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: the assumption makes the probabilities too extreme, but the decision only needs the highest-scoring class, and that ranking is often still right.
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch04", "pdf_pages": [19, 23, 51]}]
original.id: v3-concept-bow-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right about the false assumption, why the argmax decision survives it, a counterexample with a word pair counted twice, when it does hurt, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-043.txt. The build step adds the question.

=== assistant ===
You are right that the assumption is false. Naive Bayes treats the words of a document as independent given the class, but real words depend on each other, as in "San Francisco" or "not good". And it has a cost: the probabilities Naive Bayes computes are often far too close to 0 or 1.

Where the belief goes wrong is the step from bad probabilities to bad classification. To classify, Naive Bayes only needs the class with the highest score, $c_{NB} = \arg\max_c P(c) \prod_i P(x_i | c)$. A wrong probability still gives the right class as long as the classes stay in the right order.

**A counterexample.** "Hong Kong" almost always appears as a pair. In a classifier with the classes *travel* and *sport*, Naive Bayes counts *Hong* and *Kong* as two independent pieces of evidence, so the same evidence for *travel* enters twice and the travel probability comes out too high. But both the real and the doubled evidence point to *travel*, so the decision does not change. This is why the slides call Naive Bayes "not so naive": fast, good with very small training sets, and a dependable baseline for text classification.

The assumption does hurt in two situations: when doubled evidence outweighs other words that point to the other class, and when you need the probability itself, not only the decision.

**Check yourself:** Naive Bayes gives $P(\text{spam} | \text{email}) = 0.999$, but among emails like this one only 70% are spam. Is the classification wrong? Can you trust the 0.999?

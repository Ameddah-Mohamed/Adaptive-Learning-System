id: team-amani-fix-044
slot: AMA-C44
record_type: correction
task_type: misconception_correction
chapter: 5
lo_ids: ["5.1", "5.2"]
topic: Logistic Regression
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: logistic regression usually wins with enough data, but Naive Bayes can do as well or better on very small training sets or short texts, and trains much faster.
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch05", "pdf_pages": [4, 8]}, {"doc": "ch04", "pdf_pages": [51]}]
original.id: v3-concept-gen-disc-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by why logistic regression usually wins, why that fails with very little data, a counterexample with a tiny training set, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-044.txt. The build step adds the question.

=== assistant ===
You are right that logistic regression usually does better when there is enough data. As a discriminative classifier it learns all its weights together, so when two features are correlated it shares the weight between them instead of counting the same evidence twice, as Naive Bayes does.

"Always" is where it fails. Logistic regression sets one weight per feature by gradient descent, and with very little data those weights are unreliable. Naive Bayes, a generative classifier, only needs the word counts of each class, so it reaches a reasonable classifier with fewer examples: the slides list "works well with very small amounts of training data". It is also much faster to train, since counting takes one pass over the data instead of many epochs of gradient descent.

**A counterexample.** Train both on 20 short labelled product reviews with a vocabulary of several thousand words. Logistic regression has to set thousands of weights from 20 examples. Naive Bayes only estimates $P(w | c)$ from counts with add-1 smoothing. On very small training sets and on short texts, Naive Bayes has been found to match or beat logistic regression.

So the choice depends on the amount of data, and on whether you need a fast, robust baseline or the best accuracy.

**Check yourself:** for a new task you have 30 labelled tweets today, and in a month you will have 50,000, with many correlated features. Which classifier would you try first in each case, and why?

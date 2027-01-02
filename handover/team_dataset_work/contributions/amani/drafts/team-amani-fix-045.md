id: team-amani-fix-045
slot: AMA-C45
record_type: correction
task_type: misconception_correction
chapter: 5
lo_ids: ["5.4"]
topic: Gradient Descent
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: an epoch is one pass over all the data; with mini-batches there is one update per batch, so 1,000 examples in batches of 10 give 100 updates per epoch.
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch05", "pdf_pages": [57, 59]}]
original.id: v3-concept-minibatch-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what an epoch is, how the number of updates follows from the batch size, a counterexample with the count worked out, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-045.txt. The build step adds the question.

=== assistant ===
You are right that an epoch is a unit of training. But an epoch is one pass over all the training examples, not one update, and how many updates it contains depends on the batch size.

In mini-batch training the gradient is computed over $m$ examples at a time, and the weights are updated after every mini-batch with $\theta_{t+1} = \theta_t - \eta \nabla L$. So an epoch contains one update per mini-batch:

- stochastic gradient descent ($m = 1$): one update per example;
- mini-batch training, for example $m = 10$: one update per 10 examples;
- batch training ($m$ = the whole training set): one update per epoch. This is the only case in which the belief is true.

**A counterexample.** With 1,000 training examples and mini-batches of 10, one epoch contains $\frac{1{,}000}{10} = 100$ updates. With stochastic gradient descent on the same data it contains 1,000, and with batch training just 1.

**Check yourself:** you train on 12,000 examples with mini-batches of 400 for 3 epochs. How many weight updates are made in total?

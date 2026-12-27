id: team-malak-ext-049
slot: MAL-E49
record_type: extension
task_type: tutoring_dialogue
chapter: 5
lo_ids: ["5.5"]
topic: Regularisation: overfitting, L2 (ridge), L1 (lasso)
structure: tutoring_dialogue:changed_question, L2 against overfitting, then a goal of few features, then a very large alpha
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: the 4-gram features overfit; L2 penalizes the squared weights and keeps many small weights; for few features L1 penalizes absolute values and sets many weights to zero; a very large alpha pushes all weights toward zero
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch05", "pdf_pages": [61, 62, 63, 64, 65, 66, 67]}]
dialogue.student_state: changed_question
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Answer 2 keeps the overfitting diagnosis and the penalty with alpha from answer 1 and replaces only the L2 term with L1; answer 3 changes alpha in the L1 objective of answer 2.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
My logistic regression sentiment classifier with 4-gram features gets 100% accuracy on training and around 60% on test. Why, and how would L2 regularization fix it?

=== assistant ===
This is overfitting. With 4-gram features on a small training set, the model can memorize: a 4-gram like *tell you how much* may occur in only one class in training, so it predicts that class perfectly and gets a very high weight. On the test set, new 4-grams appear and those weights help nothing.

Regularization adds a penalty term to the objective that punishes large weights. The idea is that fitting the data a little less well with small weights beats fitting it perfectly with large ones. With L2, the penalty is the sum of the squared weights:

$\hat{\theta} = \arg\max_{\theta} \sum_{i} \log P(y^{(i)} \mid x^{(i)}) - \alpha \sum_{j} \theta_j^2$

$\alpha$ is a hyperparameter that sets how strong the penalty is. L2 prefers many small weights over a few huge ones, so no single memorized 4-gram can dominate. It is also easy to optimize, because the derivative of $\theta^2$ is simply $2\theta$.

=== user ===
change of plan: my teacher wants the final model to use as few features as possible, so it's easy to explain. still L2?

=== assistant ===
The diagnosis and the idea stay the same: you still add a penalty on the weights, with $\alpha$ setting its strength. What changes is the penalty itself, because L2 never sets weights to exactly zero, so every feature would stay in the model.

Use L1 (lasso) instead, the sum of the absolute values of the weights:

$\hat{\theta} = \arg\max_{\theta} \sum_{i} \log P(y^{(i)} \mid x^{(i)}) - \alpha \sum_{j} |\theta_j|$

L1 prefers sparse solutions: some larger weights, and many weights set to zero. A feature with weight zero plays no part, so you end up with far fewer features, which is what your teacher wants. The cost is optimization: the derivative of $|\theta|$ is not continuous at zero, so L1 is harder to optimize than L2.

=== user ===
and what if I set alpha really huge?

=== assistant ===
Then the penalty dominates the objective. Keeping the weights near zero becomes more important than fitting the data, so with L1 almost every weight goes to zero, and the model predicts poorly even on the training set. You go from memorizing too much to learning too little.

That is why $\alpha$ is a hyperparameter you tune: try several values and keep the one that performs best on data that was not used for training.

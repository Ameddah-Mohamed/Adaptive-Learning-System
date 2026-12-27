id: team-malak-ext-048
slot: MAL-E48
record_type: extension
task_type: tutoring_dialogue
chapter: 5
lo_ids: ["5.1"]
topic: Generative vs discriminative classifiers; components of a probabilistic classifier
structure: tutoring_dialogue:follow_up, the cat and dog intuition, then the collar shortcut, then the four components
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: a generative classifier models each class and compares how well each fits; a discriminative one learns directly to separate them, using any feature that does so; logistic regression needs features, a classification function, a loss and an optimizer
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch05", "pdf_pages": [4, 6, 7, 8, 9, 10]}]
dialogue.student_state: follow_up
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Turn 2 asks about the collar example from answer 1; answer 2 links that shortcut to overfitting; answer 3 points back to computing P(c|d) directly, the discriminative idea of answer 1.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
the slides say naive bayes is generative and logistic regression is discriminative. what does that mean with the cat/dog images thing?

=== assistant ===
The difference is what each one learns.

A **generative** classifier builds a model of each class: one model of what a cat image looks like (whiskers, ears, eyes) and one of what a dog image looks like. Each model can say how cat-like or dog-like an image is. For a new image, you run both models and pick the one that fits better. Naive Bayes does this with $P(d \mid c) P(c)$: how likely the document is under each class, times how common the class is.

A **discriminative** classifier never models what a cat is. It only learns what separates the two classes in the training data, and computes $P(c \mid d)$ directly. The slides' joke: if all dog images happen to have collars, it can decide "collar means dog" and ignore everything else.

=== user ===
the collar thing sounds risky though? what if a cat wears a collar

=== assistant ===
Exactly, that is the point of the joke. A discriminative classifier uses whatever separates the training examples, even a feature that has nothing to do with being a dog. If that shortcut does not hold for new images, like a cat wearing a collar, the classifier is confidently wrong.

You will see the same danger with text in this chapter: a word that happens to occur in only one class can get a very large weight and fail on test data. This is overfitting, and regularization is the tool that limits it.

=== user ===
ok so what do I actually need to build a logistic regression classifier?

=== assistant ===
Four components, given training pairs of inputs and correct labels:

1. **A feature representation**: each input becomes a vector of features, such as word counts.
2. **A classification function** that computes $P(y \mid x)$: the sigmoid for two classes, the softmax for more. This is the "compute $P(c \mid d)$ directly" from before, which makes the model discriminative.
3. **An objective function** to learn from: cross-entropy loss.
4. **An optimization algorithm** for that objective: stochastic gradient descent.

They work in two phases. In training, stochastic gradient descent and the cross-entropy loss learn the weights and the bias. At test time, the classifier computes $P(y \mid x)$ with those weights and returns the label with the higher probability.

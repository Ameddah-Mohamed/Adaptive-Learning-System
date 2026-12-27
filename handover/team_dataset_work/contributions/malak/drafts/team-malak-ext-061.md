id: team-malak-ext-061
slot: MAL-E61
record_type: extension
task_type: tutoring_dialogue
chapter: 11
lo_ids: ["11.4"]
topic: Fine-tuning encoders: [CLS] classification, pair classification, sequence labeling, contextual embeddings
structure: tutoring_dialogue:changed_question, sentiment with [CLS], then tagging every token, then a hidden size of 1024
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: sentiment: W_C of 3 x 768 = 2,304 weights applied to the [CLS] vector; tagging with 17 tags: W_K of 17 x 768 = 13,056 weights applied to each of the 10 token vectors; with hidden size 1024: 17 x 1024 = 17,408 weights, the rest unchanged
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch11", "pdf_pages": [24, 25, 26, 27, 28, 29]}]
dialogue.student_state: changed_question
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Answer 2 keeps the head and training of answer 1 but changes the task to per-token tagging; answer 3 keeps the tagging setup of answer 2 and changes only the hidden size.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: Arithmetic checked: 3 x 768 = 2,304; 17 x 768 = 13,056; 17 x 1024 = 17,408. The 17 tags and 10 tokens are the student's own numbers.

=== user ===
I fine-tune BERT (hidden size 768) for 3-way sentiment classification. What exactly is added on top, and how big is it?

=== assistant ===
A **classifier head** on the [CLS] token.

- [CLS] is prepended to every input. Its output vector in the final layer, $z_{CLS}$, represents the whole sequence.
- The head is a weight matrix $W_C \in \mathbb{R}^{3 \times d_h}$ that maps $z_{CLS}$ to one score per class, followed by a softmax.

With $d_h = 768$: $3 \times 768 = 2{,}304$ weights.

To classify a text: run it through BERT to get $z_{CLS}$, compute $W_C z_{CLS}$, apply the softmax and take the most probable class. Training uses labelled texts and cross-entropy. The loss can also update BERT's own weights, but good results usually need only small changes, often in the last few layers.

=== user ===
Now the task is part-of-speech tagging with 17 tags, on a sentence of 10 tokens. What changes?

=== assistant ===
The idea of a linear layer plus softmax, the training with cross-entropy and the option of updating BERT itself all stay. Two things change.

**Which vectors go to the head.** Not $z_{CLS}$ alone: the final output vector of **every token** is passed to the classifier, so the 10 tokens give 10 softmax distributions over the tags, and the argmax of each is its predicted tag.

**The size of the head.** $W_K \in \mathbb{R}^{k \times d_h}$ with k = 17 tags:

$17 \times 768 = 13{,}056$ weights

The same $W_K$ is used for all 10 positions, so the sentence length does not change the number of weights.

=== user ===
And if I switch to a model with hidden size 1024, like XLM-RoBERTa?

=== assistant ===
Only $d_h$ changes. The task, the 17 tags and the per-token classification are the same, so:

$17 \times 1024 = 17{,}408$ weights

The 10 tokens still give 10 distributions. The head grows in proportion to $d_h$, but it remains tiny compared with the encoder itself, about 550M parameters for XLM-RoBERTa.

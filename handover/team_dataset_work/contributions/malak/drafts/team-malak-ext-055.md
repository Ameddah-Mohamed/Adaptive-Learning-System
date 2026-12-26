id: team-malak-ext-055
slot: MAL-E55
record_type: extension
task_type: tutoring_dialogue
chapter: 8
lo_ids: ["8.4"]
topic: Stacked and bidirectional RNNs
structure: tutoring_dialogue:changed_question, tagging, then generation, then whole-text classification
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: for tagging, a bidirectional RNN concatenates a forward and a backward state at each word; for generation, it cannot be used because the right context does not exist yet, so use a left-to-right, possibly stacked, RNN; for classification, combine the final forward and backward states
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [25, 26, 27]}]
dialogue.student_state: changed_question
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Answer 2 keeps the per-position RNN states of answer 1 and drops the backward RNN because the right context is missing; answer 3 brings back the forward and backward RNNs of answer 1 and their 256-value concatenation, but uses only the final states.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
I'm labelling each word of a sentence with its entity type. Should I use a bidirectional RNN, and how is its state at each word built? Each direction has 128 hidden units.

=== assistant ===
Yes, it fits this task well. A normal RNN predicts at word t from the left context only, but entity labels often depend on what comes after: in *Washington announced …* versus *Washington Street*, the next word matters.

A bidirectional RNN combines two independent RNNs:

- a forward RNN that reads $x_1, \dots, x_t$ and gives $h_t^f$;
- a backward RNN that reads $x_t, \dots, x_n$ from the end and gives $h_t^b$.

At each word, the two are concatenated: $h_t = [h_t^f ; h_t^b]$. With 128 units in each direction, each word gets a vector of $128 + 128 = 256$ values that describes both its left and its right context, and your tagger predicts the label from it.

=== user ===
now a different project: the model must generate text word by word, like a language model. still bidirectional?

=== assistant ===
No. What still holds is that you need an RNN that builds a state for each position. What changes is the information available: when generating, the model produces word t before word t+1 exists. The backward RNN of a bidirectional model needs the words to the right, so at generation time it has nothing to read.

Use a left-to-right RNN instead. If you need more capacity, stack several: the output sequence of one RNN becomes the input of the next. Stacked RNNs generally do better than a single layer, because lower layers can build abstractions for the higher ones, but training cost rises quickly with the number of layers.

=== user ===
and a third case: classifying whole movie reviews as positive or negative?

=== assistant ===
Then bidirectional works again, because the whole review is available before you classify it. You no longer need a state per word, only one for the whole text: take the final hidden state of the forward pass and the final hidden state of the backward pass, and combine them into one representation of the review. This combined vector is the input to the classifier. With 128 units per direction and concatenation, as in the first case, it again has 256 values.

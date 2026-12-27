id: team-malak-ext-058
slot: MAL-E58
record_type: extension
task_type: tutoring_dialogue
chapter: 10
lo_ids: ["10.5"]
topic: Finetuning: continued pretraining, instruction tuning/alignment
structure: tutoring_dialogue:follow_up, what finetuning is, then how the first type is trained, then how to get the weights
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: finetuning continues training a pretrained model on new data; continued pretraining updates all parameters and keeps the original objective, next-word prediction with cross-entropy for a causal model such as GPT-2; the weights are loaded with Hugging Face Transformers from a causal checkpoint such as gpt2, trained further and saved
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [42, 43, 44, 45, 46, 56]}]
dialogue.student_state: follow_up
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Turn 2 asks how the medical example of answer 1 is trained; turn 3 asks how to get the weights for the training described in answer 2, and answer 3 refers back to the medical case and to continued pretraining.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: 

=== user ===
what does finetuning an LLM mean?

=== assistant ===
It means taking a model that has already been fully pretrained and **running additional training passes on new data**.

You need it when the model must work well on something it saw little of during pretraining, for example:

- a specialised domain, like medical or legal text;
- a language that was rare in the pretraining data.

Instead of training a new model from scratch, you simply continue training the existing one on data from that domain or language. Everything that happens after pretraining is often grouped under the name *post-training*.

=== user ===
for that medical case, how is the model trained? is it a new kind of task?

=== assistant ===
No, the task stays the same. In the simplest type, called **continued pretraining**:

- all the parameters of the model are trained further;
- with the same objective the model was pretrained with: for a causal LLM such as GPT-2, predicting the next word;
- and the same loss function, cross-entropy.

It is as if the medical texts were added at the end of the pretraining data, which is where the name comes from. The objective is preserved: a masked model like BERT would keep predicting masked words instead.

One drawback: with a huge LLM, updating all the parameters is expensive in computation, memory and time. That's why the slides also present parameter-efficient finetuning, which updates only a small subset of parameters.

=== user ===
ok and how do i actually get the model's weights to do that?

=== assistant ===
You need access to the pretrained weights. A common way is the **Hugging Face Transformers** library, which loads pretrained models such as BERT or GPT-2 and handles the weights for you. The steps are:

1. Load the model and its tokenizer by name, with `from_pretrained`. For next-word continued pretraining, choose a causal checkpoint, for example `"gpt2"`. (The slides' example loads `"bert-base-uncased"`, but BERT is trained on masked words, not the next word.)
2. Prepare your new data: process it, load it and split it.
3. Train the model further on it.
4. Save the finetuned model and the tokenizer with `save_pretrained`.

For the medical case, step 2 is where your medical texts come in, and step 3 is the continued pretraining we just described.

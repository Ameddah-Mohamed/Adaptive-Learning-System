id: team-amani-fix-054
slot: AMA-C54
record_type: correction
task_type: misconception_correction
chapter: 10
lo_ids: ["10.1", "10.3", "10.5"]
topic: Fine-Tuning
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: no gradient is computed and no weight changes; the examples are part of the input, and their effect ends with that prompt.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [9, 10, 11, 56, 58]}]
original.id: v3-concept-finetune-types-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right about the effect of the examples, how they act only through the context, a counterexample with two prompts, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: The slides do not use the term few-shot; the cited pages cover prompting as conditional generation (ch10 p9-11) and finetuning by gradient descent (p56, p58), which the reply contrasts.

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-054.txt. The build step adds the question.

=== assistant ===
You are right that the examples change what the model does: with a few solved examples in the prompt, it often follows the format and the task much better than without them. But they change its behaviour through the **input**, not through the weights.

A language model generates each token conditioned on the prefix it is given. The slides frame tasks such as sentiment analysis or question answering in this way: you write a prompt, and the model predicts what comes next. In few-shot prompting, the examples are simply part of that prefix. Attention lets the new question read from the examples' tokens, but this is a forward pass only:

- no loss is computed and no gradient is backpropagated;
- the weights after the prompt are exactly the weights before it.

Changing the weights is **finetuning**: gradient descent on training examples, as on the slides about finetuning and LoRA. Its effect stays after training; the effect of a prompt does not.

**A counterexample.** Give a model four reviews labelled with made-up words: positive reviews are labelled "blue", negative ones "red". Then give a new positive review: the model answers "blue". Now send a separate prompt, with no history, that contains only another positive review and an empty label. Nothing in it says what "blue" and "red" mean, and the model has no reason to answer "blue". If the four examples had been trained into the weights, the second prompt would still show their effect.

**Check yourself:** a model reads a prompt with 5 examples and answers correctly. How many gradient updates were made to its weights, and what would you have to do for the examples to affect later prompts that do not contain them?

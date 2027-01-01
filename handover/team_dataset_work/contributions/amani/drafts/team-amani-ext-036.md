id: team-amani-ext-036
slot: AMA-E36
record_type: extension
task_type: tutoring_dialogue
chapter: 11
lo_ids: ["11.2"]
topic: BERT architecture: sizes, WordPiece/subwords, context length
structure: tutoring_dialogue:wrong_method
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: the limit is 512 subword tokens including [CLS] and [SEP]; the text gives 612, so 100 tokens are too many.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch11", "pdf_pages": [9, 10, 19]}]
dialogue.student_state: wrong_method
dialogue.misconception: Counts BERT's 512 input limit in words instead of subword tokens, and forgets the special tokens.
dialogue.depends_on_earlier_turn: The tutor's last answer adds the special tokens to the 610 subword tokens the student found in turn 2 and compares with the student's 500 words from turn 1.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student shows work with a wrong idea. Name the idea, ask a question that exposes it, let the student repair the work, then confirm.

=== user ===
i want to classify a review of 500 words with BERT. the input limit is 512, and 500 < 512, so it fits in one input. right?

=== assistant ===
The limit of 512 is right, but you compared it with the wrong unit. BERT never sees words: its input is the output of a subword tokenizer with a vocabulary of about 30,000 tokens.

What happens to a rare or long word with such a vocabulary? And what is the unit of the 512, then?

=== user ===
rare words get split into several pieces, so the 512 is subword tokens. i ran the tokenizer and got 610 tokens. so it doesnt fit

=== assistant ===
Right, 610 subword tokens for 500 words is typical: many words become two or more pieces. There is one more thing to count. Before the input reaches BERT, special tokens are added: `[CLS]` at the start and `[SEP]` at the end. How many tokens is the input then, and how many are over the limit?

=== user ===
610 + 2 = 612. 612 - 512 = 100 too many

=== assistant ===
Correct:

- input length: $610 + 2 = 612$ tokens
- over the limit: $612 - 512 = 100$ tokens

So the review does not fit. You can truncate it to 510 subword tokens plus the two special tokens, losing the end of the review, or split it into two chunks and combine their predictions. The limit is fixed because attention compares every token with every other, so time and memory grow quadratically with the input length.

**Result:** no, the review becomes 612 tokens, 100 more than BERT's limit of 512

id: team-malak-ext-060
slot: MAL-E60
record_type: extension
task_type: tutoring_dialogue
chapter: 11
lo_ids: ["11.1"]
topic: Bidirectional encoders vs causal LMs; architecture
structure: tutoring_dialogue:follow_up, attention in the two models, then why next-word training fails, then what replaces it
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: in a causal model each output uses the current and earlier inputs and predicts the next word; in a bidirectional encoder each output uses all inputs, so next-word prediction would be trivial; it is trained by masked language modelling, predicting sampled tokens, some of which stay unchanged
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch11", "pdf_pages": [3, 5, 6, 12, 13, 14]}]
dialogue.student_state: follow_up
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Turn 2 refers to BERT as the second one and depends on the visibility difference of answer 1; answer 3 replaces the objective rejected in answer 2 and reuses the bidirectional attention of answer 1.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
how is BERT's attention different from GPT's?

=== assistant ===
It is the same self-attention, with one difference: what each position can see.

- In GPT, a causal model, the output at each position is computed using **the inputs up to and including it**. A mask hides the later tokens.
- In BERT, a bidirectional encoder, each output is computed using **all the inputs**, before and after the position. The mask is removed.

So in *the bank of the river*, BERT's vector for *bank* can use *river*, which comes after it; GPT's cannot.

=== user ===
so why can't the second one be trained by predicting the next word like GPT?

=== assistant ===
Because of exactly that difference. If every position can see all the inputs, then at position i the model already sees the word at position i + 1. Asking it to predict that word would be trivial: it could simply copy it, and it would learn nothing useful.

GPT doesn't have this problem. At position i, its attention uses positions 1 to i, including i itself, and it is trained to predict the word at position i + 1, which the mask keeps hidden.

=== user ===
what does it do instead then?

=== assistant ===
It predicts **missing** words instead of the next one: **masked language modelling**. In BERT:

1. 15% of the input tokens are sampled for learning.
2. Of those, 80% are replaced with [MASK], 10% with a random token and 10% are left unchanged.
3. The model must predict the original token at each sampled position, using the words on both sides, which is the bidirectional attention from my first answer.

All the tokens take part in attention, but only the sampled ones count in the cross-entropy loss. For 90% of the sampled tokens the original word is hidden or replaced, so seeing the whole sentence doesn't give it away. The other 10% stay unchanged: there the model does see the right word, but it can't tell which tokens were sampled, so it can't simply copy.

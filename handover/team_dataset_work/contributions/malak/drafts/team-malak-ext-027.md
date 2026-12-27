id: team-malak-ext-027
slot: MAL-E27
record_type: extension
task_type: grounded_answer
chapter: 11
lo_ids: ["11.1"]
topic: Bidirectional encoders vs causal LMs; architecture
structure: two numbered passages, then an answer that cites them
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: no: BERT produces a contextual vector for every input token but is generally not used to generate running text; its self-attention drops the causal mask, so each output uses all the inputs rather than the current and earlier ones, which is also why it cannot be trained by next-word prediction
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch11", "pdf_pages": [5, 6, 8, 9, 12]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: 

=== user ===
### Course material (numbered):
[1] In a causal (backward-looking) transformer, each output of a self-attention layer is computed using the current input and the inputs before it. In a bidirectional encoder, each output is computed using all the inputs, before and after the current one. Bidirectional encoders produce an encoding for each input token, but they are generally not used to produce running text by decoding or sampling.
[2] Bidirectional encoders use the same transformer architecture as causal models, except that the causal mask, which hides later positions, is removed from the self-attention computation. The original BERT had a 30,000-token subword vocabulary, hidden layers of size 768 and 12 transformer layers with 12 attention heads each, about 100M parameters in total, and a fixed input size of 512 subword tokens, so it reads up to 512 tokens at a time. Since the next word is visible to a bidirectional encoder, it cannot be trained by predicting the next word; it is trained to predict missing tokens instead.

### Student question:
Can I use BERT to continue a story, like GPT does? And what is actually different in its architecture?

=== assistant ===
**Continuing a story: not really.** A bidirectional encoder produces an encoding, a vector, for each token of its input, but it is generally not used to produce running text by decoding or sampling [1].

**What is different in the architecture.** Surprisingly little: BERT uses the same transformer architecture, except that the causal mask is removed from self-attention [2]. That single change means:

- in a causal model, the output at each position uses the current input and the earlier ones [1];
- in BERT, each output uses all the inputs, before and after the position [1].

Note that [2] speaks of the causal mask, the one that hides later positions. Removing it is not the same as removing every mask, and the passages don't say that BERT uses no masking at all.

**Why this matters for training.** Because every position can see the words that follow it, BERT cannot be trained by predicting the next word: it would simply see it [2]. It is trained to predict missing tokens instead [2].

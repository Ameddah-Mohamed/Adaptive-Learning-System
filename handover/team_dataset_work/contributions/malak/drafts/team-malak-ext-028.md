id: team-malak-ext-028
slot: MAL-E28
record_type: extension
task_type: concept_explanation
chapter: 11
lo_ids: ["11.1"]
topic: Bidirectional encoders vs causal LMs; architecture
structure: the unmasked attention computation, its cost and its consequences, with numbers
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: the encoder computes softmax(QK transposed over root d_k)V with no mask, so all N squared scores are used: 262,144 per head for N = 512 against 131,328 for a causal head; the cost is quadratic, which motivates a fixed 512-token input, next-word training becomes impossible, and the model is not used for generation
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch11", "pdf_pages": [5, 6, 7, 8, 9, 10, 12]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: Arithmetic checked: 512 x 512 = 262,144; 512 x 513 / 2 = 131,328.

=== user ===
For someone who knows transformers: what exactly changes in a bidirectional encoder compared with a causal model, and what are the consequences?

=== assistant ===
**The computation.** As in a causal model, the input embeddings X are multiplied by $W^Q$, $W^K$ and $W^V$ to give Q, K and V for the whole sequence. Then

$A = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right) V$

The only change from chapter 9 is that the causal mask is gone: no $-\infty$ above the diagonal. The output vectors $a_1, \dots, a_N$ have the same length as the input, and each is contextualized by the entire sequence.

**What this means in numbers.** For N = 512 tokens, one head computes $512 \times 512 = 262{,}144$ scores, and all of them are used. A causal head uses only the cells on or below the diagonal: $512 \times 513 / 2 = 131{,}328$. Removing the mask does not change the size of $QK^T$; it only stops discarding half of it.

**Consequences.**

1. **Cost.** Time and memory still grow quadratically with the input length. This is why BERT and XLM-RoBERTa use a fixed input size of 512 subword tokens, so they read up to 512 tokens at a time: long enough for useful context, short enough to compute.
2. **Training objective.** Next-word prediction no longer works, because the next word is visible. The model is trained by predicting missing tokens, masked language modelling, with a probability distribution over the vocabulary for each missing item.
3. **Use.** The model produces one contextual vector per token, useful for downstream tasks, but it is generally not used to generate running text.

**Scale.** BERT: 30,000-token vocabulary, hidden size 768, 12 layers of 12 heads, about 100M parameters. XLM-RoBERTa: 250,000 tokens over 100 languages, hidden size 1024, 24 layers of 16 heads, about 550M parameters.

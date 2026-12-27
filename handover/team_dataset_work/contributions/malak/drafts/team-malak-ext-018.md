id: team-malak-ext-018
slot: MAL-E18
record_type: extension
task_type: concept_explanation
chapter: 9
lo_ids: ["9.7"]
topic: Language modelling head, unembedding, weight tying, final model
structure: shapes, cost and the effect of weight tying, with numbers
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: only the last position's final vector is used; its logits have size |V| and cost d times |V| multiplications; with |V| = 50,000 and d = 512, tying saves 25.6 million parameters, at the price of one matrix serving both directions
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [62, 63, 64, 65]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: Arithmetic checked: 50,000 x 512 = 25,600,000.

=== user ===
For someone who knows the basics: what are the precise shapes and costs in the language modelling head, and what does weight tying really change?

=== assistant ===
**Which vector is used.** To predict the word at position N+1, the head takes only the output of the final layer at the last position N, $h_N^L$, of shape [1 × d]. The earlier positions have influenced it through attention, but they are not fed to the head directly.

**Shapes.**

- Unembedding: $u = h_N^L E^T$, with $E^T$ of shape [d × |V|], so the logits $u$ have shape [1 × |V|]: one score per vocabulary word.
- Softmax: $y = \text{softmax}(u)$, also [1 × |V|], a probability distribution over the next word.

**Cost.** Each logit is a dot product of length d, so one prediction takes d × |V| multiplications. The vocabulary is usually much larger than d, so this single matrix product is a noticeable part of the work at every generated token.

**What weight tying changes, in numbers.** Take |V| = 50,000 and d = 512. The embedding matrix $E$ has $50{,}000 \times 512 = 25{,}600{,}000$ parameters. Without tying, the unembedding would be a second matrix of the same size; with tying it is $E^T$, so tying saves 25.6 million parameters.

**The consequence.** During training, $E$ receives updates from both ends: as the input embedding and as the output scorer. It must become good at both mappings at once: a word's row must represent the word when it is read and point in the right direction when it should be predicted. The model loses the freedom to use different vectors for "reading" and "predicting" a word, and in exchange it gets fewer parameters.

**Context.** For transformer language models, the context used to compute $h_N^L$ is the context window, which can be 2K, 4K or even 32K tokens in very large models.

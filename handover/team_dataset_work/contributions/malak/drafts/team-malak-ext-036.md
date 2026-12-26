id: team-malak-ext-036
slot: MAL-E36
record_type: extension
task_type: concept_explanation
chapter: 13
lo_ids: ["13.7"]
topic: Span-based neural constituency parsing
structure: the decoding recursion, then what replaces the grammar and the consequences
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: the tree score decomposes into a sum of span scores, decoded by s_best(i, j) = max over labels of s(i, j, l) plus max over k of s_best(i, k) + s_best(k, j); the grammar is replaced by learned span representations, so constraints are only as good as the training data, and spans are scored separately
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch13", "pdf_pages": [52, 54, 55, 56, 57, 58]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
For someone who knows the basics of neural CKY: how exactly is the best tree found, and what are the limits and consequences of the approach?

=== assistant ===
**Precise formulation.** A tree is a set of labelled spans $T = \{(i_t, j_t, l_t) : t = 1, \dots, |T|\}$, scored by

$s(T) = \sum_{(i, j, l) \in T} s(i, j, l)$, and $\hat{T} = \arg\max_T s(T)$

**Decoding with a CKY variant.** Let $s_{best}(i, j)$ be the score of the best subtree over (i, j).

- Length one: $s_{best}(i, i+1) = \max_l s(i, i+1, l)$
- Longer spans: $s_{best}(i, j) = \max_l s(i, j, l) + \max_k [s_{best}(i, k) + s_{best}(k, j)]$

Each span takes its best label, plus the best split point k into two sub-spans. Filling spans from short to long builds the tree bottom-up, as in CKY.

**What replaces the grammar.** In classical parsing, the grammar constrains which constituents may combine. Here there is none: the constraints are learned implicitly by the network that maps spans to labels.

**Consequences:**

1. **The score decomposes over spans.** The label choice and the split are chosen separately in the recursion: the tree score has no term for how two constituents combine. Context reaches a span only through the encoder.
2. **The constraints are only as good as the data.** Nothing forbids an odd combination of labels if the scores favour it; the parser relies on its training on treebank trees.
3. **Context matters.** Spans are built from contextual vectors (BERT, first subword per word, then extra layers such as 8 Transformer layers), and the fencepost halves let a span's right edge and left edge carry different information.

**The span vector**, for reference: $v(i, j) = [\vec{y}_j - \vec{y}_i ; \overleftarrow{y}_{j+1} - \overleftarrow{y}_{i+1}]$, fed to $W_2 \, \text{ReLU}(\text{LayerNorm}(W_1 v))$.

id: team-malak-ext-035
slot: MAL-E35
record_type: extension
task_type: grounded_answer
chapter: 13
lo_ids: ["13.7"]
topic: Span-based neural constituency parsing
structure: two numbered passages, then an answer that cites them
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: in Book the flight through Denver, the span the flight is span(1,3), represented by concatenating the differences of the rightward halves at 3 and 1 and of the leftward halves at 4 and 2, where 4 is the output for through; an MLP gives a score for each label; the tree score is the sum of its span scores, and a CKY variant finds the best tree
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch13", "pdf_pages": [52, 54, 55, 56, 57, 58]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: 

=== user ===
### Course material (numbered):
[1] CKY enumerates all parses without saying which is correct. Span-based parsing trains a neural classifier to score each constituent and uses a modified CKY to find the best-scoring tree, with no hand-written grammar. A tree is a set of labelled spans (i, j, l); its score is the sum of their scores s(i, j, l).
[2] Words are encoded with BERT (first subword per word) and further layers. Each output y_t is split into a rightward and a leftward half. Span (i, j) is represented by v(i, j) = [→y_j − →y_i ; ←y_(j+1) − ←y_(i+1)], and an MLP, s(i, j, ·) = W2 ReLU(LayerNorm(W1 v(i, j))), gives one score per label.

### Student question:
In "Book the flight through Denver", how would this parser score the span "the flight" as an NP, and how does that help choose the whole tree?

=== assistant ===
**Representing the span.** *the flight* runs from fencepost 1 to fencepost 3, so it is span (1, 3). The words are encoded with BERT, and each output is split into a rightward and a leftward half [2]. The span vector takes differences of these halves at its two ends [2]: $v(1, 3) = [\vec{y}_3 - \vec{y}_1 ; \overleftarrow{y}_4 - \overleftarrow{y}_2]$. Here $\overleftarrow{y}_4$ comes from *through*, the word right after the span, which is why the sentence needs a word there.

**Scoring it.** The MLP turns $v(1, 3)$ into one score per label [2]; the NP entry is s(1, 3, NP).

**Choosing the tree.** A tree's score is the sum of its span scores [1], so every tree containing (1, 3, NP) includes s(1, 3, NP), and a high NP score favours trees where *the flight* is an NP. A modified CKY finds the tree with the highest total [1].

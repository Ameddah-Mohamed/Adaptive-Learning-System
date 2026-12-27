id: team-malak-ext-037
slot: MAL-E37
record_type: extension
task_type: claim_check
chapter: 13
lo_ids: ["13.7"]
topic: Span-based neural constituency parsing
structure: claim_check
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: partly right: span-based parsing drops the hand-written grammar, but it still uses a variant of CKY; the network only scores labelled spans, and the CKY variant combines those scores into the best tree
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch13", "pdf_pages": [52, 53, 57, 58]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: 

=== user ===
A friend says: "Span-based neural parsing gets rid of CKY: the neural network reads the sentence and directly outputs the parse tree." Is that right?

=== assistant ===
Partly right.

**What is right:** span-based parsing does get rid of something from classic CKY parsing: the **hand-written grammar**. Classic CKY can only combine constituents as the grammar's rules allow. The neural parser has no such rules; it relies on learned representations of spans to judge which constituents are likely.

**What is wrong:**

1. **CKY is still there.** The parser uses a modified version of CKY to find the best tree. Like CKY, it combines larger and larger spans bottom-up.
2. **The network doesn't output a tree.** It outputs a score $s(i, j, l)$ for each span (i, j) and each label l: how good that labelled constituent is.
3. **The tree comes from combining the scores.** A tree's score is the sum of the scores of its labelled spans, and the CKY variant searches for the tree with the highest total.

So the work is split: the network scores the pieces, and the CKY-style algorithm assembles them.

A more accurate version: "Span-based neural parsing replaces CKY's hand-written grammar with a neural network that scores every labelled span, and still uses a variant of CKY to find the best-scoring tree."

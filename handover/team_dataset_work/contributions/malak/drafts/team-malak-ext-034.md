id: team-malak-ext-034
slot: MAL-E34
record_type: extension
task_type: concept_explanation
chapter: 13
lo_ids: ["13.7"]
topic: Span-based neural constituency parsing
structure: intuition, then one span of a short sentence scored and a tree score summed
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: a neural classifier gives every span of words a score for each label, a tree's score is the sum of the scores of its labelled spans, and a CKY-like algorithm finds the tree with the highest total, without a hand-written grammar
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch13", "pdf_pages": [52, 53, 55, 57, 58]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: 

=== user ===
What is span-based neural constituency parsing? Please explain simply.

=== assistant ===
**The problem it solves.** CKY finds every possible parse tree of a sentence, but it doesn't tell you which one is correct. Span-based parsing, also called neural CKY, adds that choice.

**The idea in two steps:**

1. A neural classifier gives a **score** to every possible constituent: every span of consecutive words, with every label (NP, VP, …).
2. A modified CKY combines these scores to find the **best-scoring tree**.

**A small example:** *Book the flight.* Positions are counted between the words, so *the flight* is span (1, 3), from the gap after *Book* to the end.

The classifier looks at this span and gives one score per label. With made-up numbers:

| label for *the flight* | score |
|---|---|
| NP | 5.0 |
| VP | 0.5 |
| PP | −1.0 |

So *the flight* looks very much like an NP.

**Scoring a whole tree.** A tree is just a set of labelled spans, and its score is the **sum** of their scores. The parser picks the tree with the highest total, building it bottom-up from small spans to larger ones, like CKY.

**What's different from classic CKY:** there is no hand-written grammar saying which constituents may combine. The network learns from data which spans make good constituents. The word vectors it uses come from a pretrained model like BERT, so each span is judged in the context of the whole sentence.

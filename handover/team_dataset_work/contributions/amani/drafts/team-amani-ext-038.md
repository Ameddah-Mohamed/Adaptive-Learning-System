id: team-amani-ext-038
slot: AMA-E38
record_type: extension
task_type: tutoring_dialogue
chapter: 12
lo_ids: ["12.6"]
topic: Dense retrieval: bi-encoders, rescoring, ANN/efficiency
structure: tutoring_dialogue:wrong_method
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: Bi-encoder: 1,000,000 document encodings once plus 100 query encodings; reranking the top 50 adds 5,000 cross-encoder passes.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch12", "pdf_pages": [32, 33, 34]}]
dialogue.student_state: wrong_method
dialogue.misconception: Believes that a bi-encoder has to encode every document again for every query, as a cross-encoder does, so both cost the same.
dialogue.depends_on_earlier_turn: The tutor's last answer compares the student's 100,000,000 from turn 1 with the corrected count and the reranking cost from turn 3.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student shows work with a wrong idea. Name the idea, ask a question that exposes it, let the student repair the work, then confirm.

=== user ===
dense retrieval on 1,000,000 documents with 100 queries. the bi-encoder has to encode every document for every query, so 100 × 1,000,000 = 100,000,000 encoder passes. same as the cross-encoder, so why do people say the bi-encoder is cheaper?

=== assistant ===
Your count is right for the cross-encoder: it reads the query and the document together, so every pair needs its own pass. The bi-encoder works differently.

Look at its two inputs. When the bi-encoder encodes a document, does the query appear anywhere in that input?

=== user ===
no, the document encoder only sees the document. so its vector is the same for every query and i can compute it once? then it's 1,000,000 + 100

=== assistant ===
Exactly. The document vectors are computed once, offline, and stored in an index. At query time, only the query is encoded; its score with each document is a dot product of two stored vectors, which is far cheaper than an encoder pass.

The slides add a second stage, rescoring: the bi-encoder retrieves candidates quickly, and the expensive cross-encoder re-scores only the best ones. If you re-score the top 50 for each query, how many cross-encoder passes is that?

=== user ===
50 × 100 = 5,000

=== assistant ===
Correct:

- bi-encoder: $1000000 + 100 = 1000100$ encoder passes, of which the million are done once, before any query
- rescoring: $50 \times 100 = 5000$ cross-encoder passes
- cross-encoder alone: $100 \times 1000000 = 100000000$ passes

The trade-off on the slides: the cross-encoder is more accurate, because attention sees the query and the document together, but too expensive for a whole collection. The two-stage system gets most of its accuracy for a tiny share of its cost.

**Result:** about 1,000,100 encoder passes for the bi-encoder, plus 5,000 cross-encoder passes for rescoring, instead of 100,000,000

id: sample-correction_belief
slot: SAMPLE
record_type: correction
task_type: misconception_correction
chapter: 2
lo_ids: ["2.2"]
topic: False positives and false negatives in text matching
structure: acknowledge misconception then counterexample then check question
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: broader matching can improve recall but introduce false positives
provenance.author: lead
provenance.created: 2026-12-25
provenance.method: program_generated
provenance.ai_tool: ChatGPT
provenance.sources: [{"doc":"ch02","pdf_pages":[12,13,14]}]
original.id: v3-sample
original.defects: ["unsupported_statement"]
original.change: Explain the matching trade-off with a new counterexample.
verification.status: draft
verification.author_check:
verification.notes: AI-authored illustrative draft, assembled programmatically. Human author and independent review pending.

=== user ===
I want a catalog search to find standalone occurrences of the word "ink". I replaced an exact-word pattern with a substring search. It finds more results, so surely both precision and recall must improve. Am I right?

=== assistant ===
You are right that a broader search can recover occurrences missed by a restrictive pattern. More matches, however, do not necessarily mean better precision.

Suppose the catalog contains three labels: "ink", "blue ink", and "pink ribbon". The exact-word search correctly returns the first two. A substring search for "ink" also returns the third, even though it does not contain ink as a standalone word.

That extra match is a false positive. Recall stays unchanged in this example because no relevant label was missed originally. Precision decreases because an irrelevant label is now included.

A useful pattern must recover relevant matches while avoiding irrelevant ones.

Check yourself: if a pattern misses "INK" when uppercase matches are required, is that a false positive or a false negative?

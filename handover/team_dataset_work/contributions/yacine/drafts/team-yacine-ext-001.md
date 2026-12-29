id: team-yacine-ext-001
slot: YAC-E01
record_type: extension
task_type: multi_step_exercise
chapter: 11
lo_ids: ["11.2"]
topic: BERT architecture: sizes, WordPiece/subwords, context length
structure: multi_step_exercise
difficulty: beginner
request_style: none
answer_key.type: number
answer_key.value: 4
provenance.author: yacine
provenance.created: 2026-12-25
provenance.method: human_written
provenance.ai_tool: null
provenance.sources: [{"doc": "ch11", "pdf_pages": [9, 10]}]
verification.status: author_checked
verification.author_check: I recomputed every value with a small script and checked the tables line by line.
verification.notes: Every count and table entry was recomputed with a short script before writing; the definitions follow the cited slide pages.

=== user ===
A WordPiece tokeniser works with this vocabulary:

['un', '##accept', '##able', 'play', '##ed', 're']

Apply it to the word `replayed` with the greedy longest-match-first rule (the longest piece in the vocabulary wins; pieces that do not start the word carry the `##` prefix). Then add `[CLS]` at the front and `[SEP]` at the end, and cut the sequence to the model's maximum length of 4 tokens. How many subwords does the word produce before the special tokens are added, how long is the sequence at its longest point, and how many tokens does the final sequence hold?

=== assistant ===
Segment `replayed` from the left, always trying the longest piece first:

- position 0: `replayed` is not in the vocabulary, and neither is any shorter prefix until `re` (length 2) - take `re`.
- position 2: `played` is not in the vocabulary, `play` (length 4) is - take `play`.
- position 6: `ed` is not in the vocabulary (continuation pieces need `##`), `##ed` is - take `##ed`.

The word produces 3 subwords. Adding the special tokens gives `[CLS] re play ##ed [SEP]`, which holds $3 + 2 = 5$ tokens - the longest point of the sequence. The maximum length is 4, so the last token is cut: the final sequence is `[CLS] re play ##ed` and holds 4 tokens. The `[SEP]` is the token that gets cut here, because the cut keeps the first tokens of the sequence.

**Result:** 4


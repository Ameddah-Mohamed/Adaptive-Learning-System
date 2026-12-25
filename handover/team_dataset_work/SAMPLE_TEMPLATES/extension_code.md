id: sample-extension_code
slot: SAMPLE
record_type: extension
task_type: code_implementation
chapter: 12
lo_ids: ["12.4"]
topic: Constructing postings for one term
structure: function and edge-case test
difficulty: beginner
request_style: none
answer_key.type: code
provenance.author: lead
provenance.created: 2026-12-25
provenance.method: program_generated
provenance.ai_tool: ChatGPT
provenance.sources: [{"doc": "ch12", "pdf_pages": [20]}]
verification.status: draft
verification.author_check: 
verification.notes: AI-authored illustrative draft; source page extraction checked by AI, pending lead verification and independent human review.

=== user ===
Implement postings(documents, term), returning a list of zero-based document IDs containing the exact token. Documents are lists of tokens. Include each document ID at most once, and preserve document order.

=== assistant ===
```python
def postings(documents, term):
    return [i for i, tokens in enumerate(documents) if term in tokens]
```

`enumerate` supplies each document's ID and tokens. The membership test checks whether the exact token occurs at least once. Because we iterate over documents, repeated occurrences cannot create duplicate IDs.

Test:

```python
print(postings([["rain", "rain"], ["wind"], ["rain"]], "rain"))
```

Expected output:
```text
[0, 2]
```

=== program ===
def postings(documents, term):
    return [i for i, tokens in enumerate(documents) if term in tokens]

print(postings([["rain", "rain"], ["wind"], ["rain"]], "rain"))

=== expected_stdout ===
[0, 2]


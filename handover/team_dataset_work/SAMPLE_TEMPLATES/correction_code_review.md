id: sample-correction_code_review
slot: SAMPLE
record_type: correction
task_type: code_review
chapter: 12
lo_ids: ["12.2", "12.4"]
topic: Document frequency
structure: verdict with diagnostic test
difficulty: beginner
request_style: none
answer_key.type: code
provenance.author: lead
provenance.created: 2026-12-25
provenance.method: program_generated
provenance.ai_tool: ChatGPT
provenance.sources: [{"doc": "ch12", "pdf_pages": [10, 20]}]
original.id: v3-sample
original.defects: ["verdict_without_diagnosis"]
original.change: Explain the membership operation and distinguish occurrence counts.
verification.status: draft
verification.author_check: 
verification.notes: AI-authored illustrative draft; source page extraction checked by AI, pending lead verification and independent human review. Page 10 (definition of document frequency) and objective 12.2 added by a second AI that opened the slides.

=== user ===
Is this implementation of document frequency correct for a list of token lists? Explain why.

```python
def document_frequency(documents, term):
    return sum(term in doc for doc in documents)

print(document_frequency([["ivy", "ivy"], ["moss"], ["ivy", "moss"]], "ivy"))
```

=== assistant ===
Yes, for the given input format. The important line is `sum(term in doc for doc in documents)`. Membership returns a Boolean for each document, not a count of occurrences.

The first document contains ivy twice but contributes one. The second contributes zero, and the third contributes one. The total document frequency is two, which is what the test prints.

A common bug is to sum `doc.count(term)` instead. That would count occurrences, not documents; here it would return three. The membership check avoids that mistake.

=== program ===
def document_frequency(documents, term):
    return sum(term in doc for doc in documents)

print(document_frequency([["ivy", "ivy"], ["moss"], ["ivy", "moss"]], "ivy"))

=== expected_stdout ===
2


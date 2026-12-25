id: sample-extension_debugging
slot: SAMPLE
record_type: extension
task_type: code_debugging
chapter: 2
lo_ids: ["2.4"]
topic: Distinguishing types from tokens
structure: diagnosis then corrected implementation and regression test
difficulty: beginner
request_style: none
answer_key.type: code
provenance.author: lead
provenance.created: 2026-12-25
provenance.method: program_generated
provenance.ai_tool: ChatGPT
provenance.sources: [{"doc": "ch02", "pdf_pages": [28, 29]}]
verification.status: draft
verification.author_check: 
verification.notes: AI-authored illustrative draft; source page extraction checked by AI, pending lead verification and independent human review.

=== user ===
This function is supposed to count distinct whitespace-separated word types, but its output is wrong. Identify and correct the bug.

```python
def unique_tokens(text):
    return len(text.split())

print(unique_tokens("fog pine fog lake pine"))
```

=== assistant ===
The issue is the return line. Splitting creates a list with one element for each occurrence, so its length counts tokens, including repeats. We want the number of distinct types instead.

```python
def unique_tokens(text):
    return len(set(text.split()))
```

Converting the list to a set collapses repeated words. Run the same test:

```python
print(unique_tokens("fog pine fog lake pine"))
```

The original prints 5, whereas the corrected function prints 3. The repeated fog and pine made the bug visible. Add a test with all identical tokens to catch this error next time.

=== program ===
def unique_tokens(text):
    return len(set(text.split()))

print(unique_tokens("fog pine fog lake pine"))

=== expected_stdout ===
3

=== buggy_program ===
def unique_tokens(text):
    return len(text.split())

print(unique_tokens("fog pine fog lake pine"))


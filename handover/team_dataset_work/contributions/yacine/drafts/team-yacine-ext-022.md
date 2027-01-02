id: team-yacine-ext-022
slot: YAC-E22
record_type: extension
task_type: code_debugging
chapter: 2
lo_ids: ["2.6"]
topic: Byte-pair encoding: token learner and segmenter
structure: code_debugging
difficulty: intermediate
request_style: none
answer_key.type: code
provenance.author: yacine
provenance.created: 2026-12-25
provenance.method: human_written
provenance.ai_tool: null
provenance.sources: [{"doc": "ch02", "pdf_pages": [46, 47, 48]}]
verification.status: author_checked
verification.author_check: I ran the program and its buggy variant locally and wrote down the captured output.
verification.notes: Program and test were executed locally (torch 2.16.0+cpu, numpy 2.1.3); expected_stdout is the captured stdout, and the buggy variant was run to confirm it fails for the stated reason.

=== user ===
This BPE segmenter is supposed to apply the learned merge rules in the order they were learned (most frequent pair first), but its output is wrong. Identify and correct the bug.

```python
MERGES = [("t", "h"), ("th", "e")]

def segment(word):
    symbols = list(word)
    for pair in reversed(MERGES):
        out, i = [], 0
        while i < len(symbols):
            if i + 1 < len(symbols) and (symbols[i], symbols[i + 1]) == pair:
                out.append(symbols[i] + symbols[i + 1]); i += 2
            else:
                out.append(symbols[i]); i += 1
        symbols = out
    return symbols

print(segment("the"), segment("think"))
```

=== assistant ===
The bug is in the loop header `for pair in reversed(MERGES)`: it applies the merge rules in the opposite of their learned order. The rules are a priority list - `("t", "h")` was learned first because it was the most frequent pair - so `th` must exist as a symbol before the rule `("th", "e")` can ever fire. With the reversed order, `the` is segmented as `th` + `e` instead of the single learned token `the`.

Corrected code:

```python
MERGES = [("t", "h"), ("th", "e")]

def segment(word):
    symbols = list(word)
    for pair in MERGES:
        out, i = [], 0
        while i < len(symbols):
            if i + 1 < len(symbols) and (symbols[i], symbols[i + 1]) == pair:
                out.append(symbols[i] + symbols[i + 1]); i += 2
            else:
                out.append(symbols[i]); i += 1
        symbols = out
    return symbols

print(segment("the"), segment("think"))
```

Running it gives the correct segmentation:

```text
['the'] ['th', 'i', 'n', 'k']
```

The student could have noticed the bug by checking the simplest word of the training vocabulary: `the` must come out as one token, because the pair count that induced the merge `("th", "e")` was computed on the merged symbols. Any smoke test against a known segmentation catches this immediately.

=== program ===
MERGES = [("t", "h"), ("th", "e")]

def segment(word):
    symbols = list(word)
    for pair in MERGES:
        out, i = [], 0
        while i < len(symbols):
            if i + 1 < len(symbols) and (symbols[i], symbols[i + 1]) == pair:
                out.append(symbols[i] + symbols[i + 1]); i += 2
            else:
                out.append(symbols[i]); i += 1
        symbols = out
    return symbols

print(segment("the"), segment("think"))

=== expected_stdout ===
['the'] ['th', 'i', 'n', 'k']

=== buggy_program ===
MERGES = [("t", "h"), ("th", "e")]

def segment(word):
    symbols = list(word)
    for pair in reversed(MERGES):
        out, i = [], 0
        while i < len(symbols):
            if i + 1 < len(symbols) and (symbols[i], symbols[i + 1]) == pair:
                out.append(symbols[i] + symbols[i + 1]); i += 2
            else:
                out.append(symbols[i]); i += 1
        symbols = out
    return symbols

print(segment("the"), segment("think"))


id: team-malak-ext-007
slot: MAL-E07
record_type: extension
task_type: concept_explanation
chapter: 2
lo_ids: ["2.3"]
topic: Capture groups, substitutions, lookahead; ELIZA
structure: intuition, then one small substitution example that was run
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: parentheses store what they matched in a numbered register, and \1, \2 reuse it, for example to swap 'Doe, John' into 'John Doe'
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch02", "pdf_pages": [17, 18, 19]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: The Python example was run; the printed line is copied from the output.

=== user ===
What are capture groups in regex? I saw \1 on the slides and got lost.

=== assistant ===
A capture group is a part of the pattern in parentheses. Besides grouping, the parentheses **remember** the text that part matched, in a numbered register: the first group is register 1, the second is register 2, and so on. `\1` means "the text stored in register 1".

A small example: you have names written as *Doe, John* and want *John Doe*.

```python
import re
print(re.sub(r"(\w+), (\w+)", r"\2 \1", "Doe, John"))
```

Step by step:

- `(\w+)` matches *Doe* and stores it in register 1.
- `, ` matches the comma and the space; they are not in parentheses, so they are not stored.
- the second `(\w+)` matches *John* and stores it in register 2.
- the replacement `\2 \1` writes register 2, a space, then register 1.

So it prints `John Doe`.

The slides use the same idea to put angle brackets around numbers: the pattern `([0-9]+)` stores each number, and `<\1>` writes it back between `<` and `>`.

You can also use `\1` inside the pattern itself, to say "the same text again". The slides' example `the (.*)er they (.*), the \1er we \2` matches *the faster they ran, the faster we ran*, but not *the faster they ran, the faster we ate*, because *ate* is not what register 2 stored.

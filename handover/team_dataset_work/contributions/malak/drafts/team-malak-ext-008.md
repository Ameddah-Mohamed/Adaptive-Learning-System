id: team-malak-ext-008
slot: MAL-E08
record_type: extension
task_type: concept_comparison
chapter: 2
lo_ids: ["2.3"]
topic: Capture groups, substitutions, lookahead; ELIZA
structure: capture group compared with lookahead, on the same text
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: both use parentheses, but a capture group consumes and stores the text, while a lookahead only checks what follows and consumes nothing
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch02", "pdf_pages": [18, 21, 22]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: The Python example was run; the printed lists are copied from the output.

=== user ===
What's the difference between a capture group and a lookahead? They both look like stuff in parentheses.

=== assistant ===
They share the parentheses, but they do different jobs.

| | Capture group `( … )` | Lookahead `(?= … )` |
|---|---|---|
| Is the text part of the match? | yes, it is consumed | no, it is only checked |
| Is the text stored? | yes, in a numbered register (`\1`) | no |
| Typical use | reuse a piece of the match | require a context without including it |

The difference shows on the same text, where we want the number before *boxes*:

```python
import re
t = "The 35 boxes and 42 items."
print([m.group() for m in re.finditer(r"(\d+) boxes", t)])
print([m.group() for m in re.finditer(r"\d+(?= boxes)", t)])
```

Step by step:

- The first pattern consumes *35 boxes* and stores *35* in register 1, so its match is the whole *35 boxes*.
- The second matches *35* and then only checks that * boxes* follows; the slides call this zero-width, because the check does not advance the position in the string. So its match is just *35*.
- Both ignore *42*, because *items* follows it, not *boxes*.

So it prints `['35 boxes']` and then `['35']`.

The closest relative is the non-capturing group `(?: … )`: it groups and consumes like a capture group, but stores nothing. And `(?! … )` is the negative lookahead: it succeeds only if the pattern does **not** follow.

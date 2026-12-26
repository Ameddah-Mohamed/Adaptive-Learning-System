id: team-malak-ext-009
slot: MAL-E09
record_type: extension
task_type: concept_explanation
chapter: 2
lo_ids: ["2.3"]
topic: Capture groups, substitutions, lookahead; ELIZA
structure: one ELIZA rule taken apart, with inputs where it fails (run)
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: ELIZA rewrites whole inputs with substitution rules and capture groups; the rules match surface strings, so case, position and spacing make them fail, and they involve no understanding
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch02", "pdf_pages": [23, 24, 25]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: The rule was run with Python re.sub on each input; the table shows the actual outputs.

=== user ===
How exactly do ELIZA's rules work, and where do they break?

=== assistant ===
Each ELIZA rule is a substitution: if the whole input matches a pattern, it is replaced by a reply, and capture groups copy words from the input into the reply. Take the slides' rule:

```
s/.* I'M (depressed|sad) .*/I AM SORRY TO HEAR YOU ARE \1/
```

- `.*` at the start absorbs anything before *I'M*, and `.*` at the end absorbs anything after.
- `(depressed|sad)` is a capture group with a disjunction: it accepts either word and stores it in register 1.
- `\1` copies that word into the reply.

Running it in Python with `re.sub` shows how literal it is:

| Input | Output |
|---|---|
| `WELL, I'M depressed these days` | `I AM SORRY TO HEAR YOU ARE depressed` |
| `I'M depressed these days` | unchanged: no match |
| `WELL, I'M sad` | unchanged: no match |
| `Well, I'm sad these days` | unchanged: no match |

Each failure has a precise cause:

1. **Position:** the pattern needs a space before *I'M*. At the very start of the input there is nothing before it, so the space is missing.
2. **Spacing at the end:** ` .*` needs a space after the captured word. When *sad* ends the input, that space is missing.
3. **Case:** *I'm* is not *I'M* unless you match case-insensitively.
4. **Vocabulary:** *VERY sad* fails because the pattern expects *sad* right after *I'M*.

The deeper limit: ELIZA matches strings, not meanings. It produces convincing replies only when the input happens to fit a rule, and broad keyword rules such as `s/.* always .*/CAN YOU THINK OF A SPECIFIC EXAMPLE?/` give plausible answers to almost any sentence containing the word, without any understanding of it. This is why the slides present ELIZA as a simple application of pattern matching, not as understanding.

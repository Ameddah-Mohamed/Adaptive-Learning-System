id: team-malak-ext-043
slot: MAL-E43
record_type: extension
task_type: tutoring_dialogue
chapter: 2
lo_ids: ["2.1"]
topic: Regular expressions: disjunction, negation, ranges, quantifiers, anchors, Python syntax
structure: tutoring_dialogue:changed_question, dollar prices, then euro prices, then whole-line anchors
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: escape the dollar sign because a bare one is an anchor; keep the digits and the optional two-digit group; use [.,] and a trailing euro sign; anchor with ^ and the end anchor plus re.M for whole lines
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch02", "pdf_pages": [5, 6, 7, 9, 10, 11]}]
dialogue.student_state: changed_question
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Answer 2 keeps the digits and the optional two-digit group of answer 1 and changes only the currency and the separator; answer 3 reuses the euro pattern of answer 2 and the end-of-line meaning of the dollar sign explained in answer 1.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages and reran the examples. 
verification.notes: All programs were run with Python 3; the printed lists are copied from the output.

=== user ===
need a python regex to grab prices like `$5` or `$12.99` from product descriptions. i tried `re.findall("$\d+", text)` and it returns an empty list?? the prices are definitely there

=== assistant ===
In a regex, `$` is not a dollar sign: it is the anchor for the end of the line. Your pattern asks for "end of line, then digits", which never happens. Escape it to mean the character: `\$`. Also use a raw string, `r"..."`, so that Python passes the backslashes to the regex engine unchanged.

Then build the price piece by piece:

```python
import re
text = "Bread costs $5 and cheese $12.99."
pattern = r"\$\d+(\.\d\d)?"
print([m.group() for m in re.finditer(pattern, text)])
```

This prints `['$5', '$12.99']`.

- `\$`: the dollar character.
- `\d+`: one or more digits.
- `(\.\d\d)?`: a literal dot (escaped, since a bare `.` matches any character) and exactly two digits; `?` makes the group optional, so `$5` matches too.

I used `finditer` on purpose: with a group in the pattern, `re.findall` returns only the group, here `['', '.99']`.

=== user ===
ok that works. but i just realised the shop is french 😅 prices are written like `12,99 €` or `5 €`, sometimes `8.50 €`. what do i change

=== assistant ===
Most of the pattern still holds: the amount is still `\d+`, and the cents are still an optional group of exactly two digits. Three things change:

1. The currency comes after the number, sometimes after a space: drop `\$` and add ` ?€` at the end (optional space, then `€`, which needs no backslash).
2. The separator can be a comma or a dot: use the disjunction `[.,]`. Inside `[]` the dot is literal, so no backslash.
3. The cents group becomes `([.,]\d\d)?`.

```python
text = "Pain 5 €, fromage 12,99 € et vin 8.50 €."
pattern = r"\d+([.,]\d\d)? ?€"
print([m.group() for m in re.finditer(pattern, text)])
```

This prints `['5 €', '12,99 €', '8.50 €']`. Only the pattern changed.

=== user ===
nice. last thing, some lines in my file are ONLY a price, like a line that is just `12,99 €`. how do i get only those lines

=== assistant ===
Now the anchors help you, including the `$` that caused the empty list at the start: `^` at the beginning of the pattern means the start of a line, and `$` at the end means its end. Put the euro pattern between them:

```python
lines = "12,99 €\nPrix: 5 €\n8.50 €"
pattern = r"^\d+([.,]\d\d)? ?€$"
print([m.group() for m in re.finditer(pattern, lines, re.M)])
```

This prints `['12,99 €', '8.50 €']`. The line `Prix: 5 €` is skipped because it does not start with a digit.

Keep the `re.M` (multiline) flag. Without it, `^` and `$` match only at the start and end of the whole text, and the call returns `[]`.

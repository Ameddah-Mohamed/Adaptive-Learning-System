id: team-malak-ext-051
slot: MAL-E51
record_type: extension
task_type: tutoring_dialogue
chapter: 6
lo_ids: ["6.4"]
topic: Dot product and cosine similarity
structure: tutoring_dialogue:changed_question, dot product and cosine, then doubled counts, then negative values
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: cosines 0.585 and 0.998; doubling the counts of information doubles every dot product but leaves the cosines unchanged; cosine ranges from 0 to 1 for counts and from -1 to 1 when values can be negative
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch06", "pdf_pages": [47, 48, 49, 50, 51]}]
dialogue.student_state: changed_question
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Answer 2 reuses the vectors of cherry and digital and their lengths from answer 1 and recomputes only what involves information; answer 3 explains the 0-to-1 range of the cosines in answers 1 and 2.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: Arithmetic checked in Python: cosines 0.585 and 0.998 before and after doubling.

=== user ===
Context counts over (pie, data): cherry = (4, 1), digital = (1, 3), information = (2, 5). Which word is more similar to information, using the dot product and then the cosine?

=== assistant ===
**Dot products** (multiply matching dimensions, then add):

- cherry · information: $4 \times 2 = 8$ and $1 \times 5 = 5$, so $8 + 5 = 13$
- digital · information: $1 \times 2 = 2$ and $3 \times 5 = 15$, so $2 + 15 = 17$

**Lengths:**

- $|\text{cherry}| = \sqrt{17} \approx 4.123$, from $16 + 1 = 17$
- $|\text{digital}| = \sqrt{10} \approx 3.162$, from $1 + 9 = 10$
- $|\text{information}| = \sqrt{29} \approx 5.385$, from $4 + 25 = 29$

**Cosines** (dot product divided by the product of the lengths):

- cherry: $4.123 \times 5.385 \approx 22.204$, and $13 / 22.204 \approx 0.585$
- digital: $3.162 \times 5.385 \approx 17.029$, and $17 / 17.029 \approx 0.998$

Both measures say digital is more similar to information, and the cosine of 0.998 means the two vectors point in almost the same direction.

=== user ===
what if information was twice as frequent, so its counts double to (4, 10)? does the answer change?

=== assistant ===
The vectors of cherry and digital stay the same; only information changes, and doubling a vector doubles both its dot products and its length.

**Dot products:** cherry: $4 \times 4 = 16$ and $1 \times 10 = 10$, so $16 + 10 = 26$. digital: $1 \times 4 = 4$ and $3 \times 10 = 30$, so $4 + 30 = 34$. Both doubled.

**Length:** $|\text{information}| = \sqrt{116} \approx 10.770$, double the old 5.385.

**Cosines:** cherry: $4.123 \times 10.770 \approx 44.405$, and $26 / 44.405 \approx 0.585$. digital: $3.162 \times 10.770 \approx 34.055$, and $34 / 34.055 \approx 0.998$. Unchanged.

This is the problem with the raw dot product that the slides point out: it favours long vectors. Cherry's dot product with the doubled information (26) is now larger than digital's was before (17), although nothing about their meanings changed. Frequent words have long vectors, so the dot product overly favours them; the cosine divides by the lengths and removes this effect.

=== user ===
last thing: what if a vector can have negative values, like in word2vec? same range?

=== assistant ===
No. With raw counts, every value is zero or positive, so the angle between two vectors is at most 90 degrees and the cosine stays between 0 and 1, as in our example. Once negative values are allowed, as in dense embeddings, vectors can point in opposite directions, and the cosine can go down to −1. The full range is then from −1 (opposite directions) through 0 (orthogonal) to +1 (same direction).

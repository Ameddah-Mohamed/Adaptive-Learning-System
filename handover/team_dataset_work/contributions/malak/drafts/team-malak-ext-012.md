id: team-malak-ext-012
slot: MAL-E12
record_type: extension
task_type: concept_comparison
chapter: 6
lo_ids: ["6.7"]
topic: Properties: window size, analogies (parallelogram), cultural bias, historical change
structure: analogy by the parallelogram compared with plain cosine similarity
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: similarity asks which words are near one word; the parallelogram method moves by the offset between two words and then looks for the nearest word, and it works reliably only for frequent words, small distances and some relations
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch06", "pdf_pages": [96, 97, 99]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
How is solving an analogy with embeddings different from just finding similar words with cosine?

=== assistant ===
Both end with a nearest-neighbour search, but they ask different questions.

| | Similarity | Analogy (parallelogram method) |
|---|---|---|
| Question | Which words are close to *grape*? | *apple* is to *tree* as *grape* is to what? |
| Input | one word | three words |
| Computation | compare *grape* with every word | build a new point, then compare it with every word |
| Uses | the position of one word | the **offset** between two words |

For *apple : tree :: grape : ?*, the parallelogram method takes the difference *tree* − *apple*, which roughly encodes "the plant this fruit grows on", and adds it to *grape*:

$\vec{\text{grape}} + (\vec{\text{tree}} - \vec{\text{apple}}) \approx \vec{\text{vine}}$

The answer is the word whose vector is closest to that new point, which is where cosine similarity comes back in. The famous examples work the same way: *king* − *man* + *woman* is close to *queen*, and *Paris* − *France* + *Italy* is close to *Rome*. Plain similarity could not do this: the words closest to *grape* are other fruits, not *vine*.

The slides add an important caveat: the parallelogram method seems to work mainly for frequent words, small distances and certain relations, such as countries and capitals or parts of speech, and not for others. Understanding analogy in embeddings is still an open research question.

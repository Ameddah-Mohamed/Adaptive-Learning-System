id: team-malak-ext-011
slot: MAL-E11
record_type: extension
task_type: concept_explanation
chapter: 6
lo_ids: ["6.7"]
topic: Properties: window size, analogies (parallelogram), cultural bias, historical change
structure: intuition, then one word followed across three periods
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: embeddings trained on texts from different decades show meaning change through a word's nearest neighbours, for example awful moving from awe and majestic to horrible and terrible to weird and wonderful
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch06", "pdf_pages": [100]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
I understand that embeddings put similar words close together. Can they show anything else? A simple example please.

=== assistant ===
Yes. Because an embedding is learned from the contexts a word appears in, it records how the word was **used** in the texts it was trained on. If you train one set of embeddings per period, you can watch meanings change.

The slides show this with about 30 million books from Google Books, published between 1850 and 1990. Embeddings were trained separately for different decades, and then the nearest neighbours of a word were compared across decades. Take the word *awful*:

| Period | Nearest neighbours of *awful* |
|---|---|
| 1850s | *solemn*, *majestic*, *awe*, *dread* |
| 1900s | *appalling*, *terrible*, *horrible* |
| 1990s | *weird*, *wonderful*, *awfully* |

In the 1850s, *awful* was used like "full of awe", for something impressive or solemn. By the 1900s, its neighbours are words for something bad. By the 1990s, it sits near *weird* and *awfully*, closer to its casual modern use.

Nobody told the model about these meanings: the change shows up only because the surrounding words changed. The same slides show *broadcast* moving from farming words (*sow*, *seed*, *scatter*) to *newspapers*, *television* and *radio*.

This also explains a less pleasant property, which you will meet next: if texts often place some words near stereotypes, the embeddings learn that too.

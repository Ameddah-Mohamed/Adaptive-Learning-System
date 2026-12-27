id: team-malak-ext-029
slot: MAL-E29
record_type: extension
task_type: concept_explanation
chapter: 12
lo_ids: ["12.4"]
topic: Stop words and the inverted index
structure: intuition, then a three-document index built by hand
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: an inverted index is a dictionary of terms, each pointing to a postings list of the documents that contain it, with counts; stop words are very frequent function words that a stop list can remove to shrink the index, at the cost of phrase searches
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch12", "pdf_pages": [19, 20, 21]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
What are stop words and an inverted index in search engines? I'm new to this.

=== assistant ===
A search engine must quickly find every document that contains the words of a query. Reading all the documents for each query would be far too slow, so it builds an **inverted index** in advance.

**The inverted index** has two parts:

- a **dictionary**: the list of all terms;
- for each term, a **postings list**: the IDs of the documents that contain it, often with the count of the term in each document.

**A small example** with three documents:

- D1: *the cat sat*
- D2: *the dog sat*
- D3: *a cat ran*

| term | postings (document [count]) |
|---|---|
| a | D3 [1] |
| cat | D1 [1], D3 [1] |
| dog | D2 [1] |
| ran | D3 [1] |
| sat | D1 [1], D2 [1] |
| the | D1 [1], D2 [1] |

For the query *cat sat*, the engine just reads two postings lists: *cat* gives D1 and D3, *sat* gives D1 and D2. So the candidates are D1, D2 and D3, and D1 contains both words. No document had to be read.

**Stop words** are very frequent words, often function words like *the*, *a* or *to*. They carry little meaning and rarely help find the right document. A **stop list** removes them, so *a* and *the* would disappear from the table above and the index would shrink.

The downside: phrases made of stop words become impossible to search. A common stop list turns *to be or not to be* into just *not*. That's one reason modern search engines rarely use stop lists.

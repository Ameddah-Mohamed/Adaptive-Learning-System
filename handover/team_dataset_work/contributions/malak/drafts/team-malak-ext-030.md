id: team-malak-ext-030
slot: MAL-E30
record_type: extension
task_type: grounded_answer
chapter: 12
lo_ids: ["12.4"]
topic: Stop words and the inverted index
structure: two numbered passages, then an answer that cites them
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: with a stop list the query to be or not to be is reduced to not, so the engine only looks up the postings of not and cannot find the phrase; the index itself still works; modern systems rarely use stop lists because IDF weighting already handles frequent words
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch12", "pdf_pages": [19, 20, 21]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
### Course material (numbered):
[1] Stop words are high-frequency terms, often function words such as the, a and to. They carry little meaning, may not help retrieval, and removing them with a stop list shrinks the inverted index. The downside is that phrases containing stop words become hard to search: a common stop list reduces "to be or not to be" to "not". Modern IR systems rarely use stop lists, partly because of improved efficiency and partly because IDF weighting already does much of their job.
[2] The inverted index makes it efficient to find all documents that contain a query term. It has a dictionary of terms, each pointing to a postings list: the IDs of the documents containing the term, possibly with the term's count in each document or even its exact positions. Given the terms of a query, the system can quickly get all candidate documents together with what it needs to compute tf-idf scores.

### Student question:
My search engine removes stop words. A user searches for the famous line "to be or not to be". What happens? Does the inverted index still work?

=== assistant ===
**What happens to the query.** A common stop list removes *to*, *be* and *or*, leaving just *not* [1].

**Does the index still work?** Yes, mechanically. The engine looks up *not* in the dictionary and reads its postings list, which gives every document containing *not* [2]. But that is a huge number of documents with nothing to do with the line the user wanted. The problem is not the index; it's that the stop words were never put into it, so there are no postings to find them with.

**What [2] adds.** Postings can store the exact positions of a term in each document [2], which is the kind of information a phrase search would need. But it only helps for terms that are in the index, so it can't recover the removed words. The passages don't describe how phrase search is done; this is just what they allow us to conclude.

**What modern systems do.** They rarely use stop lists [1]. Frequent words get a low weight through IDF anyway [1], so keeping them costs little in ranking, and queries like this one stay searchable.

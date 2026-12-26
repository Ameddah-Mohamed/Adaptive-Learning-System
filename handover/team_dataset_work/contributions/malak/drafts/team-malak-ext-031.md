id: team-malak-ext-031
slot: MAL-E31
record_type: extension
task_type: concept_explanation
chapter: 12
lo_ids: ["12.4"]
topic: Stop words and the inverted index
structure: precise terms, then why stop lists fell out of use, with the IDF argument
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: the inverted index is a dictionary pointing to postings lists that store document IDs, term counts and possibly positions, giving candidates and tf-idf information without scanning documents; stop lists shrink it but break phrase queries, and IDF already gives a term found in every document a weight of 0
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch12", "pdf_pages": [10, 12, 19, 20, 21]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: The slide 21 index prints 'sorry' for the term 'sorrow' of document 2 (slide 12); this row does not use that entry.

=== user ===
I know the basics of stop words and the inverted index. What are the precise terms, and what are the limits of each?

=== assistant ===
**Precise terms.**

- **Dictionary:** the list of terms, built for fast access. Each term points to its postings list, and can store its document frequency $df_t$.
- **Postings list:** the document IDs containing the term, possibly with the term frequency in each document and the exact positions of the term.
- **Stop list:** a list of high-frequency terms, often function words like *the*, *a* and *to*, removed before indexing.

In the slides' example, the entry *sweet {3} → 1 [2] → 2 [1] → 3 [1]* means: *sweet* is in 3 documents; twice in document 1 and once in documents 2 and 3.

**What the index gives.** For a query, the system reads only the postings lists of the query terms. This gives the candidate documents and the counts needed for tf-idf, without scanning the collection. A document that shares no term with the query is never even scored.

**Limits of stop lists.**

1. **Phrase queries break.** A common stop list turns *to be or not to be* into *not*.
2. **They are mostly redundant with IDF.** With $IDF_t = \log_{10}(N / df_t)$, a term found in all N documents gets $\log_{10}(N/N) = \log_{10}(1) = 0$, so it adds nothing to a tf-idf score. In the slides' example, *sweet* appears in 3 of the 4 documents and gets only $\log_{10}(4/3) \approx 0.125$, while *love* gets $\log_{10}(4/2) \approx 0.301$.
3. **Efficiency is less of a concern.** Shrinking the index was the main gain, and modern systems are efficient enough to keep these words.

So modern IR systems rarely use stop lists, although removing stop words is still occasionally useful in some NLP tasks.

**Limits of the unigram inverted index.** For finding Wikipedia pages that match a question, Chen et al. (2017) found that indexing bigrams works better than unigrams, and used efficient hashing instead of an inverted index.

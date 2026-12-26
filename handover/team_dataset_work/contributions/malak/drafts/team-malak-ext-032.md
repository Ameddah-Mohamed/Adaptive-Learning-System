id: team-malak-ext-032
slot: MAL-E32
record_type: extension
task_type: claim_check
chapter: 12
lo_ids: ["12.4"]
topic: Stop words and the inverted index
structure: claim_check
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: partly right: stop words carry little meaning and removing them shrinks the index, but the index works fine with them, removing them breaks phrase searches, and modern systems rarely use stop lists because IDF already gives frequent words low weights
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch12", "pdf_pages": [10, 19, 20]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: 

=== user ===
A classmate says: "Stop words should always be removed, because they carry no meaning and the inverted index can't work properly with them." Is that right?

=== assistant ===
Partly right.

**What is right:**

- Stop words are high-frequency words, often function words like *the*, *a* and *to*, and they carry little meaning.
- They often don't help find the right documents.
- Removing them does shrink the inverted index.

**What is wrong:**

1. **"Always" is too strong.** Removing them makes phrases made of stop words hard to search. A common stop list reduces *to be or not to be* to *not*, so the user's query is lost.
2. **The index works fine with them.** An inverted index is just a dictionary of terms pointing to postings lists. *the* can have a postings list like any other term; it is simply a long one. Removing stop words is about saving space, not about making the index work.
3. **Modern systems rarely do it.** Partly because they are efficient enough, and partly because IDF weighting already does the job: a word that appears in almost every document gets an IDF close to 0, so it barely affects the ranking.

A more accurate version: "Stop words carry little meaning and removing them shrinks the index, but it breaks phrase searches, so modern search engines usually keep them and let IDF give them a low weight."

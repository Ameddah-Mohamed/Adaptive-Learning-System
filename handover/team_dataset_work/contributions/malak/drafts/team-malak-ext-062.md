id: team-malak-ext-062
slot: MAL-E62
record_type: extension
task_type: tutoring_dialogue
chapter: 12
lo_ids: ["12.4"]
topic: Stop words and the inverted index
structure: tutoring_dialogue:follow_up, the slides' index, then a query looked up in it, then the effect of a stop list
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: each term points to the documents that contain it, with counts; for sweet love the postings of the two terms give candidates 1, 2 and 3, with the counts needed for tf-idf, and document 4 is never scored; removing how and is shrinks the index but loses those words for any query
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch12", "pdf_pages": [12, 19, 20, 21]}]
dialogue.student_state: follow_up
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Turn 2 asks how the index entries explained in answer 1 serve a query; turn 3 removes two terms from the same index, and answer 3 checks the effect on the query of answer 2.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: The slide 21 index prints 'sorry' for the term 'sorrow' of document 2 (slide 12); this row writes 'sorrow'.

=== user ===
the slides show an index like "sweet {3} → 1 [2] → 2 [1] → 3 [1]". what does that line mean?

=== assistant ===
It is one entry of an inverted index, for the four documents of the slides' example:

- Doc 1: *sweet sweet nurse love*
- Doc 2: *sweet sorrow*
- Doc 3: *how sweet is love*
- Doc 4: *nurse*

Reading the line:

- **sweet** is the term, from the **dictionary**.
- **{3}** is its document frequency: *sweet* appears in 3 documents.
- **1 [2] → 2 [1] → 3 [1]** is its **postings list**: it appears twice in Doc 1 and once each in Docs 2 and 3.

Every term of the collection has a line like this. For example, *love {2} → 1 [1] → 3 [1]*.

=== user ===
ok so how is that used for the query "sweet love"?

=== assistant ===
The engine reads only the two lines for the query terms:

- *sweet* gives Docs 1, 2 and 3;
- *love* gives Docs 1 and 3.

So the candidates are Docs 1, 2 and 3. Doc 4 contains neither word, so it is never looked at.

The same lines also give what's needed for tf-idf: the counts in brackets give the term frequencies, and the numbers in braces give the document frequencies for IDF. The candidates are then ranked by cosine. In the slides, Doc 1 scores 0.747 and Doc 2 only 0.0779, since Doc 2 has *sweet* but not *love*.

=== user ===
and if "how" and "is" were stop words?

=== assistant ===
Then they would be removed before indexing, so their two lines, *how {1}* and *is {1}*, would disappear from the dictionary. The index gets smaller, which is the point of a stop list.

For our query *sweet love* nothing changes: it doesn't use those words. But a user who searched for *how is love* would only have *love* left in the query, just as a stop list turns *to be or not to be* into *not*. That loss is why modern search engines rarely use stop lists.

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
answer_key.value: each term points to the documents that contain it, with counts; for sweet love the postings give candidates 1, 2 and 3 and document 4 is never scored; making how and is stop words keeps the postings and candidates but turns Doc 3 into sweet love: its cosine rises from about 0.357 to 1 and it overtakes Doc 1 (0.747)
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch12", "pdf_pages": [12, 19, 20, 21]}]
dialogue.student_state: follow_up
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Turn 2 asks how the index entries explained in answer 1 serve a query; turn 3 removes two terms, and answer 3 recomputes Doc 3's score for the query of answer 2 and compares it with Doc 1's 0.747 from answer 2.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: Checked in Python with tf = 1 + log10(count) and idf = log10(4/df): Doc 1 0.747 and Doc 2 0.0779 reproduce the slide; Doc 3 0.3575 before and 1 after removing how and is. The slide 21 index prints 'sorry' for 'sorrow'.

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

=== user ===
ok so how is that used for the query "sweet love"?

=== assistant ===
The engine reads only the two lines for the query terms:

- *sweet* gives Docs 1, 2 and 3;
- *love* gives Docs 1 and 3.

So the candidates are Docs 1, 2 and 3. Doc 4 contains neither word, so it is never looked at.

The bracketed counts give the term frequencies and the braced numbers the document frequencies for tf-idf; the candidates are then ranked by cosine. In the slides, Doc 1 scores 0.747 and Doc 2 only 0.0779, since Doc 2 has *sweet* but not *love*.

=== user ===
and if "how" and "is" were stop words?

=== assistant ===
Then they are removed before indexing, from the documents as well as from queries. Their lines *how {1}* and *is {1}* disappear, so the index gets smaller.

For *sweet love*, the postings and the candidates stay the same: Docs 1, 2 and 3. But a score can change, because a document changes: Doc 3, *how sweet is love*, becomes *sweet love*.

The weights are tf × idf, with tf = 1 for one occurrence and idf = log10(4 / df). So q = (sweet, love) ≈ (0.125, 0.301), from log10(4/3) and log10(2).

**Doc 3 before:** (sweet, love, how, is) ≈ (0.125, 0.301, 0.602, 0.602), since *how* and *is* have df = 1 and log10(4) ≈ 0.602.

- dot product: $0.125 \times 0.125 \approx 0.0156$ and $0.301 \times 0.301 \approx 0.0906$, so $0.0156 + 0.0906 = 0.1062$
- $|q| = \sqrt{0.1062} \approx 0.3259$
- $|\text{Doc 3}|$: $0.602^2 \approx 0.3625$ twice gives 0.725, and $\sqrt{0.1062 + 0.725} = \sqrt{0.8312} \approx 0.9117$
- cosine: $0.3259 \times 0.9117 \approx 0.2971$, and $0.1062 / 0.2971 \approx 0.357$

**Doc 3 after:** (0.125, 0.301), exactly the query vector, so its cosine is 1.

So the ranking changes: Doc 3 jumps from about 0.357 to 1 and overtakes Doc 1 (0.747), which keeps its score. A stop list shrinks the index, but it also changes document vectors.

id: team-amani-ext-025
slot: AMA-E25
record_type: extension
task_type: tutoring_dialogue
chapter: 6
lo_ids: ["6.5"]
topic: TF-IDF (and PPMI summary); document vectors
structure: tutoring_dialogue:stuck
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: tf-idf(battle, d1) = 1 × 0.602 ≈ 0.602; tf-idf(good, d1) = 0.602 × 0 = 0 because good is in every document.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch06", "pdf_pages": [55, 56, 58, 60, 61]}]
dialogue.student_state: stuck
dialogue.misconception: 
dialogue.depends_on_earlier_turn: The tutor builds on the tf values the student computed in turn 2 and the idf of battle from turn 3.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student does not know how to start or go on. Give hints that become stronger; the result comes only in the last answer.

=== user ===
4 documents. in document 1, "battle" appears 9 times and "good" 3 times. "battle" is only in document 1, "good" is in all 4. i need tf-idf for both words in document 1 and i'm stuck

=== assistant ===
tf-idf is a product of two parts: $tf_{t,d}$, how often the word is in this document, and $idf_t$, how rare the word is across documents.

The slides squash the raw count with a log: $tf_{t,d} = \log_{10}(count(t, d) + 1)$. Start there: what is the tf of each word in document 1?

=== user ===
battle: log10(9 + 1) = log10(10) = 1. good: log10(3 + 1) = log10(4) = 0.602

=== assistant ===
Both right. Now the second part: $idf_t = \log_{10}\frac{N}{df_t}$, where $N$ is the number of documents and $df_t$ the number of documents that contain the word. What are $N$ and $df$ for each word, and what does that give?

=== user ===
N = 4. battle: df = 1, idf = log10(4) = 0.602. good: df = 4 so log10(4/4) = log10(1) = 0. so good gets 0?

=== assistant ===
Yes. Multiply tf by idf:

- battle: $1 \times 0.602 \approx 0.602$
- good: $0.602 \times 0 = 0$

*good* appears in every document, so it tells nothing about which document you are looking at, and idf removes it completely, even though it occurs 3 times here. *battle* occurs in only one document, so it gets a high weight. That is the purpose of tf-idf: words that are frequent in a document but rare in the collection describe that document best.

**Result:** in document 1, tf-idf(battle) $\approx 0.602$ and tf-idf(good) $= 0$

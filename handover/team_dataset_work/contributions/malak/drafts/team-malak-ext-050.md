id: team-malak-ext-050
slot: MAL-E50
record_type: extension
task_type: tutoring_dialogue
chapter: 6
lo_ids: ["6.2"]
topic: Distributional hypothesis; words as vectors
structure: tutoring_dialogue:follow_up, the ongchoi example, then turning contexts into a vector, then why vectors help
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: a word's meaning is defined by the words around it; counting or predicting neighbours turns this into a vector; similar words get similar vectors, so a classifier can generalize to unseen words
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch06", "pdf_pages": [25, 26, 28, 31, 33, 34]}]
dialogue.student_state: follow_up
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Turn 2 asks how the contexts of the ongchoi example in answer 1 become a vector; answer 3 relies on answer 2's point that similar contexts give close vectors.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
what is the "distributional hypothesis"? the slides had some ongchoi example

=== assistant ===
It is the idea that a word's meaning can be defined by the words around it. If two words appear in almost the same contexts, they mean similar things.

The ongchoi example shows it in action. Suppose you have never seen the word, but you read *ongchoi is delicious sautéed with garlic*, *ongchoi is superb over rice* and *ongchoi leaves with salty sauces*. You also know sentences like *spinach sautéed with garlic over rice* and *chard stems and leaves are delicious*. From the shared neighbours (*sautéed*, *garlic*, *leaves*, *delicious*), you can conclude that ongchoi is a leafy green like spinach or chard. And it is: it is also called water spinach.

=== user ===
ok but how does that turn into a vector?

=== assistant ===
You describe each word by its neighbours, as numbers. The simplest way is counting: one dimension per context word, holding how often it appears near your word. Ongchoi and spinach would both get high counts for *garlic*, *leaves* and *sautéed*, so their vectors point in similar directions. This kind of vector is long and sparse: mostly zeros. TF-IDF is a weighted version of it.

The other way is to learn short, dense vectors, as word2vec does: it trains a classifier to predict whether a word is likely to appear near another, and the learned weights become the vector. Either way, words with similar contexts end up close together in the vector space.

=== user ===
why is that better than just using the word itself though?

=== assistant ===
Because of generalization. Take sentiment analysis. If a feature is the word itself, say "the previous word was *terrible*", it only fires for that exact word. If the test set contains *horrible* instead, the feature is useless.

With vectors, the feature is the vector of the previous word. *Horrible* appears in contexts similar to *terrible*, so its vector is close, for the reason we just saw: similar neighbours, similar vector. The classifier can then handle a word it never saw in training, as long as it has seen similar ones.

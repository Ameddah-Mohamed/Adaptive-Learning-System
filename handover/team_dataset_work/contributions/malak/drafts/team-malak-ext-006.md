id: team-malak-ext-006
slot: MAL-E06
record_type: extension
task_type: grounded_answer
chapter: 1
lo_ids: ["1.5"]
topic: Data growth and multilinguality (Arabic) as motivation
structure: two numbered passages, then an answer that cites them and says what they leave open
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: a huge, growing and multilingual body of text, Arabic being the sixth language on the internet with about 274 million users, and machine translation into Arabic that was poor in 2005; the passages give no accuracy figure
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch01", "pdf_pages": [7, 10, 15, 16, 26, 27, 28]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: Partial-answer case: the passages give no accuracy figure, and the answer says so (2 of the 2 partial rows required among the 8 rows from course material).

=== user ===
### Course material (numbered):
[1] The amount of text available electronically is enormous and still growing. Global data creation was projected to reach about 180 zettabytes in 2025, and about 5.44 billion people were using the internet in the first half of 2024. NLP aims to build tools that understand and generate language, so that people can find answers, get help in conversation, summarize and translate this material.
[2] This digital universe is multilingual. Among the ten most used languages on the internet in 2023, standard Arabic is sixth, with about 274 million users. Machine translation into Arabic illustrates the difficulty: a 2005 system produced awkward, word-by-word choices, for example rendering "click" as طقطقة (a crackling sound), while Google Translate in 2017 and 2024 used the expected verb انقر and produced far more natural text.

### Student question:
Based on these passages, why is NLP for Arabic worth the effort, and what accuracy, in percent, does machine translation into Arabic reach today?

=== assistant ===
The passages support the first part of your question, but not the second.

**Why it is worth the effort.** There is far more text than anyone can read, and it keeps growing [1]. That text is not only in English: Arabic is the sixth language on the internet, with about 274 million users [2]. Tools that answer questions, summarize or translate therefore have to work in Arabic too if they are to serve those users [1][2]. The translation example also shows that this does not come for free: a 2005 system translated "click" with a word for a crackling sound, and only later systems chose the right verb [2].

**Accuracy today.** The passages compare outputs from 2005, 2017 and 2024 and show clear progress [2], but they give no accuracy figure or percentage. To answer that part, you would need a source that reports evaluation results.

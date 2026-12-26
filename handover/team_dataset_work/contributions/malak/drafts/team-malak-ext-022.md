id: team-malak-ext-022
slot: MAL-E22
record_type: extension
task_type: grounded_answer
chapter: 10
lo_ids: ["10.4"]
topic: Pretraining data: web corpora, The Pile, quality/safety filtering, scraping problems
structure: two numbered passages, then an answer that cites them
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: filtering removes duplicates, private information, adult content and low-quality text, which usually improves the model; but quality and safety are subjective, toxicity filters can wrongly flag dialects such as African American English, and models trained on toxicity-filtered text fail to detect toxicity
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [37, 39]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
### Course material (numbered):
[1] LLMs are mainly trained on web text, such as Common Crawl, which holds billions of automatically crawled pages. Filtered versions exist: C4 contains 156 billion tokens of English, deduplicated, with non-natural language such as code removed, and with sentences containing words from an offensive-word blocklist removed.
[2] Pretraining data is filtered for quality and safety. Quality filters are classifiers that give each document a score, and quality filtering usually improves the model, although quality is subjective. Personal identifiable information and adult content are removed, and deduplication is done on URLs, documents and even lines. Safety is subjective too: toxicity detection has mixed results, it can wrongly flag text written in dialects such as African American English, and models trained on toxicity-filtered text fail to detect toxicity.

### Student question:
Why do we filter web data before training an LLM? Isn't removing all toxic text always a good thing?

=== assistant ===
**Why filter.** Raw web text contains much that we don't want the model to learn from:

- **Duplicates** are removed at the level of URLs, documents and even lines [2], as in C4 [1].
- **Personal identifiable information and adult content** are removed [2].
- **Low-quality text** is scored by quality classifiers [2], and non-natural text such as code was removed from C4 [1].

Quality filtering usually improves the language model [2].

**Is removing toxic text always good?** No, according to [2], for three reasons:

1. **What counts as "safe" is subjective** [2]. A blocklist of offensive words, as in C4 [1], decides automatically what is removed.
2. **Toxicity detectors make mistakes** [2]. They can flag dialects such as African American English, removing legitimate text from some groups of speakers.
3. **The model loses examples of toxicity** [2]. Models trained on toxicity-filtered text fail to detect toxicity, because they have seen too little of it to recognise it.

So filtering is a trade-off, and [2] does not say how to balance it.

id: team-malak-ext-023
slot: MAL-E23
record_type: extension
task_type: concept_explanation
chapter: 10
lo_ids: ["10.4"]
topic: Pretraining data: web corpora, The Pile, quality/safety filtering, scraping problems
structure: precise terms, then the limits of filtering and of scraping
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: the corpora are Common Crawl, filtered versions such as C4, and curated mixes such as The Pile and Dolma; filtering uses quality classifiers, PII and adult-content removal and deduplication, but quality and safety are subjective; scraping raises open copyright questions, consent and privacy
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [37, 38, 39, 40]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: 

=== user ===
I know LLMs are trained on web data. What are the precise terms, and what are the limits and open problems of this data?

=== assistant ===
**Precise terms.**

- **Common Crawl:** snapshots of the web produced by a non-profit, with billions of automatically crawled pages.
- **C4 (Colossal Clean Crawled Corpus):** a filtered version of Common Crawl, about 156 billion tokens of English, deduplicated, with code and sentences containing blocklisted offensive words removed.
- **The Pile:** an English pretraining corpus of about 825 GiB that mixes web text (Pile-CC, OpenWebText2, Wikipedia, StackExchange) with academic text, books, code and dialogue.
- **Dolma:** a larger open English corpus, built with public tools, of about three trillion tokens.
- **Quality filter:** a classifier that gives each document a score.
- **Deduplication:** removing repeats at the level of URLs, documents or single lines.

**Limits of filtering.**

1. **Quality is subjective.** A classifier encodes someone's idea of good text, even though quality filtering usually improves performance.
2. **Safety is subjective too.** Toxicity detection has mixed results: it can wrongly flag dialects such as African American English, and models trained on toxicity-filtered text fail to detect toxicity.
3. **Filters are imperfect.** Sites with lots of private data are usually filtered out, but web pages can still contain private details such as IP addresses and phone numbers.

**Open problems of scraping.**

- **Copyright.** Much of the text, including fiction and non-fiction books, is copyrighted. Whether US fair use, which allows transformative uses, covers training is not settled, especially when the model generates text that competes with the text it was trained on.
- **Consent.** Website owners can indicate that they don't want their site crawled, and more of them have done so recently, which shrinks the available data.
- **Privacy**, as in point 3.

**Consequence:** the content of the training data shapes the model, so these choices affect its quality, its biases and the legal risks of using it.

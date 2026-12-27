id: team-malak-ext-021
slot: MAL-E21
record_type: extension
task_type: concept_explanation
chapter: 10
lo_ids: ["10.4"]
topic: Pretraining data: web corpora, The Pile, quality/safety filtering, scraping problems
structure: intuition, then three crawled pages followed through the filters
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: LLMs are mainly trained on text scraped from the web, such as Common Crawl and filtered versions like C4, plus curated sources; the text is deduplicated and filtered for quality, private information and unwanted content before training
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [37, 38, 39, 40]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
What kind of text are large language models trained on? I'm new to this.

=== assistant ===
Mostly **text scraped from the web**, plus some more carefully chosen sources.

- **Web text.** Projects like Common Crawl automatically download billions of web pages. Cleaned-up versions exist, such as C4 (Colossal Clean Crawled Corpus): about 156 billion tokens of filtered English.
- **Curated collections.** Corpora like **The Pile** mix web text with academic papers (PubMed Central, ArXiv), books, code (GitHub), Wikipedia and dialogue such as subtitles. **Dolma** is a larger open corpus of about three trillion tokens.

**The text is cleaned before training.** A small example: suppose the crawler collects three pages.

1. A news article about a football match.
2. An exact copy of that article on another site.
3. A page listing people's names and phone numbers.

Page 1 is ordinary, useful text, so it is likely to be kept, unless a quality classifier scores it low. Page 2 is removed by **deduplication**, which is done at several levels: URLs, whole documents, even single lines. Page 3 is the kind of page that filters try to remove, because it contains **personal identifiable information (PII)**.

Filters also remove adult content and, in C4, non-natural text like code and sentences with words from a blocklist of offensive words.

**Why it matters:** the model learns from whatever is left. Filtering usually improves the model, but deciding what counts as "good quality" or "safe" text is subjective, and scraping raises questions of copyright, consent and privacy.

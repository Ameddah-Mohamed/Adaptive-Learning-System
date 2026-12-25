"""Chapter 12 (Question answering, information retrieval and RAG) concept examples."""

CHAPTER = 12
PREFIX = "CONCEPT-QA"
SOURCE = "Chapter 12_Question Answering, Information Retrieval and RAG (slides)"

TRAIN = [
("e", "Question answering systems", "qa/qa-systems", "2",
 "What are question answering systems and what kind of questions do they usually focus on?",
 r"""**Question answering systems (QAS)** are designed to **fill human information needs**: a user asks a question in natural language and the system returns an answer, not just a list of documents.

**Link with search engines:** most information is stored as text (web pages, books, emails), so QA is closely related to the task behind search engines: finding the text that contains the answer.

**Factoid questions:** QA systems often focus on questions that can be answered with **simple facts** expressed in short or medium-length texts. They typically start with *what*, *where*, *when*, *who*:
- *What time does the Bardo Museum open?*
- *Where does the energy in a nuclear explosion come from?*
- *When did Algeria get its independence?*

The answer is usually a short span: a time, a place, a date, a name.

**Modern approaches:**
1. **Prompt an LLM** with the question and take its generated continuation as the answer.
2. **Retrieval-augmented generation (RAG):** first retrieve relevant documents with **information retrieval**, then have an LLM generate an answer from them. This is now the most common approach."""),

("e", "Answering questions by prompting an LLM", "qa/prompting-llm", "3",
 "How can a pretrained LLM answer a factoid question directly, and what assumption does this rely on?",
 r"""**Method:** give a causal language model (usually one finetuned on question/answer data) a prompt containing the question, such as

> Q: Where is the Louvre Museum located? A:

and let it do **conditional generation** from this prefix. The generated continuation (*Paris, France*) is taken as the answer.

Formally, the model computes

$$p(x_1, \dots, x_n) = \prod_{i=1}^{n} p(x_i \mid [Q{:}]; q; [A{:}]; x_{<i})$$

**The assumption:** during pretraining, the LLM has **read a great many facts**, presumably including the location of the Louvre, and has **encoded this information in its parameters**. Answering is then a matter of recalling it.

**When it works:** popular, stable facts that appear many times in web text.

**When it fails:**
- rare facts or specialised domains (the model may **hallucinate** a plausible answer),
- **recent** events that happened after the model's training data was collected,
- **proprietary** data (company documents, personal emails, medical records) that the model never saw,
- the model cannot show **evidence** for its answer.

These problems are why retrieval-augmented generation is usually preferred."""),

("e", "Hallucination and calibration in QA", "qa/calibration", "4",
 "What does it mean for a QA system to be calibrated, and why does it matter for LLMs?",
 r"""**Hallucination:** when asked questions, LLMs can **make up answers that sound reasonable**. The problem is serious in specialised areas: Dahl et al. (2024) found that LLMs asked about the **legal domain** (e.g. particular legal cases) hallucinated **69% to 88%** of the time.

**Why it's hard to detect:** it is not always possible to tell when an LLM is hallucinating, partly because LLMs are **not well calibrated**.

**Calibration:** in a **calibrated** system, the **confidence** of the system in its answer is **highly correlated with the probability that the answer is correct**.
- If it says it is 90% confident, it should be right about 90% of the time.
- If it says it is 50% confident, it should be right about half the time.

**Why it matters:** if a calibrated system is wrong, its confidence will at least be low, so it can **hedge** its answer ("I'm not sure, but...") or the application can refuse or ask for verification. A poorly calibrated LLM states false answers with the same fluent confidence as true ones, so users can't tell them apart.

**Mitigation:** grounding answers in retrieved documents (RAG), so the user can check the source."""),

("e", "Why RAG is needed", "qa/why-rag", "5-6, 40",
 "Why is retrieval-augmented generation the most common way to do question answering with LLMs?",
 r"""Simple prompting of an LLM is useful for many factoid questions but is **not a complete solution** for QA:

1. **Hallucination:** the model can invent plausible but false answers.
2. **No evidence:** it cannot show the user the **text supporting** its answer.
3. **Proprietary data:** it cannot answer questions about data it never saw: personal emails, medical records, internal company documents.
4. **Rapidly changing information:** a static LLM has no information from **after its training data**, e.g. about an event last week.

**RAG** addresses these by first using **information retrieval** to find documents likely to contain the answer, then having an LLM **generate an answer conditioned on them**.

**Benefits:**
- The answer is **grounded in facts** from a curated collection.
- The system can give the answer **together with the passage or document** it came from, which helps users trust it, or spot when it's wrong.
- Retrieval works on **any data we choose**, including private legal or medical data.
- Updating knowledge only requires updating the document collection, not retraining the model.

Our course tutor works this way: it retrieves from the course slides before answering."""),

("e", "Basic information retrieval terminology", "qa/ir-terminology", "7",
 "In information retrieval, what are a document, a collection, a term and a query?",
 r"""**Information retrieval (IR):** the field covering the retrieval of all forms of media based on **user information needs**. The resulting system is often called a **search engine**.

**Ad hoc retrieval:** the setting studied here. A user poses a **query** to the system, which returns an **ordered (ranked) set of documents** from some collection.

**Key terms:**
- **Document:** any unit of text the system indexes and retrieves: a web page, a scientific paper, a news article, or a **shorter passage** such as a paragraph.
- **Collection:** the set of documents used to satisfy user requests.
- **Term:** a word in the collection; it may also include **phrases**.
- **Query:** the user's information need, expressed as a set of terms.

**Example:** for a course assistant,
- documents = paragraphs of lecture slides,
- collection = all slides of the course,
- query = "how does beam search work",
- terms = *beam*, *search*, *work*...

The system's job is to **rank** the documents of the collection by how relevant they are to the query."""),

("e", "The vector space model for IR", "qa/vector-space-model", "8-9",
 "What is the basic architecture of an ad hoc retrieval engine using the vector space model?",
 r"""**The vector space model:**
1. **Queries and documents are mapped to vectors** based on unigram word counts: one dimension per vocabulary term.
2. Documents are **ranked** by the **cosine similarity** between their vector and the query vector.

This is a **bag-of-words** model (as in Chapter 4): words are considered independently of their positions, so "dog bites man" and "man bites dog" get the same vector.

**Processing steps:**
- **Offline (indexing):** process the document collection, compute the term weights and build an **inverted index**.
- **Online (query time):** process the query the same way, look up the documents sharing its terms, score them by cosine, and return the ranked list.

**Term weighting:** in IR, **raw word counts are not used**. Each word in each document gets a **term weight**. Two schemes are common:
- **tf-idf**, as seen earlier,
- **BM25**, a slightly more powerful variant.

Raw counts would let frequent but uninformative words (*the*, *of*) dominate the similarity, and would let a word repeated many times count too much."""),

("e", "tf-idf weighting in IR", "qa/tfidf-weighting", "10",
 "How are tf and idf defined for information retrieval, and what is the intuition behind each?",
 r"""**Term frequency (tf):** the **log** of the count is used rather than the raw count:

$$tf_{t,d} = \begin{cases} 1 + \log_{10} \text{count}(t,d) & \text{if count}(t,d) > 0 \\ 0 & \text{otherwise} \end{cases}$$

*Intuition:* a word appearing 100 times in a document doesn't make that word 100 times more likely to be relevant to the document's meaning. With the log, 1 occurrence gives 1, 10 give 2, 100 give 3.

**Document frequency:** $df_t$ is the number of documents term $t$ occurs in. **Inverse document frequency**, with $N$ documents in the collection:

$$idf_t = \log_{10}\frac{N}{df_t}$$

*Intuition:* terms that occur in **only a few documents** are useful for **discriminating** those documents from the rest; terms that occur **across the whole collection** aren't helpful. A term in every document gets $idf = \log 1 = 0$.

**tf-idf weight** of term $t$ in document $d$:

$$\text{tf-idf}(t,d) = tf_{t,d} \times idf_t$$

High when a term is frequent in this document but rare in the collection: exactly the terms that characterise the document."""),

("e", "Document scoring with cosine", "qa/cosine-scoring", "11",
 "How is a document scored against a query with tf-idf vectors?",
 r"""Given a query $q$ and a document $d$, both represented as tf-idf vectors, the score is their **cosine**:

$$\text{score}(q,d) = \cos(\mathbf{q},\mathbf{d}) = \frac{\mathbf{q}\cdot\mathbf{d}}{|\mathbf{q}||\mathbf{d}|}$$

**As a dot product of unit vectors:**

$$\text{score}(q,d) = \frac{\mathbf{q}}{|\mathbf{q}|}\cdot\frac{\mathbf{d}}{|\mathbf{d}|}$$

**Spelled out:** only terms that appear in the query matter (other query components are 0):

$$\text{score}(q,d) = \sum_{t\in q} \frac{\text{tf-idf}(t,q)}{\sqrt{\sum_{q_i\in q}\text{tf-idf}^2(q_i,q)}} \cdot \frac{\text{tf-idf}(t,d)}{\sqrt{\sum_{d_i\in d}\text{tf-idf}^2(d_i,d)}}$$

**Why normalise by length:** without dividing by $|\mathbf{d}|$, long documents, which contain more words and larger counts, would get high dot products just because they are long. The cosine measures the **direction** of the vectors: how similar the **distribution** of terms is, regardless of document length.

The documents are then **sorted by score** and returned as a ranked list."""),

("e", "tf-idf cosine worked example", "qa/tfidf-example", "12",
 "Walk through the slides' tf-idf example with the query 'sweet love'.",
 r"""**Collection** (lowercased, no punctuation), $N = 4$:
- Doc 1: *sweet sweet nurse love*
- Doc 2: *sweet sorrow*
- Doc 3: *how sweet is love*
- Doc 4: *nurse*

**idf:** *sweet* is in 3 docs: $\log_{10}(4/3) = 0.125$. *love*, *nurse*: 2 docs: $0.301$. *sorrow*, *how*, *is*: 1 doc: $0.602$.

**Query** *sweet love*: tf = 1 each, weights $0.125$ and $0.301$, length $\sqrt{0.125^2+0.301^2} = 0.326$. Normalised: *sweet* 0.383, *love* 0.924.

**Doc 1:** *sweet* count 2: $tf = 1 + \log_{10}2 = 1.301$, weight $0.163$. *nurse*, *love*: $0.301$ each. Length $\sqrt{0.163^2 + 0.301^2 + 0.301^2} = 0.456$. Normalised: *sweet* 0.357, *nurse* 0.661, *love* 0.661.

Score $= 0.383\times0.357 + 0.924\times0.661 = 0.137 + 0.610 = 0.747$.

**Doc 2:** *sweet* 0.125, *sorrow* 0.602; length 0.615. Normalised *sweet* 0.203.

Score $= 0.383 \times 0.203 = 0.078$ (*love* is absent).

**Ranking:** Doc 1 (0.747) far above Doc 2 (0.078). Matching the rarer, more informative term *love* matters much more than matching *sweet*, which appears almost everywhere."""),

("e", "Variants of tf-idf scoring", "qa/tfidf-variants", "13",
 "What simplifications of the tf-idf cosine score are used in practice?",
 r"""In practice there are **many variants and approximations** of the full tf-idf cosine score.

**Dropping the idf of the document:** in the full formula, the idf of each term is counted twice: once in the query weight and once in the document weight. A common variant **keeps it only once**, e.g. uses raw $tf_{t,d}$ on the document side:

$$\text{score}(q,d) = \sum_{t\in q} \frac{tf_{t,q}\cdot idf_t}{\sqrt{\sum_{q_i \in q}(tf\cdot idf)^2(q_i,q)}} \cdot \frac{tf_{t,d}}{|d|}$$

This **sometimes results in better performance**.

**Dropping the query normalisation:** the query length $|\mathbf{q}|$ is the same for every document, so dividing by it **doesn't change the ranking**. It can be left out.

**Simple query weighting:** since most queries are short and terms appear once, the query tf is often just 1.

**Why variants are fine:** ranking only needs the **order** of documents to be right, not exact cosine values. Any simplification that preserves a good order, and is cheaper to compute, is useful.

**BM25** is the best-known and most widely used improvement on these schemes."""),

("e", "BM25", "qa/bm25", "14",
 "What is BM25 and how does its formula improve on tf-idf?",
 r"""**BM25** ("Best Matching 25") ranks documents by their relevance to a query. It extends tf-idf with two ideas:
1. **Term frequency saturation:** extra occurrences of a term should have **diminishing returns**.
2. **Document length normalisation:** longer documents shouldn't win just by containing more words.

$$\text{score}(d,q) = \sum_{t \in q} idf(t) \cdot \frac{tf_{t,d}\,(k+1)}{tf_{t,d} + k\left(1 - b + b\,\frac{|d|}{avgDL}\right)}$$

- $|d|$: length of document $d$ (number of terms),
- $avgDL$: average document length in the collection,
- $k$: controls TF saturation,
- $b$: controls length normalisation.

**Why non-linear:** the tf term rises quickly at first, then flattens towards a ceiling of $k + 1$. A document mentioning *transformer* 30 times is not 30 times more relevant than one mentioning it once.

**Length:** the denominator grows when $|d| > avgDL$, so a long document needs more occurrences to reach the same score.

**Typical values:** $k \in [1.2, 2]$ and $b = 0.75$ (Manning et al., 2008).

BM25 is still a strong baseline for keyword search and is often the first stage of modern retrieval pipelines."""),

("e", "The k parameter in BM25", "qa/bm25-k", "15, 17-18",
 "What does the parameter k control in BM25?",
 r"""$k$ controls the **saturation of term frequency**: how much additional occurrences of a term add to the score. Consider the tf part (with $b = 0$):

$$f(tf) = \frac{tf\,(k+1)}{tf + k}$$

which grows from 1 (at $tf = 1$) towards a **ceiling of $k + 1$**.

| $tf$ | $k = 1$ | $k = 2$ |
|---|---|---|
| 1 | 1.00 | 1.00 |
| 2 | 1.33 | 1.50 |
| 10 | 1.82 | 2.50 |
| 100 | 1.98 | 2.94 |

**So:**
- **Small $k$:** the curve **saturates quickly**: after the first one or two occurrences, more occurrences add almost nothing. At $k = 0$, only presence or absence counts.
- **Large $k$:** saturation is **slower**, so repeated occurrences keep adding to the score; as $k \to \infty$ it approaches raw term frequency.

**Note:** slides 15, 17 and 18 state the opposite (that a low $k$ makes TF more influential). The formula and the table show that a **larger** $k$ gives TF **more** influence; a smaller $k$ dampens it.

**Purpose:** $k$ moderates the effect of TF, avoiding an excessively high TF leading to an over-inflated score. Typical values: $k \in [1.2, 2]$."""),

("e", "The b parameter in BM25", "qa/bm25-b", "16-18",
 "How does BM25 handle document length, and what happens when b is set to 0 or 1?",
 r"""$b$ controls **document length normalisation**, which moderates the **length bias** in IR: longer documents contain more terms and so have **more opportunities to match** query terms.

In the denominator, $k$ is multiplied by

$$1 - b + b\,\frac{|d|}{avgDL}$$

**$b = 1$: full length normalisation.**
- The factor is $|d|/avgDL$.
- A document **longer than average** has a larger denominator and gets a **lower score** for the same number of matches; a shorter document gets a higher one.

**$b = 0$: no length normalisation.**
- The factor is 1 for every document.
- All documents are treated equally regardless of length, closer to classic tf-based scoring.

**In between** ($b = 0.75$ is the usual value): partial normalisation.

**Example from the slides:**
- Doc A: "Information retrieval is important"
- Doc B: "Information retrieval is important for efficient data retrieval"

Both contain *information* once. Doc B is twice as long, so with $b$ close to 1, **Doc A ranks higher**: it matches the query term without the penalty of extra length.

(The slides count these documents as 3 and 6 terms; they actually have 4 and 8 words, still a 1:2 ratio.)"""),

("c", "tf-idf vs BM25", "qa/tfidf-vs-bm25", "10, 14-17",
 "Compare tf-idf scoring and BM25 for ranking documents.",
 r"""Both weight terms by **how often they occur in the document** and **how rare they are in the collection**. They differ in how they treat repeated terms and long documents.

**tf-idf with cosine**
- tf: $1 + \log_{10}\text{count}$: grows without limit, slowly.
- Length: handled by **cosine normalisation** (dividing by the vector length).
- No parameters to tune.

**BM25**
- tf: $\frac{tf(k+1)}{tf + k(\dots)}$: **saturates** towards $k + 1$; repeated terms have diminishing returns.
- Length: explicit **normalisation by $|d|/avgDL$**, with strength set by $b$.
- Two parameters: $k$ (saturation) and $b$ (length normalisation).

| | tf-idf | BM25 |
|---|---|---|
| TF effect | logarithmic, unbounded | saturating, bounded by $k+1$ |
| Length handling | cosine normalisation | $b$ and average length |
| Tunable | no | $k \approx 1.2$-$2$, $b \approx 0.75$ |
| Typical quality | good | usually better |

**With $b = 0$**, BM25 does no length normalisation, more like basic tf weighting.

**Shared limitation:** both are **sparse, exact-match** methods: a document using *car* doesn't match a query about *automobile*. Dense retrieval addresses that."""),

("e", "Stop words in IR", "qa/stop-words", "19",
 "Should stop words be removed in information retrieval?",
 r"""**Stop words:** high-frequency terms, often function words like *the*, *a*, *to*, *of*.

**Arguments for removing them (with a stop list):**
- they carry **little semantic weight**,
- they **may not help** with retrieval,
- removing them **shrinks the inverted index**: their postings lists are the longest of all, since they appear in almost every document.

**Downside:** it becomes difficult to search for **phrases** containing stop words. A common stop list would reduce *to be or not to be* to just *not*! Titles and names like *The Who* or *Let It Be* also suffer.

**Modern practice:** stop lists are **much less common** in IR today:
- **efficiency** has improved, so the index size matters less,
- much of their function is **already handled by idf**: a word that appears in nearly every document gets $idf \approx 0$, so it contributes almost nothing to the score anyway.

Stop-word removal is still **occasionally useful** in various NLP tasks, e.g. for keyword extraction or topic models."""),

("e", "The inverted index", "qa/inverted-index", "20-21",
 "What is an inverted index and why is it used in search engines?",
 r"""**The basic search problem:** find all documents $d \in C$ that contain a term $q \in Q$. Scanning every document for every query would be far too slow.

**The inverted index** solves this. It has two parts:
1. **Dictionary:** a list of terms, designed for fast access (e.g. hashing or sorted arrays), each pointing to its postings list. It can also store the **document frequency** $df$.
2. **Postings lists:** for each term, the list of **document IDs** containing it, possibly with the **term frequency** in each document, or even the **exact positions** of the term.

**Example** (Docs 1-4 of the "sweet love" example):

```
love   {2} -> 1 [1] -> 3 [1]
nurse  {2} -> 1 [1] -> 4 [1]
sweet  {3} -> 1 [2] -> 2 [1] -> 3 [1]
```

`{3}` is the df, `1 [2]` means "document 1, count 2".

**Using it:** for the query *sweet love*, fetch the postings of *sweet* and *love*: the candidates are Docs 1, 2, 3, and the stored counts and dfs give everything needed to compute tf-idf scores. Doc 4 is never even looked at.

**Variation:** for finding Wikipedia pages for QA, Chen et al. (2017) found that indexing **bigrams** works better than unigrams."""),

("e", "Precision and recall for IR", "qa/ir-precision-recall", "22-23",
 "How are precision and recall defined for an IR system, and why aren't they enough for ranked results?",
 r"""**Assumption:** each returned document is either **relevant** or **not relevant**.

Let
- $T$: the documents returned by the system,
- $R$: the subset of $T$ that is relevant,
- $U$: all documents in the collection relevant to the request.

$$\text{Precision} = \frac{|R|}{|T|} \qquad \text{Recall} = \frac{|R|}{|U|}$$

- **Precision:** the fraction of returned documents that are relevant.
- **Recall:** the fraction of all relevant documents that were returned.

**Why this is not enough:** these measures ignore **order**. Two systems that return the same 10 documents, one with the relevant documents at ranks 1-3 and one with them at ranks 8-10, get identical precision and recall. But users look mostly at the top results, so the first system is clearly better.

**What we need:** metrics that **prefer systems ranking relevant documents higher**. The approach is to compute precision and recall **at each rank** as we go down the list, then summarise them with:
- **precision-recall curves** (with interpolated precision),
- **mean average precision (MAP)**,
- and, for QA, **mean reciprocal rank (MRR)**."""),

("e", "Rank-specific precision and recall", "qa/rank-precision-recall", "24-25",
 "How are precision and recall computed at each rank of a ranked list?",
 r"""Go down the ranked list and, at each rank $r$, compute precision and recall over the **top $r$ documents**.

**Example from the slides:** a query with **9 relevant documents** in the collection.

| Rank | Judgement | Precision | Recall |
|---|---|---|---|
| 1 | R | 1/1 = 1.0 | 1/9 = .11 |
| 2 | N | 1/2 = .50 | .11 |
| 3 | R | 2/3 = .66 | 2/9 = .22 |
| 4 | N | 2/4 = .50 | .22 |
| 5 | R | 3/5 = .60 | .33 |
| 6 | R | 4/6 = .66 | .44 |
| ... | | | |
| 25 | R | 9/25 = .36 | 1.0 |

**Patterns:**
- **Recall is non-decreasing:** it increases when a relevant document is found and stays the same otherwise.
- **Precision jumps up and down:** it increases when a relevant document is found and decreases otherwise.

**Visualisation:** plot precision against recall to get a **precision-recall curve** for the query. Because precision is not monotonic, the raw curve has a saw-tooth shape, which is why **interpolated precision** is used to compare systems."""),

("e", "Interpolated precision", "qa/interpolated-precision", "26-28",
 "What is interpolated precision and the 11-point precision-recall curve?",
 r"""**The problem:** raw precision is **not monotonic** in recall. As more items are retrieved, it dips and rises sharply, which makes curves hard to compare and average across queries.

**Interpolated precision** at recall level $r$: the **maximum precision achieved at any recall level greater than or equal to $r$**:

$$\text{IntPrecision}(r) = \max_{i \ge r} \text{Precision}(i)$$

*Intuition:* if going further down the list gives a better precision at a higher recall, a user willing to look that far would get at least that precision.

**11-point curve:** compute interpolated precision at **11 fixed recall levels**, 0.0, 0.1, ..., 1.0. Since the data rarely has points at exactly these levels, the interpolation rule provides the values.

**Slides' example** (9 relevant documents):

| Recall | 0 | .1 | .2 | .3 | .4 | .5 | .6 | .7 | .8 | .9 | 1.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| IntPrec | 1.0 | 1.0 | .66 | .66 | .66 | .63 | .55 | .47 | .44 | .36 | .36 |

**Benefits:** a smooth, non-increasing curve; values at the same recall levels can be **averaged over queries**; a system isn't penalised for sharp, temporary drops in precision."""),

("e", "Comparing systems with precision-recall curves", "qa/compare-pr-curves", "29",
 "How are precision-recall curves used to compare two retrieval systems?",
 r"""Given interpolated precision-recall curves (averaged over a set of queries) for two systems:

**Dominance:** a curve that is **higher in precision at all recall values** is preferred: that system is better whatever the user's needs.

**Shape gives insight into behaviour:**
- A system with **higher precision towards the left** (low recall) returns very relevant documents at the top of the list but finds fewer relevant documents overall: it **favours precision**. Good for web search, where users read only the first results.
- A system that is **higher at high recall levels** (to the right) keeps finding relevant documents deep in the list: it is **geared towards recall**. Good for legal discovery, patent search, or systematic literature reviews, where missing a relevant document is costly.

**When curves cross:** neither system is better overall; the choice depends on the application's needs. A single-number summary like **MAP** helps when one value is needed, but it hides this trade-off.

**Interpolation matters:** the curves are compared after interpolation, which removes the saw-tooth pattern of raw precision and makes the averaged curves smooth and comparable."""),

("e", "Mean average precision", "qa/map", "30-31",
 "How is mean average precision (MAP) computed?",
 r"""**MAP** gives a **single number** to compare ranked retrieval systems.

**Average precision (AP) for one query:** go down the ranked list and note the precision **only at the ranks where a relevant document appears**. Average these values:

$$AP = \frac{1}{|R_r|}\sum_{d \in R_r} \text{Precision}_r(d)$$

where $R_r$ is the set of relevant documents at or above a cutoff rank $r$, and $\text{Precision}_r(d)$ is the precision at the rank where $d$ was found.

**MAP:** average AP over all queries $Q$:

$$MAP = \frac{1}{|Q|}\sum_{q \in Q} AP(q)$$

(The slide writes $AP(Q)$ inside the sum; it should be the AP of each query $q$.)

**Slides' example:** relevant documents at ranks 1, 3, 5, 6, 8, 11, 15, 18, 25 with precisions 1.0, .66, .60, .66, .63, .55, .47, .44, .36. Their sum is 5.37, and $5.37 / 9 \approx 0.6$.

**Properties:**
- Rewards systems that put relevant documents **near the top**: each relevant document contributes the precision at its rank.
- Relevant documents that are never retrieved contribute nothing, so if AP is divided by all relevant documents, recall is penalised too."""),

("e", "Vocabulary mismatch and dense retrieval", "qa/dense-retrieval", "32",
 "What is the vocabulary mismatch problem and how does dense retrieval address it?",
 r"""**The flaw of tf-idf and BM25:** they work **only if there is exact overlap of words** between the query and the document.

**Vocabulary mismatch:** the user has to guess exactly which words are used in the answer. A query *"How do I fix a flat tyre?"* won't match a document about *"repairing a punctured wheel"*, even though it is exactly what the user wants. Synonyms, paraphrases and different word forms are all missed.

**Solution:** represent queries and documents with **dense embeddings** instead of **sparse word-count vectors**. Dense vectors can capture **synonymy** and meaning: similar meanings end up close in the vector space even with no words in common.

**Implementation:** with encoders like **BERT**. The most powerful approach:
- give **both** $q$ and $d$ to a **single encoder**, so self-attention sees all the tokens of both,
- it builds a representation sensitive to the meaning of both,
- a linear layer $U$ on the [CLS] output predicts a relevance score:

$$\mathbf{z} = \text{BERT}(q; [SEP]; d)_{[CLS]}, \qquad \text{score}(q,d) = \text{softmax}(U(\mathbf{z}))$$

It is accurate but expensive; the **bi-encoder** is the practical alternative for searching large collections."""),

("c", "Sparse vs dense retrieval", "qa/sparse-vs-dense", "8-17, 32-37",
 "Compare sparse retrieval (tf-idf, BM25) and dense retrieval (BERT embeddings).",
 r"""**Sparse retrieval** (tf-idf, BM25)
- Vectors have one dimension per vocabulary term; almost all entries are 0.
- Match by **exact word overlap**, weighted by tf and idf.
- Stored in an **inverted index**: very fast, scales to billions of documents.
- No training needed; interpretable (you can see which words matched).
- Fails on **vocabulary mismatch**: synonyms and paraphrases.

**Dense retrieval** (BERT-based encoders)
- Vectors are short (e.g. 768 dimensions), all entries non-zero.
- Match by **meaning**: similarity of embeddings (dot product or a classifier).
- Needs a trained encoder, ideally fine-tuned on relevant / non-relevant pairs.
- Handles **synonymy and paraphrase**.
- Needs vector search (nearest neighbours) and GPU compute for encoding; can miss rare exact terms like names, codes or numbers.

| | Sparse | Dense |
|---|---|---|
| Representation | word counts / weights | embeddings |
| Matching | exact terms | semantic |
| Speed / cost | cheap | more expensive |
| Training | none | needed |
| Weak spot | synonyms | rare exact terms |

**In practice:** systems often **combine** them: BM25 as a fast first stage, dense or cross-encoder re-ranking, or hybrid scores that mix both."""),

("e", "Cross-encoder (joint encoding) retrieval", "qa/cross-encoder", "32-33, 36",
 "How does a single-encoder (cross-encoder) retrieval model score a query and a document, and why is it expensive?",
 r"""**Architecture (Fig. a in the slides):** concatenate the query and the document and pass them **together** through **one** BERT encoder:

$$\mathbf{z} = \text{BERT}(q; [SEP]; d)_{[CLS]}$$

A linear layer $U$ on top of the [CLS] output, fine-tuned for relevance, gives the score $\text{softmax}(U(\mathbf{z}))$.

**Why it's accurate:** self-attention sees **all tokens of both $q$ and $d$** at once, so every query word can interact with every document word in every layer. The representation is sensitive to the meaning of both, e.g. whether the document actually answers the question.

**Why it's expensive:** the document's representation **depends on the query**. So nothing can be computed in advance: for **every new query**, **every document in the collection** must be passed through BERT together with that query. For a million documents, that is a million forward passes per query, which is impractical.

**Constraints:** $q$ and $d$ must fit in the 512-token window, e.g. by truncating the query to 64 tokens and the document as needed.

**How it's used in practice:** only for **rescoring** a small set of top candidates found by a cheaper method (BM25 or a bi-encoder)."""),

("e", "Bi-encoder retrieval", "qa/bi-encoder", "33, 36-37",
 "How does a bi-encoder work for dense retrieval?",
 r"""**Architecture (Fig. b in the slides):** use **two separate encoders**, one for queries and one for documents, e.g. $\text{BERT}_Q$ and $\text{BERT}_D$. Each text is represented by its [CLS] output vector:

$$\mathbf{z}_q = \text{BERT}_Q(q)_{[CLS]}, \qquad \mathbf{z}_d = \text{BERT}_D(d)_{[CLS]}$$

and the relevance score is their **dot product**:

$$\text{score}(q,d) = \mathbf{z}_q \cdot \mathbf{z}_d$$

**Why it's efficient:**
1. **Offline:** encode every document in the collection **once**, and store all the document vectors.
2. **At query time:** encode **only the query** (one forward pass), then compute dot products with the precomputed document vectors. Fast nearest-neighbour search makes this scale to millions of passages.

**Its limitation:** it is **less accurate** than a joint (cross) encoder. The query and document are encoded **independently**, so the relevance decision can't use the fine-grained interactions between the tokens of $q$ and the tokens of $d$: everything must be squeezed into one vector per text.

**Training:** the encoders are fine-tuned so that relevant query-passage pairs have high dot products and non-relevant pairs low ones."""),

("c", "Cross-encoder vs bi-encoder", "qa/cross-vs-bi-encoder", "33, 36-37",
 "What are the trade-offs between a cross-encoder and a bi-encoder for retrieval?",
 r"""**Cross-encoder (single joint encoder)**
- Input: `[CLS] q [SEP] d`, through one BERT.
- Score: linear layer on [CLS].
- Every query token attends to every document token: **most accurate**.
- Document representation depends on the query: **nothing can be precomputed**. Each query needs one forward pass **per document**.

**Bi-encoder (two separate encoders)**
- Input: $q$ and $d$ encoded separately, each to one [CLS] vector.
- Score: dot product $\mathbf{z}_q \cdot \mathbf{z}_d$.
- No interaction between query and document tokens: **less accurate**.
- Document vectors computed **once in advance**; each query needs **one** forward pass plus fast dot products.

| | Cross-encoder | Bi-encoder |
|---|---|---|
| Accuracy | higher | lower |
| Cost per query | $N$ BERT passes | 1 BERT pass + $N$ dot products |
| Precomputation | impossible | all documents |
| Suitable for | re-ranking top candidates | first-stage search |

**Combining them:** use the bi-encoder (or BM25) to retrieve the top $N$ candidates quickly, then use the cross-encoder to **re-rank** only those $N$. There are also many intermediate architectures between the two extremes."""),

("e", "Two-stage retrieval with rescoring", "qa/rescoring", "34, 37",
 "What is rescoring (re-ranking) in a retrieval system?",
 r"""**Rescoring** is a step that happens **after an initial retrieval**.

**Two-stage pipeline:**
1. **First stage (cheap, high recall):** use a less expensive method, such as **BM25** or a **bi-encoder** with dot products, to retrieve a set of candidate documents likely to be relevant: say the top 100 out of millions.
2. **Second stage (expensive, high precision):** use a more expensive and accurate method, typically **joint encoding with a single encoder** (cross-encoder), to **re-evaluate** the relevance of only these candidates, and re-order them.

**Why:** joint encoding is too expensive to apply to every document of a large collection, but it is feasible on a small set. The cheap stage narrows the search; the expensive stage gets the order right.

**Cost example:** with 1,000,000 documents, scoring all of them with a cross-encoder would take 1,000,000 BERT passes per query. With BM25 → top 100 → cross-encoder, it takes 100.

**Trade-off:** the final result can't include a relevant document that the **first stage missed**, so the first stage must have good recall.

RAG systems often use exactly this: retrieve, then re-rank, then pass the best passages to the LLM."""),

("e", "Retrieving passages instead of documents", "qa/passage-chunking", "35",
 "Why do retrieval systems split documents into passages, and how are they fit into BERT?",
 r"""**Usually the retrieval step is not done on entire documents.** Instead:
- documents are **broken up into smaller passages**, for example **non-overlapping fixed-length chunks of about 100 tokens**,
- the retriever **encodes and retrieves these passages** rather than whole documents.

**Why passages:**
- **Model limits:** a BERT encoder only accepts **512 tokens**; most documents are longer.
- **Precision:** a single vector for a 30-page document blurs many topics together; a 100-token passage is about one thing, so its embedding matches specific questions better.
- **Use downstream:** the reader (an LLM in RAG) needs the **relevant part**, not a whole book; short passages fit in its prompt.

**Fitting into BERT for joint scoring:** the query and the passage must fit together with [CLS] and [SEP] into 512 tokens, e.g. by **truncating the query to 64 tokens** and truncating the passage if necessary.

**Fine-tuning:** BERT with its linear scoring layer $U$ is fine-tuned for relevance on a dataset of **relevant and non-relevant passages** for queries.

Chunk size is a design choice: too small loses context, too large blurs the meaning."""),

("e", "Retrieval-augmented generation", "qa/rag", "38",
 "What is retrieval-augmented generation (RAG)?",
 r"""**RAG** is the dominant paradigm for question answering. To answer a user's question:
1. **Retrieve:** find supportive text segments from the web or another large collection of documents.
2. **Generate:** produce an answer **based on these documents**.

**Components:**
- the **retriever**: an IR system (BM25, dense bi-encoder, possibly with re-ranking) that returns the most relevant passages for the question,
- the **reader**: a large pretrained language model that is given the retrieved passages and the question **in its prompt**, and **autoregressively generates** the answer token by token.

**Example prompt:**

```
[retrieved passage 1]
[retrieved passage 2]
...
Based on these texts, answer this question:
Q: Who wrote the book "The Origin of Species"? A:
```

**Why it helps:** the answer is grounded in actual text, which reduces hallucination; the passages can be shown to the user as **evidence**; and the knowledge can come from **private or recent** data the LLM never saw.

**Requirement:** RAG is only as good as its **retriever**: if the right passage isn't retrieved, the LLM has to fall back on its own (possibly wrong) knowledge."""),

("e", "The RAG probability model", "qa/rag-formula", "39, 41",
 "How is retrieval-augmented generation expressed formally, compared with simple conditional generation?",
 r"""**Autoregressive LM:** the probability of a string from the previous tokens:

$$p(x_1, \dots, x_n) = \prod_{i=1}^{n} p(x_i \mid x_{<i})$$

**Simple conditional generation for QA:** add a prefix with `Q:`, the query $q$ and `A:`, all concatenated, and generate the answer conditioned on it:

$$p(x_1, \dots, x_n) = \prod_{i=1}^{n} p(x_i \mid [Q{:}]; q; [A{:}]; x_{<i})$$

**RAG:** also condition on the **retrieved passages** $R(q)$ and an instruction **prompt** (like "Based on these texts, answer this question:"):

$$p(x_1, \dots, x_n) = \prod_{i=1}^{n} p(x_i \mid R(q); \text{prompt}; [Q{:}]; q; [A{:}]; x_{<i})$$

(The slide writes $R(Q)$ for the passages retrieved for the question.)

**What changes:** the generation model is **the same** LLM; only the **prefix** is longer. Each answer token can attend, through self-attention, to the retrieved evidence as well as to the question and the tokens generated so far.

So in RAG, "adding knowledge" means **putting it in the context**, not changing the model's parameters."""),

("e", "Multi-hop retrieval", "qa/multi-hop", "41",
 "What are multi-hop retrieval architectures for RAG?",
 r"""**The problem:** some complex questions can't be answered from a single retrieved passage, because the answer requires **chaining several facts**.

**Example:** *"In which country was the author of 'The Origin of Species' born?"*
- Hop 1: retrieve a passage saying the book was written by **Charles Darwin**.
- Hop 2: retrieve a passage about **Darwin's birthplace**: Shrewsbury, **England**.

A single query mentioning only the book title may never retrieve the passage about Darwin's birth, since that passage doesn't mention the book.

**Multi-hop architecture:**
1. Use the query to **retrieve** documents.
2. **Append** the retrieved documents (or information from them) to the **original query**.
3. Use this expanded query for a **second stage of retrieval**.
4. Repeat if needed, then generate the answer from all the evidence collected.

**Related techniques:** **two-stage retrieval with re-ranking** improves the quality of each hop; modern agent-style systems let the LLM itself write the follow-up queries.

**Trade-off:** each hop adds latency and cost, and an error in an early hop (a wrong first passage) propagates to later ones."""),

("c", "Exact match vs token F1 for QA evaluation", "qa/em-vs-f1", "42",
 "When is exact match used to evaluate QA, and when is token F1 used instead?",
 r"""The choice depends on the **type of question** and answer.

**Exact match (EM)**
- The **percentage of predicted answers that match the gold answer exactly**.
- Used for **multiple-choice questions** (like MMLU), where the answer is one of a fixed set of options (A, B, C, D): it's either right or wrong.
- Strict: for free-text answers, "Darwin" vs "Charles Darwin" counts as wrong.

**Token F1**
- Used for questions with **free-text answers**, like Natural Questions.
- Treat the prediction and the gold answer as **bags of tokens**, compute precision (fraction of predicted tokens in the gold) and recall (fraction of gold tokens predicted), and their F1 for each question. Then **average over all questions**.
- Gives **partial credit** for partial overlap.

| | Exact match | Token F1 |
|---|---|---|
| Credit | all or nothing | partial |
| Best for | multiple choice, short fixed answers | free-text spans |
| Penalises | any difference | missing / extra tokens proportionally |

**Third common technique:** **mean reciprocal rank (MRR)**, used when the system returns a **ranked list** of answers.

In practice, answers are usually normalised before comparison (lowercase, strip punctuation and articles)."""),

("e", "The MMLU benchmark", "qa/mmlu", "42-43",
 "What is MMLU and how are QA systems evaluated on it?",
 r"""**MMLU** (Massive Multitask Language Understanding) is a benchmark of **multiple-choice questions** covering many subjects: college computer science and physics, international law, prehistory, medicine, mathematics, and more.

**Format:** each question has **four options** (A-D) and one correct answer.

**Examples from the slides:**
- *College computer science:* Which set of Boolean operators is NOT complete? (A) AND, NOT (B) NOT, OR (C) AND, OR (D) NAND. Answer: **(C)**, since neither AND nor OR can produce negation.
- *College physics:* The Sun's energy comes from thermonuclear reactions whose energy is $c^2$ times the mass difference between... Answer: **(B) four hydrogen atoms and one helium atom**.
- *Prehistory:* Unlike most early civilisations, Minoan culture shows little evidence of... Answer: **(B) warfare**.

**Evaluation:** **exact match**: the percentage of questions where the model picks the correct option.

**Why it's useful:** it tests broad **world knowledge and reasoning** across dozens of domains with a simple, unambiguous metric. It is widely used to compare LLMs.

**Caveat:** because it is so popular, some of its questions may have leaked into pretraining data, which can inflate scores."""),

("e", "Mean reciprocal rank", "qa/mrr", "44-45",
 "What is mean reciprocal rank (MRR) and when is it used?",
 r"""**When:** some QA systems return a **short ranked list of answers** (or passages) for each question. MRR compares this list against the human-labelled correct answer.

**Reciprocal rank (RR) of a question:** $\frac{1}{\text{rank}}$ of the **first correct answer** in the list:
- correct answer first: $1$,
- first correct answer at rank 2: $\frac{1}{2}$,
- at rank 4 (first three wrong): $\frac{1}{4}$,
- no correct answer returned: $0$.

**MRR:** the average over the test set $Q$:

$$MRR = \frac{1}{|Q|}\sum_{i=1}^{|Q|} \frac{1}{\text{rank}_i}$$

In some versions, questions with a score of zero are ignored (then $Q$ is the set of questions with a non-zero score).

**Note:** slide 44's example says that with the first correct answer at rank 4, the reciprocal rank is ½. By the definition it is $\frac{1}{4}$.

**Properties:**
- Only the **first** correct answer counts; later ones are ignored.
- Strongly rewards getting a correct answer **at the very top**: moving it from rank 2 to rank 1 adds 0.5, from rank 10 to 9 only about 0.01.
- Values lie between 0 and 1; higher is better."""),

("c", "Precision-recall curves vs MAP", "qa/pr-curve-vs-map", "25-31",
 "When should I compare retrieval systems with precision-recall curves, and when with MAP?",
 r"""**Interpolated precision-recall curves**
- Show precision at **each recall level** (e.g. the 11 points 0.0, 0.1, ..., 1.0), averaged over queries.
- Reveal a system's **behaviour**: high on the left means it favours precision (good top results); high on the right means it keeps finding relevant documents deep in the list (recall-oriented).
- If one curve is above the other everywhere, that system is better whatever the user needs.
- But when curves **cross**, there is no single winner, and curves are hard to put in a results table.

**Mean average precision (MAP)**
- **One number** per system: for each query, the average of the precisions at the ranks of relevant documents, then averaged over queries.
- Easy to report, rank systems and test for significance.
- Rewards putting relevant documents **near the top**.
- **Hides the trade-off**: two systems with the same MAP can behave very differently (one strong at the top, one strong at high recall).

| | PR curve | MAP |
|---|---|---|
| Output | a curve | a single score |
| Shows precision/recall trade-off | yes | no |
| Easy to compare many systems | no | yes |

**In practice:** report MAP for the headline comparison, and look at the curves to understand **why** systems differ, or when the application cares mostly about the top results or about high recall."""),

("c", "MAP vs MRR", "qa/map-vs-mrr", "30-31, 44-45",
 "What is the difference between mean average precision and mean reciprocal rank, and when is each appropriate?",
 r"""**Mean average precision (MAP)**
- For each query, considers **every relevant document**: the precision at the rank of each one is averaged.
- Suited to tasks where the user wants **many** relevant results: document search, literature review, legal discovery.
- Penalises a system that finds the first relevant document quickly but buries the others.

**Mean reciprocal rank (MRR)**
- For each question, considers only the **first correct** answer: the score is $1/\text{rank}$ of that answer (0 if none).
- Suited to tasks with **one** answer, where the user stops at the first correct result: factoid **question answering**, or a retriever whose top passage feeds an answer generator.
- Ignores everything after the first correct item.

**Example:** relevant items at ranks 2 and 3 (2 relevant in total).
- AP $= \frac{1}{2}\left(\frac{1}{2} + \frac{2}{3}\right) \approx 0.583$.
- RR $= \frac{1}{2} = 0.5$.

| | MAP | MRR |
|---|---|---|
| Relevant items used | all | the first one |
| Typical task | ranked document retrieval | QA / one-answer retrieval |
| Range | 0-1 | 0-1 |
| Sensitive to later results | yes | no |

Both reward ranking good results **at the top**; they differ in how many results the user is assumed to need."""),

("c", "Retriever vs reader in RAG", "qa/retriever-vs-reader", "38-41",
 "In a RAG system, what are the different roles of the retriever and the reader?",
 r"""**Retriever**
- **Input:** the user's question.
- **Job:** find, in a large collection, the few **passages most likely to contain the answer**.
- **Methods:** sparse (tf-idf, **BM25**, inverted index), dense (**bi-encoder** with dot products), often followed by a **cross-encoder re-ranker** (two-stage retrieval); **multi-hop** retrieval for complex questions.
- **Output:** a short ranked list of passages.
- **Evaluated with:** IR metrics such as precision/recall at $k$, MAP, MRR.

**Reader** (the generator)
- **Input:** a prompt containing the retrieved passages, an instruction ("Based on these texts, answer this question:") and the question.
- **Job:** **read** the passages and **generate** the answer, token by token: $p(x_i \mid R(q); \text{prompt}; [Q{:}]; q; [A{:}]; x_{<i})$.
- **Model:** a large pretrained language model.
- **Evaluated with:** QA metrics: exact match, token F1, MRR for ranked answers.

| | Retriever | Reader |
|---|---|---|
| Task | search | answer generation |
| Scale | millions of passages | a handful of passages |
| Speed needs | very fast | can be slower |
| Main failure | relevant passage missed | misreading or ignoring the passages |

**Dependency:** the reader can only be as good as what it is given. If the retriever misses the right passage, the reader either fails or falls back on its parametric knowledge, which risks hallucination."""),

]

EVAL = [
("e", "Computing MRR for a test set", "qa/mrr-numeric", "44-45",
 "A QA system is tested on four questions. The first correct answer is at rank 1, rank 4, rank 2, and not returned at all. What is its MRR?",
 r"""**Reciprocal rank of each question** ($1/\text{rank}$ of the first correct answer, 0 if none):

| Question | First correct at | RR |
|---|---|---|
| 1 | rank 1 | 1 |
| 2 | rank 4 | 0.25 |
| 3 | rank 2 | 0.5 |
| 4 | not returned | 0 |

**Standard MRR** (average over all questions):

$$MRR = \frac{1 + 0.25 + 0.5 + 0}{4} = \frac{1.75}{4} = 0.4375$$

**Variant that ignores questions with score zero:**

$$MRR = \frac{1.75}{3} \approx 0.583$$

**Remarks:**
- For question 2, the reciprocal rank is $\frac{1}{4}$, not $\frac{1}{2}$: three wrong answers before the right one put it at rank 4. (Slide 44 gives ½ for this same situation, which doesn't match the definition.)
- Always report which version is used, since ignoring zeros can make a system that often fails completely look much better.
- Improving question 2 from rank 4 to rank 1 would raise the MRR by $0.75 / 4 \approx 0.19$, more than fixing question 4 to rank 2 ($0.5 / 4 = 0.125$)."""),

("e", "Computing MAP for two queries", "qa/map-numeric", "30-31",
 "Query 1 returns R, N, R, N, N, R (3 relevant documents in total). Query 2 returns N, R, N, R (2 relevant in total). Compute the MAP.",
 r"""**Average precision:** note the precision at each rank where a **relevant** document appears, and average these values.

**Query 1:** R N R N N R
- Rank 1 (R): precision $1/1 = 1.0$
- Rank 3 (R): $2/3 \approx 0.667$
- Rank 6 (R): $3/6 = 0.5$

$$AP_1 = \frac{1.0 + 0.667 + 0.5}{3} \approx 0.722$$

**Query 2:** N R N R
- Rank 2 (R): $1/2 = 0.5$
- Rank 4 (R): $2/4 = 0.5$

$$AP_2 = \frac{0.5 + 0.5}{2} = 0.5$$

**MAP:**

$$MAP = \frac{0.722 + 0.5}{2} \approx 0.611$$

**Interpretation:**
- Query 1 scores higher because a relevant document is at **rank 1**.
- In query 2, both relevant documents are found, but each is preceded by a non-relevant one, halving the precision at each hit.
- If query 2 had put its relevant documents at ranks 1 and 2, $AP_2$ would be 1.0 and the MAP 0.861: MAP rewards putting relevant documents at the top."""),

("e", "BM25 saturation in numbers", "qa/bm25-numeric", "14-17",
 "Using BM25 with k = 1.2, how much does the term-frequency part grow for tf = 1, 2 and 10, compared with tf-idf's log tf? Also, what changes for a document twice the average length with b = 0.75?",
 r"""**BM25 tf part** (with $b = 0$, so no length effect):

$$f(tf) = \frac{tf\,(k+1)}{tf + k} = \frac{2.2\,tf}{tf + 1.2}$$

| $tf$ | BM25 | tf-idf: $1 + \log_{10} tf$ | raw count |
|---|---|---|---|
| 1 | $2.2/2.2 = 1.00$ | 1.00 | 1 |
| 2 | $4.4/3.2 = 1.375$ | 1.30 | 2 |
| 10 | $22/11.2 = 1.96$ | 2.00 | 10 |
| $\infty$ | $\to 2.2$ | $\to \infty$ | $\to\infty$ |

BM25 **saturates** at $k + 1 = 2.2$: going from 10 to 1,000 occurrences barely changes the score, whereas the log keeps growing.

**Length normalisation**, $b = 0.75$, $|d| = 2 \times avgDL$:

$$k\left(1 - b + b\frac{|d|}{avgDL}\right) = 1.2\,(0.25 + 1.5) = 2.1$$

For $tf = 2$: $f = \frac{2 \times 2.2}{2 + 2.1} = \frac{4.4}{4.1} \approx 1.07$, versus $1.375$ for an average-length document.

So a long document needs **more occurrences** of a term to earn the same score: matching *transformer* twice in a 2,000-word chapter counts less than twice in a 1,000-word section."""),

("c", "RAG vs plain LLM prompting for QA", "qa/rag-vs-prompting", "3-6, 38-41",
 "For a question answering system, what are the advantages and disadvantages of RAG compared with just prompting an LLM?",
 r"""**Plain prompting** (`Q: ... A:`)
- Answers from knowledge **stored in the model's parameters**.
- Simple: one LLM call, no index to build.
- Works for common, stable facts.
- **Hallucinates**, especially in specialised domains (69-88% for legal questions in one study).
- **Cannot cite evidence.**
- Knows nothing **after its training cutoff** or about **private data**.

**RAG** (retrieve passages, then generate from them)
- Answers are **grounded** in retrieved text from a curated collection.
- Can show the **source passage**, so users can verify.
- Works on **proprietary** and **up-to-date** data: just add documents to the index.
- More components: chunking, an index, a retriever, maybe a re-ranker, a longer prompt (more cost and latency).
- **Depends on retrieval quality:** if the right passage isn't found, the answer may still be wrong or the model may fall back on hallucination.

| | Prompting | RAG |
|---|---|---|
| Knowledge source | parameters | retrieved documents + parameters |
| Evidence | none | source passages |
| Private / recent data | no | yes |
| Main failure | hallucination | retrieval misses |
| Complexity | low | higher |

For an assistant over specific material, such as a course's slides, RAG is the natural choice."""),

("e", "Computing tf-idf weights", "qa/tfidf-numeric", "10",
 "In a collection of 10 documents, the term 'attention' appears 10 times in document d and occurs in 1 document overall; the term 'model' appears 100 times in d and occurs in all 10 documents. Compute their tf-idf weights in d.",
 r"""**Formulas:**

$$tf_{t,d} = 1 + \log_{10}\text{count}(t,d), \qquad idf_t = \log_{10}\frac{N}{df_t}$$

**attention:**
- $tf = 1 + \log_{10} 10 = 1 + 1 = 2$
- $idf = \log_{10}(10/1) = 1$
- tf-idf $= 2 \times 1 = 2$

**model:**
- $tf = 1 + \log_{10} 100 = 1 + 2 = 3$
- $idf = \log_{10}(10/10) = \log_{10} 1 = 0$
- tf-idf $= 3 \times 0 = 0$

**Interpretation:**
- *model* occurs ten times more often in the document, but because it appears in **every** document it doesn't help distinguish $d$ from the others, so its weight is **zero**.
- *attention* appears in only this document, so it gets the **full idf** and characterises the document.
- The log in tf compresses counts: 100 occurrences give tf = 3, not 100, so even without idf, *model* would only be 1.5 times as heavy as *attention*.

**Middle case:** a term in 5 of the 10 documents would get $idf = \log_{10} 2 \approx 0.301$."""),

("e", "Building an inverted index", "qa/inverted-index-build", "20-21",
 "Build the inverted index for D1 'rag uses retrieval', D2 'retrieval needs an index', D3 'rag reduces hallucination', and show how the query 'rag retrieval' uses it.",
 r"""**Inverted index** (term, document frequency in braces, then postings as doc [count]):

```
an            {1} -> 2 [1]
hallucination {1} -> 3 [1]
index         {1} -> 2 [1]
needs         {1} -> 2 [1]
rag           {2} -> 1 [1] -> 3 [1]
reduces       {1} -> 3 [1]
retrieval     {2} -> 1 [1] -> 2 [1]
uses          {1} -> 1 [1]
```

**Answering the query "rag retrieval":**
1. Look up *rag* in the dictionary: postings {1, 3}.
2. Look up *retrieval*: postings {1, 2}.
3. **Candidates** = union = {1, 2, 3}. Only these documents need scoring; in a large collection, most documents are never touched.
4. Score them with the stored counts and dfs. With $N = 3$, both terms have $idf = \log_{10}(3/2) \approx 0.176$.
   - D1 contains **both** terms, so it ranks first.
   - D2 and D3 each contain one; their exact order depends on normalisation (D3 and D2 differ in length).

**Note:** both query terms have the same df here, so neither is favoured by idf. In a real collection, the rarer term would weigh more."""),

("e", "Interpolated precision for a short ranked list", "qa/interpolated-numeric", "26-27",
 "A query has 4 relevant documents. The system returns R, R, N, N, R, N. Compute precision and recall at each rank and the interpolated precision at recall 0.25, 0.5, 0.75 and 1.0.",
 r"""**Precision and recall at each rank** (4 relevant documents in total):

| Rank | Judgement | Precision | Recall |
|---|---|---|---|
| 1 | R | 1/1 = 1.00 | 1/4 = 0.25 |
| 2 | R | 2/2 = 1.00 | 2/4 = 0.50 |
| 3 | N | 2/3 = 0.67 | 0.50 |
| 4 | N | 2/4 = 0.50 | 0.50 |
| 5 | R | 3/5 = 0.60 | 3/4 = 0.75 |
| 6 | N | 3/6 = 0.50 | 0.75 |

**Interpolated precision:** $\text{IntPrecision}(r) = \max_{i \ge r}\text{Precision}(i)$, the best precision at any recall **at or above** $r$.

- $r = 0.25$: all points have recall ≥ 0.25 → max is **1.00**.
- $r = 0.5$: points at recall 0.5 or 0.75 → max(1.00, 0.67, 0.50, 0.60, 0.50) = **1.00**.
- $r = 0.75$: points at recall 0.75 → max(0.60, 0.50) = **0.60**.
- $r = 1.0$: the fourth relevant document is never retrieved, so no point reaches recall 1.0 → **0**.

**Observation:** the raw precision drops to 0.50 at rank 4 and recovers to 0.60 at rank 5. The interpolated curve ignores this dip and is non-increasing: 1.0, 1.0, 0.6, 0."""),

("e", "Precision and recall of a result list", "qa/precision-recall-numeric", "22",
 "A search returns 10 documents, 6 of which are relevant. The collection contains 15 relevant documents for this query. What are precision and recall, and what do they not tell us?",
 r"""**Definitions:** $T$ = returned documents, $R$ = relevant returned documents, $U$ = all relevant documents in the collection.

$$\text{Precision} = \frac{|R|}{|T|} = \frac{6}{10} = 0.6$$

$$\text{Recall} = \frac{|R|}{|U|} = \frac{6}{15} = 0.4$$

**Interpretation:**
- 60% of what the user sees is useful.
- The system found only 40% of the relevant documents that exist.
- F1 (harmonic mean): $\frac{2 \times 0.6 \times 0.4}{0.6 + 0.4} = 0.48$.

**What they don't tell us: the order.** These numbers are identical whether the 6 relevant documents are at ranks 1-6 or at ranks 5-10. A user who reads only the first few results would have a very different experience in the two cases.

**Better for ranked results:**
- precision and recall computed **at each rank**, giving a **precision-recall curve**, interpolated for comparison,
- **average precision / MAP**: with relevant documents at ranks 1-6, AP over the 15 relevant documents would be $6/15 = 0.4$; at ranks 5-10 it would be much lower ($\frac{1}{15}(\frac{1}{5}+\frac{2}{6}+\frac{3}{7}+\frac{4}{8}+\frac{5}{9}+\frac{6}{10}) \approx 0.17$)."""),

("e", "Designing a RAG pipeline for course material", "qa/rag-design", "35-41",
 "How would you design a RAG system that answers students' questions from a course's lecture slides?",
 r"""**1. Prepare the collection (offline).**
- Extract the text of each chapter's slides.
- **Chunk** it into passages of about 100-300 tokens, ideally along slide boundaries, so each passage is about one topic. Keep metadata: chapter, slide number.

**2. Index.**
- **Sparse:** build a **BM25** inverted index, good for exact terms like "BM25", "LoRA", "Viterbi".
- **Dense:** encode every passage once with a **bi-encoder** and store the vectors, good for paraphrased questions.

**3. Retrieve (per question).**
- Encode the question, take the top candidates from both indexes (a hybrid).
- Optionally **re-rank** the top 20-50 with a **cross-encoder**, keep the best 3-5.

**4. Generate.**
- Prompt the LLM with the passages, an instruction like "Based on these texts, answer this question; say if the answer isn't in them", and the question.
- Return the answer **with its source slides**, so students can check.

**5. Evaluate.**
- Retrieval: **MRR** or recall@k on questions with known source slides.
- Answers: **exact match** on multiple-choice items, **token F1** or human rating for free text.

**Pitfalls:** formulas and tables extract badly from slides; a question needing two chapters may need **multi-hop** retrieval."""),

("e", "Why stop lists became less common", "qa/stop-words-modern", "19",
 "Why do modern IR systems rarely use stop lists, even though stop words carry little meaning?",
 r"""**What stop lists were for:**
- removing very frequent function words (*the*, *a*, *to*) that carry **little semantic weight**,
- **shrinking the inverted index**: these words have the longest postings lists, since they appear in almost every document.

**Why they're less needed now:**

1. **idf already does the job.** A word that occurs in nearly every document has $idf = \log_{10}(N/df_t) \approx 0$, so its tf-idf or BM25 contribution to the score is close to zero. It is automatically down-weighted without being removed.

2. **Efficiency has improved.** Storage and index compression make the extra postings affordable, and query processing can skip low-idf terms when needed.

3. **Removing them hurts some queries.** Phrase and title search breaks: *to be or not to be* becomes just *not*; *The Who* or *Let It Be* lose their meaning. Positional queries can't match exact phrases containing removed words.

4. **Dense retrievers need them.** For BERT-based encoders, function words carry syntactic information ("flights **to** Paris" vs "flights **from** Paris"), so the full text is encoded.

**Still useful:** stop-word removal remains occasionally helpful in some NLP tasks, such as keyword extraction or building topic models."""),

("e", "Scoring QA answers with exact match and F1", "qa/em-f1-numeric", "42",
 "The gold answer is 'Charles Darwin'. Score the predictions 'Darwin' and 'the naturalist Charles Darwin' with exact match and token F1.",
 r"""**Exact match:** both predictions differ from the gold string, so **EM = 0** for both.

**Token F1:** treat answers as bags of tokens.
- Precision = shared tokens / predicted tokens
- Recall = shared tokens / gold tokens
- $F1 = \frac{2PR}{P+R}$

**Prediction 1: "Darwin"**
- Shared: {darwin} → 1 token
- $P = 1/1 = 1.0$, $R = 1/2 = 0.5$
- $F1 = \frac{2 \times 1.0 \times 0.5}{1.5} \approx 0.67$

**Prediction 2: "the naturalist Charles Darwin"**
- Shared: {charles, darwin} → 2 tokens
- $P = 2/4 = 0.5$, $R = 2/2 = 1.0$
- $F1 \approx 0.67$

**With the usual normalisation** (lowercase, remove punctuation and articles such as *the*), prediction 2 becomes "naturalist charles darwin": $P = 2/3$, $R = 1$, $F1 = 0.8$.

**Interpretation:**
- EM gives no credit to either answer, although both identify the right person.
- F1 gives **partial credit**: prediction 1 is too short (missed a gold token), prediction 2 too long (extra tokens).
- The dataset's F1 is the **average** of these per-question scores. This is why free-text QA benchmarks like Natural Questions report F1 alongside EM."""),

("e", "Why we can't easily tell when an LLM hallucinates", "qa/detecting-hallucination", "4, 6",
 "Why is it hard to tell when an LLM-based QA system is hallucinating, and how does RAG help?",
 r"""**Why it's hard:**
- **Fluency doesn't signal truth.** The model is trained to produce probable text, so a made-up answer is just as fluent and confident in tone as a correct one.
- **Poor calibration.** In a calibrated system, the confidence in an answer is highly correlated with the probability that it is correct, so wrong answers would come with low confidence. LLMs are **not well calibrated**: they can assign high probability to false statements.
- **No evidence.** A plainly prompted LLM can't point to where its answer came from, so the user has nothing to check.
- **The user often doesn't know the answer**, which is why they asked.

The scale can be large: in the legal domain, LLMs hallucinated 69-88% of the time in one study (Dahl et al., 2024).

**How RAG helps:**
- The answer is **grounded** in retrieved passages from a curated collection.
- The system can present the **passage or document** the answer came from, so users can **verify** it, or **spot** when the answer doesn't match the source.
- The prompt can instruct the model to answer **only from the texts**, and to say so when they don't contain the answer.

RAG doesn't eliminate hallucination (the model can still misread passages, or retrieval can fail), but it makes errors **checkable**."""),
]

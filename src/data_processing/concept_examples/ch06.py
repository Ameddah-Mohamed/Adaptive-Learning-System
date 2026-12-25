"""Chapter 6 (Vector semantics and embeddings) concept examples."""

CHAPTER = 6
PREFIX = "CONCEPT-VEC"
SOURCE = "Chapter 06_Vector Semantics and Embeddings (slides)"

TRAIN = [
("e", "Why words need a meaning representation", "vec/words-as-strings", "3",
 "In N-gram models and Naive Bayes, words are just strings. Why is that a problem, and why isn't a logic symbol like DOG enough?",
 r"""**Words as strings or indices.** In the methods seen so far, a word is a string or an index $w_i$ in a vocabulary list. *Cat* and *dog* are as different as *cat* and *democracy*: nothing says the first two are related. A model that has learned something about *terrible* knows nothing about *awful*.

**Words as logic symbols.** In introductory logic, the meaning of *dog* is the symbol DOG, and we can write rules like $\forall x\, \text{DOG}(x) \rightarrow \text{MAMMAL}(x)$. But this only moves the problem: the symbol DOG is still an atom with no internal structure. Barbara Partee's 1967 joke makes the point:

> Q: What's the meaning of life? A: LIFE.

**What we want from a theory of word meaning** (from lexical semantics):
- words have **senses**, and one word can have several,
- senses are related: **synonymy, antonymy, similarity, relatedness**, hierarchy,
- words carry **connotation** (positive or negative feeling).

**Vector semantics** addresses many of these: a word becomes a vector, so similarity becomes measurable as closeness in space."""),

("c", "Lemma vs sense", "vec/lemma-vs-sense", "5",
 "What's the difference between a lemma and a word sense? What does it mean for a lemma to be polysemous?",
 r"""**Lemma:** the base or canonical form of a word, from which all its inflected forms are derived. It is the dictionary headword: *mouse* is the lemma of *mouse* and *mice*.

**Sense** (or **concept**): a **meaning component** of a word. One lemma can have several senses. The slides' dictionary entry for *mouse* (noun):

1. any of numerous small rodents...
2. a hand-operated device that controls a cursor...

A lemma with multiple senses is **polysemous**.

| | Lemma | Sense |
|---|---|---|
| Level | form | meaning |
| *mouse* | one lemma | at least two senses (animal, device) |

**Why it matters:**
- The relation between words and concepts is **many-to-many**. One lemma can have several senses, and one concept can be expressed by several lemmas (synonyms).
- Meaning relations like synonymy and antonymy hold between **senses**, not lemmas.
- A single vector per word (a static embedding) **mixes all the senses** of a polysemous lemma. Contextual embeddings later address this."""),

("e", "Synonymy and the principle of contrast", "vec/synonymy", "6-9",
 "Are there true synonyms? What is the principle of contrast?",
 r"""**Synonyms** have the same meaning **in some or all contexts**: *filbert / hazelnut*, *couch / sofa*, *big / large*, *automobile / car*, *vomit / throw up*, *water / H₂O*.

**But there are probably no perfect synonyms.** Even when many aspects of meaning are identical, words still differ in **politeness, slang, genre** and so on:
- *H₂O* would be odd in a surfing guide; it belongs to scientific contexts.
- *My big sister* (older) ≠ *my large sister* (physically large). *Big* has a sense that *large* lacks.

**The principle of contrast**, a fundamental tenet of semantics:

> A difference in form implies a difference in meaning.

If a language has two different words, they differ in *something*: register, connotation, or contexts of use. The idea is old. In 1718, the Abbé Gabriel Girard wrote: *"je ne crois pas qu'il y ait de mot synonyme dans aucune langue"* ("I do not believe there is a synonymous word in any language").

**For NLP:** "synonymy" in practice means "substitutable in many contexts". That graded notion is what distributional vectors capture."""),

("c", "Word similarity vs word relatedness", "vec/similarity-vs-relatedness", "10-12",
 "What's the difference between word similarity and word relatedness? Coffee and cup seem connected.",
 r"""**Similarity:** words with **similar meanings**. Not synonyms, but sharing some element of meaning.
- *car, bicycle* (both vehicles), *cow, horse* (both farm animals).
- *coffee, tea*: **similar**, both hot drinks.

**Relatedness** (called **word association** in psychology): words connected **in any way**, for example through a semantic frame or field, without having similar meanings.
- *coffee, cup*: **related, not similar**. A cup is not a kind of drink, but the two go together.
- *surgeon, scalpel*, *waiter, menu*.

| | Similar | Related |
|---|---|---|
| coffee / tea | ✓ | ✓ |
| coffee / cup | ✗ | ✓ |
| car / bicycle | ✓ | ✓ |

Similar words are always related, but not the other way round.

**Why it matters for vectors:** distributional vectors capture *both*, depending on the context window. Small windows favour **similarity** (words that can replace each other), large windows favour **relatedness** (words of the same topic). Similarity helps compute how similar two phrases or sentences are."""),

("e", "Semantic fields", "vec/semantic-field", "13",
 "What is a semantic field?",
 r"""A **semantic field** is a set of words that
- **cover a particular semantic domain**, and
- **bear structured relations with each other**.

Examples from the slides:
- **hospitals:** *surgeon, scalpel, nurse, anaesthetic, hospital*
- **restaurants:** *waiter, menu, plate, food, chef*
- **houses:** *door, roof, kitchen, family, bed*

The words in a field are **related but not similar**: a surgeon is not a kind of scalpel. They belong together because they appear in the same situations and talk about the same topic.

**Why it matters for NLP:**
- **Relatedness:** words in the same field are strongly associated, which helps with topic modelling and document classification. A text mentioning *scalpel*, *nurse* and *anaesthetic* is about hospitals.
- **Embeddings:** vectors trained with **large context windows** place words of the same semantic field close together. In the slides' example, with a ±5 window the neighbours of *Hogwarts* are *Dumbledore*, *half-blood* and *Malfoy*: the Harry Potter "field"."""),

("e", "Antonymy", "vec/antonymy", "14",
 "What makes two words antonyms, and why are antonyms said to be very similar?",
 r"""**Antonyms** are senses that are **opposites with respect to only one feature of meaning**. In every other respect they are **very similar**.

*Hot / cold* are both temperatures, both adjectives, used in the same contexts ("the water is ___"). They differ only in the position on the temperature scale.

Examples: *dark/light, short/long, fast/slow, rise/fall, hot/cold, up/down, in/out*.

**Two kinds, more formally:**
- **Binary opposition, or opposite ends of a scale:** *long/short*, *fast/slow*.
- **Reversives:** opposite directions of change or motion: *rise/fall*, *up/down*.

**The consequence for vector semantics:** because antonyms occur in **nearly identical contexts** ("the movie was really good/bad"), distributional vectors often place them **close together**. *Good* and *bad* can have high cosine similarity even though they mean opposite things.

This is one known limitation of purely distributional meaning. It matters for tasks like sentiment analysis, where the one feature in which antonyms differ is exactly the one we care about."""),

("e", "Superordinate and subordinate senses", "vec/hypernymy", "15",
 "What do superordinate and subordinate mean for word senses?",
 r"""They describe **hierarchical** (class / subclass) relations between senses.

- **Subordinate** (also called a *hyponym*): a sense is subordinate to another if it is **more specific**, denoting a subclass. *Car* is a subordinate of *vehicle*; *mango* is a subordinate of *fruit*.
- **Superordinate** (a *hypernym*): the converse, the more general sense. *Vehicle* is a superordinate of *car*; *fruit* of *mango*.

| Superordinate | vehicle | fruit | furniture |
|---|---|---|---|
| Subordinate | car | mango | chair |

**Properties:**
- The relation is about **senses**, not word forms. *Mouse* as a device is subordinate to *device*; *mouse* as an animal to *rodent*.
- It is **transitive**: a *rocking chair* is a *chair*, which is *furniture*, so a rocking chair is furniture.
- Everything true of the superordinate is (normally) true of the subordinate: if vehicles have wheels, so do cars.

**For NLP:** these relations support inference ("I bought a mango" implies "I bought a fruit"), query expansion in search, and question answering. Resources like WordNet encode them explicitly; distributional vectors capture them only indirectly."""),

("e", "The distributional hypothesis", "vec/distributional-hypothesis", "24-28",
 "What is the distributional hypothesis? How can we guess what 'ongchoi' means without a dictionary?",
 r"""**The idea:** define a word's meaning by **how it is used**, i.e. by its **distribution**: the neighbouring words and grammatical environments it appears in.

- **Wittgenstein:** "The meaning of a word is its use in the language." Meaning is not fixed and intrinsic, but determined by use in context.
- **Zellig Harris (1954):** if A and B have almost identical environments, they are synonyms.

**The ongchoi example.** Suppose you see:
- *Ong choi is delicious sautéed with garlic.*
- *Ong choi is superb over rice.*
- *Ong choi leaves with salty sauces...*

and elsewhere:
- *...spinach sautéed with garlic over rice*
- *Chard stems and leaves are delicious*
- *Collard greens and other salty leafy greens*

Ongchoi shares contexts (*leaves*, *delicious*, *sautéed*, *garlic*, *rice*, *salty*) with spinach, chard and collard greens. So **ongchoi is probably a leafy green** like them. Indeed it is *Ipomoea aquatica*, "water spinach".

**Why it is powerful:** contexts can be counted automatically from raw text, with no dictionary or annotation. That is the basis of every vector model in this chapter, from tf-idf to word2vec."""),

("e", "Embeddings: meaning as a point in space", "vec/embeddings-idea", "29-32",
 "What is a word embedding, and why is it called that?",
 r"""Vector semantics combines **two ideas**:

1. **Meaning from distribution:** a word is defined by the contexts it occurs in.
2. **Meaning as a point in space** (Osgood et al., 1957): a word can be located along several dimensions. Osgood used three affective ones: valence (pleasantness), arousal (intensity) and dominance (control). For example *love* has valence 1.0 and *toxic* 0.008, so a word's connotation is a vector in 3-dimensional space.

**Combined:** each word is a **vector**, not just a symbol like "good" or $w_{45}$, built automatically from its contexts in text. **Similar words are nearby in semantic space.** In the slides' 2D projection of 60-dimensional sentiment embeddings, *good*, *nice*, *wonderful*, *amazing* cluster together, far from *bad*, *worst*, *dislike*.

**Why "embedding":** in mathematics, an embedding is a mapping from one space or structure into another. Here words are mapped (embedded) into a vector space.

**Status:** this is the **standard way to represent meaning in NLP**. Every modern NLP algorithm uses embeddings, and they give a fine-grained model of similarity."""),

("c", "Word-identity features vs embedding features", "vec/why-vectors", "33",
 "Why are embeddings better features than word identities, for example in sentiment analysis?",
 r"""**With word identities** (as in Naive Bayes or basic logistic regression), a feature is a word:
- Feature 5: "the previous word was *terrible*".
- It fires **only for that exact word**. To be useful at test time, the same word must have appeared in training.
- *Awful* or *dreadful* in the test set gets no benefit from what was learned about *terrible*.

**With embeddings**, the feature is the word's **vector**:
- "The previous word was $[35, 22, 17, \dots]$."
- At test time we may see a **similar** vector $[34, 21, 14, \dots]$ for *awful*, which never appeared in training.
- Since the classifier's computation is a function of the vector values, similar vectors give similar outputs. **We generalise to similar but unseen words.**

| | Word identity | Embedding |
|---|---|---|
| Representation | one-hot (one dimension per word) | dense vector of 50-1000 numbers |
| Similar words | unrelated | nearby |
| Unseen-in-training words | no information | inherit what was learned for their neighbours |

This is the main reason neural NLP uses embeddings as its input layer."""),

("c", "tf-idf vs word2vec", "vec/tfidf-vs-word2vec", "34, 67",
 "The chapter covers two kinds of embeddings, tf-idf and word2vec. How do they differ?",
 r"""**tf-idf**
- **Counting-based:** a word is represented by (a simple function of) the counts of the words or documents it occurs with.
- **Sparse:** long vectors, $|V|$ = 20,000 to 50,000 dimensions, mostly zeros.
- Each dimension is interpretable: a specific document or context word.
- The workhorse of **information retrieval** and a common baseline.

**word2vec**
- **Prediction-based:** train a classifier to **predict whether a word is likely to appear near another**, then keep the learned weights as the embedding.
- **Dense:** short vectors (50 to 1000 dimensions), mostly non-zero.
- Dimensions are not individually interpretable.
- Captures similarity better in practice.

| | tf-idf | word2vec |
|---|---|---|
| Method | count and weight | predict (self-supervised classifier) |
| Vector | long, sparse | short, dense |
| Synonyms | separate, unrelated dimensions | close vectors |
| Typical use | document retrieval and similarity | features for neural models |

Both are **static**: one vector per word type. Their later extension, **contextual embeddings** (ELMo, BERT), gives each occurrence its own vector."""),

("e", "Term-document matrix", "vec/term-document", "37-41",
 "What is a term-document matrix and how can it tell us which Shakespeare plays are similar?",
 r"""A **term-document matrix** is a co-occurrence matrix: **rows are words, columns are documents**, and each cell counts how often the word occurs in the document.

| | As You Like It | Twelfth Night | Julius Caesar | Henry V |
|---|---|---|---|---|
| battle | 1 | 0 | 7 | 13 |
| good | 114 | 80 | 62 | 89 |
| fool | 36 | 58 | 1 | 4 |
| wit | 20 | 15 | 2 | 3 |

**Documents as vectors:** each column is a document vector. *As You Like It* is $[1, 114, 36, 20]$ and *Julius Caesar* is $[7, 62, 1, 2]$. With a real vocabulary, document vectors have $|V|$ dimensions, so each document is a point in $|V|$-dimensional space.

**Document similarity:** similar documents use similar words, so their column vectors are similar. Here the two **comedies** (*As You Like It*, *Twelfth Night*) have many *fools* and much *wit* and few *battles*; the history plays are the opposite.

This is why term-document matrices were first used for **information retrieval**: find the documents whose vectors are closest to the query's vector.

The **rows** are also vectors: *battle* is "the kind of word that occurs in *Julius Caesar* and *Henry V*"."""),

("c", "Term-document vs term-context matrix", "vec/term-doc-vs-term-context", "42-44",
 "What's the difference between a term-document matrix and a word-word (term-context) matrix?",
 r"""**Term-document matrix:** $|V| \times |D|$ (words × documents).
- A cell counts how often the word occurs in the document.
- A word's vector (row) says **which documents** it appears in. *Fool* is "a word of comedies".
- Mainly used to represent **documents** and compare them, as in information retrieval.

**Word-word (term-context) matrix:** $|V| \times |V|$ (target words × context words).
- A cell counts how often the row word and the column word **co-occur** in some context in a corpus.
- The context *could* be the whole document, but it is most commonly a **small window**, e.g. 4 words to the left and 4 to the right.
- Mainly used to represent **word meaning**: two words are similar if their context vectors are similar.

The slides' example:

| | computer | data | result | pie | sugar |
|---|---|---|---|---|---|
| cherry | 2 | 8 | 9 | 442 | 25 |
| strawberry | 0 | 0 | 1 | 60 | 19 |
| digital | 1670 | 1683 | 85 | 5 | 4 |
| information | 3325 | 3982 | 378 | 5 | 13 |

*Cherry* and *strawberry* both co-occur with *pie* and *sugar*; *digital* and *information* with *computer* and *data*. Small windows capture **finer, more local** meaning than whole documents."""),

("c", "Dot product vs cosine similarity", "vec/dot-vs-cosine", "47-49",
 "Why do we use cosine instead of the raw dot product to measure similarity between word vectors?",
 r"""**Dot product:**

$$\mathbf{v} \cdot \mathbf{w} = \sum_{i=1}^{N} v_i w_i$$

It is high when the two vectors have **large values in the same dimensions**, so it is a natural similarity measure.

**The problem: it favours long vectors.** A vector with larger values in any dimension gets a higher dot product with everything. The vector length is

$$|\mathbf{v}| = \sqrt{\sum_{i=1}^{N} v_i^2}$$

**Frequent words** (*of*, *the*, *you*) co-occur many times with many words, so they have **long vectors**. The raw dot product would make them look similar to everything.

**Cosine:** normalise the dot product by both lengths:

$$\cos(\mathbf{v}, \mathbf{w}) = \frac{\mathbf{v} \cdot \mathbf{w}}{|\mathbf{v}|\,|\mathbf{w}|} = \frac{\sum_i v_i w_i}{\sqrt{\sum_i v_i^2}\,\sqrt{\sum_i w_i^2}}$$

This follows from $\mathbf{a} \cdot \mathbf{b} = |\mathbf{a}|\,|\mathbf{b}| \cos\theta$: cosine measures the **angle** between the vectors, ignoring their lengths. It is the same as the dot product of the two **unit vectors** $\frac{\mathbf{v}}{|\mathbf{v}|} \cdot \frac{\mathbf{w}}{|\mathbf{w}|}$.

So cosine compares the **direction** of the context distributions, not how frequent the words are."""),

("e", "Interpreting cosine values", "vec/cosine-examples", "50-51",
 "What range of values can cosine similarity take, and can you show the cherry / digital / information example?",
 r"""**Range:**
- **+1:** vectors point in the same direction.
- **0:** vectors are orthogonal (nothing in common).
- **−1:** vectors point in opposite directions.

For **count-based** vectors (raw frequencies, tf-idf, PPMI), all values are non-negative, so the cosine ranges from **0 to 1**. Dense embeddings can have negative values, so their cosines can be negative.

**Example** with the dimensions *pie*, *data*, *computer*:

| | pie | data | computer |
|---|---|---|---|
| cherry | 442 | 8 | 2 |
| digital | 5 | 1683 | 1670 |
| information | 5 | 3982 | 3325 |

$$\cos(\text{cherry}, \text{information}) = \frac{442 \cdot 5 + 8 \cdot 3982 + 2 \cdot 3325}{\sqrt{442^2 + 8^2 + 2^2}\,\sqrt{5^2 + 3982^2 + 3325^2}} = 0.017$$

$$\cos(\text{digital}, \text{information}) = \frac{5 \cdot 5 + 1683 \cdot 3982 + 1670 \cdot 3325}{\sqrt{5^2 + 1683^2 + 1670^2}\,\sqrt{5^2 + 3982^2 + 3325^2}} = 0.996$$

*Digital* and *information* point in almost the same direction, while *cherry* is nearly orthogonal to *information*. Note that *information*'s vector is much longer than *digital*'s; cosine ignores that."""),

("e", "Why raw frequency is a poor weighting", "vec/raw-frequency-problem", "54",
 "Why isn't raw co-occurrence frequency a good value for the cells of a co-occurrence matrix?",
 r"""It is **a paradox**: frequency is both useful and misleading.

- **Useful:** if *sugar* appears a lot near *apricot*, that tells us something real about *apricot*.
- **Misleading:** very frequent words like *the*, *it* or *they* appear near **every** word. They have huge counts in every row, but they are **not informative** about the meaning of any particular word.

With raw counts, these uninformative dimensions dominate the vectors, and therefore the cosine. Two unrelated words look similar just because both co-occur often with *the*.

**What we want:** a weighting that rewards a context word for being **frequent with this target** but penalises it for being **frequent with everything**.

**Two common solutions:**
- **tf-idf:** usually used when the dimensions are **documents**. It multiplies term frequency by inverse document frequency, so words that appear in all documents (like *good* in Shakespeare) get weight 0.
- **PMI / PPMI:** usually used when the dimensions are **context words**. It asks whether two words co-occur **more than expected by chance**, i.e. $\log \frac{P(w_1, w_2)}{P(w_1)P(w_2)}$."""),

("e", "Term frequency in tf-idf", "vec/tf", "56",
 "In tf-idf, why is term frequency computed as 1 + log10(count) instead of the raw count?",
 r"""We could use the raw count, $tf_{t,d} = count(t, d)$. But usually we **squash** it with a log:

$$tf_{t,d} = \begin{cases} 1 + \log_{10} count(t, d) & \text{if } count(t, d) > 0 \\ 0 & \text{otherwise} \end{cases}$$

| count | tf |
|---|---|
| 0 | 0 |
| 1 | 1 |
| 10 | 2 |
| 100 | 3 |
| 1000 | 4 |

**Why the log:** a word occurring 100 times in a document is more important for it than a word occurring once, but **not 100 times more important**. The log gives **diminishing returns**: each tenfold increase in count adds just 1.

**Why "1 +":** $\log_{10} 1 = 0$, so without the 1 a word occurring once would get the same weight as a word that doesn't occur at all. The $+1$ keeps a single occurrence distinct from none.

**Why the special case for 0:** $\log 0$ is undefined, and absent words must have weight 0.

Example: *battle* occurs 7 times in *Julius Caesar*, so $tf = 1 + \log_{10} 7 = 1.845$."""),

("c", "Document frequency vs collection frequency", "vec/df-vs-cf", "57",
 "What is the difference between document frequency and collection frequency, and why does tf-idf use document frequency?",
 r"""**Collection frequency:** the **total count** of a term across all documents.

**Document frequency** $df_t$: the **number of documents** the term occurs in, regardless of how many times in each.

The slides' Shakespeare example (37 plays):

| | Collection frequency | Document frequency |
|---|---|---|
| Romeo | 113 | 1 |
| action | 113 | 31 |

Both words occur 113 times in total, so collection frequency can't tell them apart. But:
- *Romeo* appears in **one** play. It is highly **distinctive**: it tells you which document you are in.
- *Action* is spread over **31** plays. It says little about any particular one.

**Why tf-idf uses df:** the goal of the idf weight is to reward words that **discriminate between documents**. Document frequency measures exactly that, i.e. how widely spread a word is. Collection frequency mixes spread with how often the word is repeated inside the documents where it occurs.

So $idf_t = \log_{10}(N / df_t)$ is high for *Romeo* ($\log_{10} 37 = 1.57$) and low for *action*."""),

("e", "Inverse document frequency", "vec/idf", "58-59",
 "How is inverse document frequency computed, and what does it do to words like 'good' in Shakespeare?",
 r"""$$idf_t = \log_{10} \left( \frac{N}{df_t} \right)$$

$N$ is the total number of documents in the collection and $df_t$ the number of documents containing term $t$. The fewer documents a word appears in, the higher its idf.

For the 37 Shakespeare plays:

| word | df | idf |
|---|---|---|
| Romeo | 1 | 1.57 |
| salad | 2 | 1.27 |
| Falstaff | 4 | 0.967 |
| forest | 12 | 0.489 |
| battle | 21 | 0.246 |
| wit | 34 | 0.037 |
| fool | 36 | 0.012 |
| good, sweet | 37 | **0** |

**Words appearing in every document get idf 0**: $\log_{10}(37/37) = 0$. They cannot help distinguish documents, so they are switched off completely.

**Why the log:** collections can contain a very large number of documents, so the raw ratio $N/df$ would vary enormously. The log compresses it.

**What counts as a document?** Anything: a play, a Wikipedia article, or often **each paragraph**. The choice changes the df counts and therefore the weights."""),

("e", "tf-idf worked example", "vec/tfidf-example", "60-61",
 "Can you show how the tf-idf weights for battle, good, fool and wit are computed in the Shakespeare example?",
 r"""$$w_{t,d} = tf_{t,d} \times idf_t, \qquad tf_{t,d} = 1 + \log_{10} count(t,d)$$

**battle** ($idf = 0.246$):
- *As You Like It*: count 1, $tf = 1$, so $w = 0.246$.
- *Julius Caesar*: count 7, $tf = 1.845$, so $w = 0.454$.
- *Henry V*: count 13, $tf = 2.114$, so $w = 0.520$.
- *Twelfth Night*: count 0, so $w = 0$.

**good** ($idf = 0$, it is in all 37 plays): every weight is **0**, even though its raw counts (114, 80, 62, 89) were the largest in the table.

**fool** ($idf = 0.012$): weights 0.030, 0.033, 0.0012, 0.0019: **vastly reduced**.

**wit** ($idf = 0.037$): weights 0.085, 0.081, 0.048, 0.054.

| | AYLI | 12th Night | J. Caesar | Henry V |
|---|---|---|---|---|
| battle | 0.246 | 0 | 0.454 | 0.520 |
| good | 0 | 0 | 0 | 0 |
| fool | 0.030 | 0.033 | 0.0012 | 0.0019 |
| wit | 0.085 | 0.081 | 0.048 | 0.054 |

**Lesson:** idf has eliminated the ubiquitous *good* and nearly eliminated *fool*. tf-idf favours words that are **distinctive** of a document, like *battle* for the history plays."""),

("c", "tf-idf vs PMI weighting", "vec/tfidf-vs-pmi", "55, 62-63",
 "When do we use tf-idf and when do we use PMI or PPMI to weight co-occurrence counts?",
 r"""Both fix the same problem (frequent, uninformative words dominating raw counts), for different matrix types.

**tf-idf:** usually used when the **dimensions are documents** (term-document matrix).

$$w_{t,d} = tf_{t,d} \times idf_t$$

It rewards words frequent **in this document** but rare **across documents**. Words like *the* or *it* get very low idf.

**PMI (pointwise mutual information):** usually used when the **dimensions are words** (term-term matrix).

$$PMI(w_1, w_2) = \log \frac{P(w_1, w_2)}{P(w_1)\,P(w_2)}$$

It asks whether two words co-occur **more often than expected by chance** if they were independent. Does *good* appear with *great* more than chance would predict? **PPMI** (positive PMI) replaces negative values with 0, because negative PMI estimates are unreliable.

| | tf-idf | PPMI |
|---|---|---|
| Matrix | term-document | term-term |
| Question | is this word distinctive of this document? | do these two words attract each other? |

In both cases the result is **long, sparse** vectors, and similarity between words is the **cosine** of their weighted vectors."""),

("e", "Document vectors and their applications", "vec/document-vectors", "64-65",
 "How can we build a vector for a whole document from word vectors, and what can we use it for?",
 r"""A simple and common method: take the vectors of **all the words in the document** and compute their **centroid** (mean). Given $k$ word vectors $w_1, \dots, w_k$:

$$d = \frac{w_1 + w_2 + \dots + w_k}{k}$$

**Document similarity:** for two documents, compute $d_1$ and $d_2$ and use $\cos(d_1, d_2)$.

**Applications:**
- **Information retrieval:** rank documents by their cosine with the query vector.
- **Plagiarism detection:** suspiciously high similarity between submissions.
- **News recommender systems:** recommend articles similar to those a user has read.
- **Digital humanities:** compare different versions of a text to see which are closest.

**Word-level uses** of tf-idf or PPMI vectors:
- finding **paraphrases** or the 10 most similar words to a given word (nearest neighbours by cosine),
- **tracking changes in word meaning** over time.

**Limitation:** averaging ignores word order. "Dog bites man" and "man bites dog" get the same vector. Later models (RNNs, transformers) build sentence representations that are sensitive to order."""),

("c", "Sparse vs dense vectors", "vec/sparse-vs-dense", "67-68",
 "Why do we prefer short dense vectors over long sparse ones like tf-idf?",
 r"""**Sparse vectors** (tf-idf, PPMI): **long** (length $|V|$, 20,000 to 50,000) and **sparse** (most elements are zero).

**Dense vectors** (word2vec, GloVe, SVD): **short** (50 to 1000 dimensions) and **dense** (most elements non-zero).

**Why dense vectors:**
- **Fewer weights to tune.** As features for machine learning, 300 inputs need far fewer weights than 50,000.
- **Better generalisation.** Fewer parameters, less overfitting.
- **Better at capturing synonymy.** In a sparse vector, the dimensions for *car* and *automobile* are **distinct and unrelated**. A word that has *car* as a neighbour and a word that has *automobile* as a neighbour should be similar, but their sparse vectors don't overlap on those dimensions. Dense dimensions are learned combinations, so *car* and *automobile* end up sharing them.
- **In practice, dense vectors work better.**

| | Sparse | Dense |
|---|---|---|
| Length | $|V|$ | 50-1000 |
| Dimensions | interpretable (a word or document) | not individually interpretable |
| Synonyms | separate dimensions | close vectors |

The trade-off is interpretability: you can read a sparse vector, but not a dense one."""),

("c", "Static vs contextual embeddings", "vec/static-vs-contextual", "69-70",
 "What is the difference between static embeddings like word2vec and contextual embeddings like BERT?",
 r"""**Static embeddings:** learn **one fixed vector for each vocabulary word**.
- Methods: neural-LM-inspired models such as **word2vec** (skip-gram, CBOW) and **GloVe**, and **SVD** of a co-occurrence matrix.
- Pre-trained vectors can be downloaded (word2vec by Mikolov et al., GloVe by Pennington, Socher and Manning).
- Limitation: a polysemous word gets **one vector that mixes all its senses**. *Bank* has the same vector in "river bank" and "bank account".

**Contextual (dynamic) embeddings:** compute a **different vector for each occurrence** of a word, depending on its context.
- Methods: **ELMo**, **BERT** and other transformer models (Chapters 9-11).
- *Bank* near *river* and *bank* near *loan* get different vectors, so word senses are distinguished.

| | Static | Contextual |
|---|---|---|
| Vectors per word type | 1 | one per occurrence |
| Computed by | a lookup table | running a network over the sentence |
| Polysemy | merged | resolved by context |
| Cost | very cheap | needs a large model |

Static embeddings are still useful as cheap features and as the **input layer** of neural models. Contextual embeddings are what modern NLP systems build on."""),

("e", "Word2vec and self-supervision", "vec/word2vec-self-supervision", "71-73",
 "What is the main idea of word2vec, and why is it called self-supervised?",
 r"""**Idea: predict rather than count.** Instead of counting how often each word $w$ occurs near *apricot*:

- **Train a classifier on a binary prediction task:** is $w$ likely to show up near *apricot*?
- **We don't actually care about this task.** We keep the **learned classifier weights as the word embeddings**.

**The approach (skip-gram with negative sampling):**
1. Treat the target word $t$ and a neighbouring context word $c$ as **positive examples**.
2. **Randomly sample** other words from the lexicon to get **negative examples**.
3. Use **logistic regression** to train a classifier to distinguish the two cases.
4. Use the learned weights as the embeddings.

**Self-supervision:** a word that actually occurs near *apricot* in the corpus **acts as the gold "correct answer"**. The labels come from the text itself, so there is **no need for human labels**, and any amount of raw text can be used. This idea goes back to neural language models (Bengio et al., 2003; Collobert et al., 2011).

word2vec is popular because it is **very fast to train**, the code is freely available, and its vectors work well."""),

("e", "Skip-gram classifier", "vec/skipgram-classifier", "75-79",
 "How does the skip-gram classifier compute the probability that a word c is a real context word of w?",
 r"""**Goal:** given a candidate pair such as (*apricot*, *jam*) or (*apricot*, *aardvark*), assign the probability $P(+ \mid w, c)$ that $c$ is a real context word of $w$, with $P(- \mid w, c) = 1 - P(+ \mid w, c)$.

**Intuition:** a word is likely to occur near the target if its **embedding is similar** to the target's. Similarity is measured by the **dot product**: $\text{Similarity}(w, c) \approx \mathbf{c} \cdot \mathbf{w}$.

**Turn it into a probability** with the sigmoid, since a dot product isn't a probability (and neither is cosine):

$$P(+ \mid w, c) = \sigma(\mathbf{c} \cdot \mathbf{w}) = \frac{1}{1 + \exp(-\mathbf{c} \cdot \mathbf{w})}$$

$$P(- \mid w, c) = \sigma(-\mathbf{c} \cdot \mathbf{w}) = \frac{1}{1 + \exp(\mathbf{c} \cdot \mathbf{w})}$$

**A whole window** of $L$ context words: assume independence and multiply:

$$P(+ \mid w, c_{1:L}) = \prod_{i=1}^{L} \sigma(\mathbf{c}_i \cdot \mathbf{w}), \qquad \log P(+ \mid w, c_{1:L}) = \sum_{i=1}^{L} \log \sigma(\mathbf{c}_i \cdot \mathbf{w})$$

So the classifier has **no parameters other than the embeddings**. To compute everything, we just need a vector for every word."""),

("e", "Skip-gram training data and negative sampling", "vec/negative-sampling", "82-83",
 "How are positive and negative training examples built for skip-gram with negative sampling?",
 r"""Take the sentence "...lemon, a [tablespoon of **apricot** jam, a] pinch..." with a **±2 word window** around the target *apricot*.

**Positive examples:** the target paired with each real context word:
(*apricot*, *tablespoon*), (*apricot*, *of*), (*apricot*, *jam*), (*apricot*, *a*).

**Negative examples:** for **each** positive example, take $k$ **noise words** sampled from the lexicon. With $k = 2$ that gives 8 negatives, e.g.

| positive | negatives |
|---|---|
| apricot / tablespoon | apricot / aardvark, apricot / seven |
| apricot / of | apricot / my, apricot / forever |
| apricot / jam | apricot / where, apricot / dear |
| apricot / a | apricot / coaxial, apricot / if |

The noise words are sampled **according to their frequency**, so common words like *my*, *where* and *if* appear often as negatives. In practice the frequencies are raised to a power below 1 (0.75 in the original word2vec) so that rare words are sampled a bit more often.

**Why negative sampling:** the classifier needs examples of both classes. Pairs that really co-occur are free from the corpus; random pairs are almost always non-neighbours. It avoids normalising over the whole vocabulary, which is why training is fast."""),

("e", "Skip-gram loss function", "vec/sgns-loss", "84-86",
 "What loss does skip-gram with negative sampling minimise for one target word?",
 r"""**Goal of learning:** adjust the embeddings to
- **maximise** the similarity of the target $w$ with its real context word $c_{pos}$, and
- **minimise** its similarity with the $k$ sampled noise words $c_{neg_1}, \dots, c_{neg_k}$.

For one target with one positive and $k$ negatives, the loss is the negative log probability of getting all labels right:

$$L_{CE} = -\log \left[ P(+ \mid w, c_{pos}) \prod_{i=1}^{k} P(- \mid w, c_{neg_i}) \right]$$

$$= -\left[ \log P(+ \mid w, c_{pos}) + \sum_{i=1}^{k} \log P(- \mid w, c_{neg_i}) \right]$$

$$= -\left[ \log \sigma(\mathbf{c}_{pos} \cdot \mathbf{w}) + \sum_{i=1}^{k} \log \sigma(-\mathbf{c}_{neg_i} \cdot \mathbf{w}) \right]$$

- The first term is small when $\mathbf{c}_{pos} \cdot \mathbf{w}$ is **large** (target and real neighbour similar).
- Each negative term is small when $\mathbf{c}_{neg} \cdot \mathbf{w}$ is **very negative** (target and noise word dissimilar).

This is the **cross-entropy loss** of logistic regression from Chapter 5, applied to $1 + k$ binary decisions. It is minimised with **stochastic gradient descent** over the whole training set."""),

("e", "Skip-gram gradient updates", "vec/sgns-gradients", "89-91",
 "What are the gradients and SGD update rules for the skip-gram loss?",
 r"""From

$$L_{CE} = -\left[\log \sigma(\mathbf{c}_{pos} \cdot \mathbf{w}) + \sum_{i=1}^{k} \log \sigma(-\mathbf{c}_{neg_i} \cdot \mathbf{w})\right]$$

the derivatives are:

$$\frac{\partial L_{CE}}{\partial \mathbf{c}_{pos}} = [\sigma(\mathbf{c}_{pos} \cdot \mathbf{w}) - 1]\, \mathbf{w}$$

$$\frac{\partial L_{CE}}{\partial \mathbf{c}_{neg}} = [\sigma(\mathbf{c}_{neg} \cdot \mathbf{w})]\, \mathbf{w}$$

$$\frac{\partial L_{CE}}{\partial \mathbf{w}} = [\sigma(\mathbf{c}_{pos} \cdot \mathbf{w}) - 1]\, \mathbf{c}_{pos} + \sum_{i=1}^{k} [\sigma(\mathbf{c}_{neg_i} \cdot \mathbf{w})]\, \mathbf{c}_{neg_i}$$

**SGD updates** (learning rate $\eta$):

$$\mathbf{c}_{pos}^{t+1} = \mathbf{c}_{pos}^{t} - \eta [\sigma(\mathbf{c}_{pos}^{t} \cdot \mathbf{w}^{t}) - 1]\, \mathbf{w}^{t}$$

$$\mathbf{c}_{neg}^{t+1} = \mathbf{c}_{neg}^{t} - \eta [\sigma(\mathbf{c}_{neg}^{t} \cdot \mathbf{w}^{t})]\, \mathbf{w}^{t}$$

**Interpretation:**
- $\sigma(\mathbf{c}_{pos} \cdot \mathbf{w}) - 1$ is negative, so $\mathbf{c}_{pos}$ moves **towards** $\mathbf{w}$, and $\mathbf{w}$ moves towards $\mathbf{c}_{pos}$.
- $\sigma(\mathbf{c}_{neg} \cdot \mathbf{w})$ is positive, so $\mathbf{c}_{neg}$ moves **away from** $\mathbf{w}$.
- The step is large when the model is wrong and small when it is already right: the same "(prediction − truth) × input" pattern as logistic regression."""),

("c", "Target embeddings vs context embeddings", "vec/w-and-c", "80, 90, 92-93",
 "Skip-gram learns two embedding matrices, W and C. What is the difference, and which one do we keep?",
 r"""Skip-gram with negative sampling learns **two vectors per word**:

- **Target embedding** (matrix $W$): the vector of the word when it is the **target** $w$.
- **Context embedding** (matrix $C$): the vector of the word when it appears as a **context** word $c$.

Each matrix has $|V|$ rows of dimension $d$. They are separate because a word's role as a target differs from its role as a context. Also, with a single matrix, a word would be its own best context ($\mathbf{w} \cdot \mathbf{w}$ is always large), which is not what we want.

**Training:** start both from random $d$-dimensional vectors. For each positive pair, move $\mathbf{w}$ (from $W$) and $\mathbf{c}_{pos}$ (from $C$) towards each other; push $\mathbf{w}$ and the negatives (from $C$) apart.

**After training, two common options:**
- **Add them:** represent word $i$ as $\mathbf{w}_i + \mathbf{c}_i$.
- **Keep only $W$:** throw away $C$ and use $\mathbf{w}_i$.

Either way, the classifier itself is thrown away. Only the embeddings are kept.

The **context window size** $L$ also affects the resulting embeddings, and it is often tuned on a development set."""),

("c", "Small vs large context windows", "vec/window-size", "95",
 "How does the context window size change what word embeddings capture?",
 r"""**Small windows (±2 words):** the nearest neighbours are **syntactically similar** words from the **same taxonomy**, i.e. words that could **replace** the target.
- Neighbours of *Hogwarts*: other fictional schools, such as *Sunnydale*, *Evernight*, *Blandings*.

**Large windows (±5 words):** the nearest neighbours are **related words from the same semantic field**, i.e. words that occur in the **same topic**.
- Neighbours of *Hogwarts*: the Harry Potter world, such as *Dumbledore*, *half-blood*, *Malfoy*.

**Why:** with a small window, the context is mostly the immediate grammatical environment ("studied at ___", "the ___ school"), which is shared by words of the same type. With a large window, the context includes the whole topic of the passage, which is shared by words that appear together.

| | Small window | Large window |
|---|---|---|
| Captures | **similarity** (substitutability) | **relatedness** (topic) |
| Neighbours of *Hogwarts* | Sunnydale, Evernight | Dumbledore, Malfoy |

So the window size $L$ is a **hyperparameter**: choose it according to the task, and tune it on a development set."""),

("e", "Analogies with the parallelogram method", "vec/parallelogram", "96-99",
 "How do word embeddings solve analogies like 'apple is to tree as grape is to ?'",
 r"""**The parallelogram model** (Rumelhart and Abrahamson, 1973): the relation between *apple* and *tree* is a **vector offset**, $\textit{tree} - \textit{apple}$. Adding the same offset to *grape* should land near the answer:

$$\textit{tree} - \textit{apple} + \textit{grape} \approx \textit{vine}$$

**General method** for $a : a^* :: b : b^*$:

$$\hat{b}^* = \operatorname{argmin}_{x}\; \text{distance}(x, \; a^* - a + b)$$

i.e. the word whose vector is **closest** to $a^* - a + b$, usually measured with cosine (so equivalently argmax cosine similarity), excluding the three input words. (The slide writes *argmax distance*; it should be argmin distance, or argmax similarity.)

It works with both **sparse** and **dense** embeddings (Turney and Littman, 2005; Mikolov et al., 2013). GloVe space shows clear structure, e.g. a consistent offset from countries to their capitals.

**Caveats:** it only seems to work for **frequent words, small distances and certain relations**: countries and capitals, or grammatical relations such as parts of speech. It fails for many others (Linzen, 2016; Gladkova et al., 2016; Ethayarajh et al., 2019). Understanding analogy in embeddings is still an open research area."""),
]

EVAL = [
("e", "Basic-level categories", "vec/basic-level", "16-18",
 "Between furniture, chair and rocking chair, why is 'chair' considered the basic level?",
 r"""Concept hierarchies have three levels:

- **Superordinate:** *furniture*
- **Basic:** *chair*, *lamp*, *table*
- **Subordinate:** *office chair*, *piano chair*, *rocking chair*, *desk lamp*, *coffee table*

The **basic level** is special psychologically. Basic-level things are "**human-sized**", and they come with a **cluster of interactional properties**:

- We know **how to interact** with a chair: we sit on it. For *furniture* there is no single action.
- Try to "imagine a furniture" without picturing a specific chair, table or bed: you can't. Superordinate categories have no common shape.

**Properties of basic-level categories:**
- distinctive actions are associated with them,
- they are **learned earliest** in childhood,
- their **names are shortest** (*chair* vs *rocking chair*),
- their **names are most frequent**.

**For NLP:** basic-level words are the most frequent ones in text, so their embeddings are the best estimated. People also naturally use basic-level terms in questions and descriptions, so a system that only knows the precise subordinate or the abstract superordinate term may misunderstand ordinary language."""),

("e", "Connotation and affective dimensions", "vec/connotation-vad", "19-20",
 "What is connotation, and how can a word's affective meaning be represented with valence, arousal and dominance?",
 r"""**Connotation** is the **affective meaning** of a word: the feeling attached to it, beyond what it denotes.
- Positive connotation: *happy*. Negative: *sad*.
- It can be subtle. *Copy*, *replica*, *reproduction* are positive or neutral; *fake*, *knockoff*, *forgery* are negative, although they denote nearly the same thing.
- **Evaluation** (sentiment) is part of it: *great*, *love* vs *terrible*, *hate*.

**Osgood et al. (1957)** found that words vary along **three affective dimensions**:
- **Valence:** the pleasantness of the stimulus.
- **Arousal:** the intensity of emotion it provokes.
- **Dominance:** the degree of control it exerts.

Values from the NRC VAD Lexicon (Mohammad, 2018), from 0 to 1:

| | High | Low |
|---|---|---|
| Valence | *love* 1.000, *happy* 1.000 | *toxic* 0.008, *nightmare* 0.005 |
| Arousal | *elated* 0.960, *frenzy* 0.965 | *mellow* 0.069, *napping* 0.046 |
| Dominance | *powerful* 0.991, *leadership* 0.983 | *weak* 0.045, *empty* 0.081 |

So each word's connotation becomes a **point in a 3-dimensional space**. This was an early form of the idea at the heart of this chapter: **meaning as a vector**."""),

("e", "Human word-similarity ratings", "vec/simlex", "11",
 "How do we get human judgements of word similarity, for example in SimLex-999, and what are they used for?",
 r"""We **ask people** to rate how similar two words are. **SimLex-999** (Hill et al., 2015) contains 999 word pairs rated for **similarity** on a scale from 0 to 10:

| word 1 | word 2 | similarity |
|---|---|---|
| vanish | disappear | 9.8 |
| behave | obey | 7.3 |
| belief | impression | 5.95 |
| muscle | bone | 3.65 |
| modest | flexible | 0.98 |
| hole | agreement | 0.3 |

SimLex deliberately measures **similarity, not relatedness**. Related but dissimilar pairs (like *coffee* and *cup*) get **low** scores.

**What it is used for: evaluating embeddings.**
1. For each pair, compute the **cosine** between the two word vectors.
2. Compare the model's ranking of pairs with the human ranking, usually with **Spearman correlation**.
3. A higher correlation means the embedding space better reflects human judgements.

This is an **intrinsic** evaluation: it tests the vectors directly, without a downstream task. Because SimLex separates similarity from relatedness, it penalises embeddings (e.g. trained with large windows) that put topically related words close together."""),

("e", "Diachronic embeddings and semantic change", "vec/semantic-change", "100",
 "How can word embeddings be used to study how word meanings change over time?",
 r"""**Method:** train **separate embeddings on text from different decades** and compare a word's neighbourhood across them.

Hamilton, Leskovec and Jurafsky (2016) used about **30 million books from 1850 to 1990** (Google Books data).

**What it shows:** a word's **nearest neighbours shift** as its meaning shifts. Classic examples from that work:
- *gay*: from neighbours like *cheerful*, *bright* in the 1900s to *homosexual*, *lesbian* in the 1990s,
- *broadcast*: from sowing seeds (*sow*, *seed*) to radio and television,
- *awful*: from "full of awe" (*solemn*, *majestic*) to "very bad" (*terrible*, *horrible*).

**A technical point:** embeddings trained separately are in **different coordinate systems**, so vectors from different decades can't be compared directly. The spaces must first be **aligned** (e.g. by a rotation), or one can compare the **lists of neighbours**.

**Why it matters:** it gives linguists and historians a quantitative tool. The study found statistical regularities: more frequent words change meaning more slowly, and more polysemous words change faster.

It also explains why a model trained on old text can misunderstand modern usage, and vice versa."""),

("e", "Cultural bias in embedding analogies", "vec/analogy-bias", "101",
 "What does it mean that word embeddings reflect cultural bias? What did the 'man is to computer programmer' study show?",
 r"""Bolukbasi et al. (2016) applied the **analogy (parallelogram) method** to word2vec embeddings trained on news text:

- "Paris : France :: Tokyo : x" gives *x* = *Japan*, a correct, factual relation.
- "father : doctor :: mother : x" gives *x* = **nurse**.
- "man : computer programmer :: woman : x" gives *x* = **homemaker**.

**Why it happens:** embeddings are learned from co-occurrence in human-written text. If the corpus more often associates women with nursing and homemaking and men with doctors and programmers, the vectors **encode those stereotypes** as directions in space. The model is not "wrong" about its data; the data reflects historical and cultural bias.

**Why it is harmful:** embeddings are used as components in real systems. A hiring tool that searches for programmers using embeddings could rank men's CVs higher. That is a **representational harm** that becomes an **allocational** one.

**Responses:**
- **debiasing** methods, e.g. identifying a gender direction and removing it from words that should be neutral (the paper's proposal), although later work showed bias often remains,
- auditing embeddings before use, and evaluating downstream systems per group."""),

("e", "Embeddings as a tool to measure historical stereotypes", "vec/historical-stereotypes", "102",
 "How did Garg et al. use embeddings to quantify 100 years of gender and ethnic stereotypes?",
 r"""Garg, Schiebinger, Jurafsky and Zou (2018) turned the bias in embeddings into a **measurement tool** for social science.

**Method:**
1. Train embeddings on text from each decade of the 20th century.
2. For each adjective, compute a **bias score**: how much closer it is to words for women (*she*, *woman*...) than to words for men, or to names typical of a given ethnicity.
3. Track how the scores change over decades.

**Findings:**
- **Competence adjectives** (*smart, wise, brilliant, resourceful, thoughtful, logical*) were **biased towards men**, a bias that **slowly decreased from 1960 to 1990**.
- **Dehumanising adjectives** (*barbaric, monstrous, bizarre*) were **biased towards Asians in the 1930s**, with the bias decreasing over the 20th century.
- The embedding-based results **matched old surveys** of stereotypes done in the 1930s.

**Why it matters:** the same property that makes embeddings dangerous in applications, faithfully absorbing the associations in text, makes them useful for **studying** society. Embeddings act as a record of the stereotypes present in the writing of each era."""),
]

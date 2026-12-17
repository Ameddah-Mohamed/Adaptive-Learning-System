"""Chapter 4 (Naive Bayes, text classification, sentiment) concept examples."""

CHAPTER = 4
PREFIX = "CONCEPT-NB"
SOURCE = "Chapter 04_Naive Bayes - Text Classification - SA (slides)"

TRAIN = [
("e", "Text classification", "nb/text-classification", "8, 10",
 "What is text classification, formally, and what are typical examples?",
 r"""**Definition.**
- **Input:** a document $d$ and a fixed set of classes $C = \{c_1, c_2, \dots, c_J\}$.
- **Output:** a predicted class $c \in C$.

**Typical tasks:**
- assigning subject categories, topics or genres (e.g. MeSH headings for medical articles),
- spam detection,
- authorship identification (who wrote this?),
- age or gender identification of the author,
- language identification,
- sentiment analysis (positive or negative review?).

**Supervised version:** we also have a training set of $m$ hand-labelled documents $(d_1, c_1), \dots, (d_m, c_m)$, and the output is a **learned classifier** $\gamma: d \to c$.

Many classifiers can play the role of $\gamma$: Naive Bayes, logistic regression, support vector machines, k-nearest neighbours, neural networks. This chapter uses **Naive Bayes** because it is simple and a strong baseline. Chapter 5 introduces logistic regression."""),

("e", "Classification below document level", "nb/sub-document-classification", "9",
 "Is classification only about whole documents? The slides mention classification below the document level.",
 r"""No. Many NLP problems are classification problems on **smaller units** than a document. The classes are different, but the setup (input, fixed set of classes, predicted label) is the same:

- **Period disambiguation:** is this period an end-of-sentence marker or part of a word like *Dr.* or *4.3*? Two classes.
- **Word tokenisation:** should this character be a word boundary or not?
- **Sentence tokenisation or sentence type:** where does a sentence end, and is it a question, statement or command?
- **Part-of-speech tagging:** for each word, which of the tags (noun, verb, adjective...) applies? This is classification of every token in context.

So the techniques of this chapter (features, a classifier, evaluation with precision and recall) apply far beyond spam and sentiment. Sentence segmentation in Chapter 2, for example, was described as "use rules or ML to classify a period": that is exactly this kind of classifier."""),

("c", "Hand-coded rules vs supervised learning", "nb/rules-vs-ml", "11-13",
 "For a spam filter, how do hand-coded rules compare with a supervised machine learning classifier?",
 r"""**Hand-coded rules** combine words or other features in if-then logic. Example spam rule:

> black-listed address OR ("dollars" AND "have been selected") OR "Without any cost" OR "Dear Winner"

- **Pro:** accuracy can be high if an expert refines the rules carefully. Transparent.
- **Con:** building and **maintaining** the rules is expensive. Spammers change wording, and each new trick needs a new rule.

**Supervised machine learning** learns the classifier from examples.

- **Input:** document $d$, classes $C$, and $m$ hand-labelled documents $(d_i, c_i)$.
- **Output:** a learned classifier $\gamma: d \to c$.
- Any classifier type can be used: Naive Bayes, logistic regression, SVMs, k-NN.
- **Pro:** adapts by retraining on new labelled data; weighs thousands of features automatically.
- **Con:** needs labelled data, and the result is less transparent.

In practice the two are combined. SpamAssassin, for instance, uses hand-designed features (regexes, "subject is all capitals") and lets a learned model weigh them."""),

("e", "Bag-of-words representation", "nb/bag-of-words", "15-17",
 "What is the bag-of-words representation, and what information does it throw away?",
 r"""A **bag of words** represents a document only by **which words occur and how often**, ignoring their order.

From a review like "I love this movie! It's sweet, but with satirical humor... I would recommend it to just about anyone. I've seen it several times...", we keep only counts:

| word | count |
|---|---|
| it | 6 |
| I | 5 |
| the | 4 |
| to | 3 |
| and | 3 |
| seen | 2 |
| sweet, whimsical, recommend, happy... | 1 |

The classifier $\gamma$ then maps this table of counts to a class.

**What is lost:**
- **Word order and syntax:** "the dog bit the man" and "the man bit the dog" are identical.
- **Negation scope:** in "not good", *good* still counts as a positive word unless handled specially.
- **Multiword expressions:** *New York* becomes *New* + *York*.

**Why it still works:** for many tasks, such as topic and sentiment, **which words appear** carries most of the signal. *Whimsical*, *recommend* and *great* say a lot about a review regardless of position. Naive Bayes is built on this representation."""),

("e", "Bayes' rule for classification", "nb/bayes-rule-map", "18-19",
 "How do we get from P(c|d) to the Naive Bayes decision rule? Why can we drop P(d)?",
 r"""We want the **most likely class given the document**, the *maximum a posteriori* (MAP) class:

$$c_{MAP} = \operatorname{argmax}_{c \in C} P(c \mid d)$$

$P(c \mid d)$ is hard to estimate directly, so we apply **Bayes' rule**:

$$P(c \mid d) = \frac{P(d \mid c)\, P(c)}{P(d)}$$

which gives

$$c_{MAP} = \operatorname{argmax}_{c \in C} \frac{P(d \mid c)\, P(c)}{P(d)} = \operatorname{argmax}_{c \in C} P(d \mid c)\, P(c)$$

**Why $P(d)$ can be dropped:** we compare classes for the **same** document. $P(d)$ is identical for every class, so dividing by it rescales all scores by the same factor and cannot change which class has the highest score. We no longer get a true probability, but the argmax is unchanged.

The remaining terms are easier to estimate from counts: $P(c)$ from how often each class occurs, and $P(d \mid c)$, once simplified by the Naive Bayes assumptions, from word frequencies within each class."""),

("c", "Likelihood vs prior", "nb/likelihood-vs-prior", "20, 22",
 "In the Naive Bayes rule argmax P(d|c) P(c), what is the difference between the likelihood and the prior?",
 r"""**Prior $P(c)$:** how likely the class is **before looking at the document**.
- Estimated as the relative frequency of the class among training documents: $\hat{P}(c_j) = N_{c_j} / N_{total}$.
- Example: if 3 of 5 training reviews are negative, $P(-) = 3/5$.
- It answers: "how often does this class occur?"

**Likelihood $P(d \mid c)$:** how probable **this particular document** is if it came from class $c$.
- The document is represented by features: $P(x_1, x_2, \dots, x_n \mid c)$.
- Example: how likely are the words *predictable*, *no*, *fun* in a negative review?
- It answers: "how well does the document's content fit the class?"

**How they combine:** the decision multiplies them. A class can win thanks to a strong prior (it is very common) or a strong likelihood (the words fit it well).

**Why the likelihood needs simplifying:** estimated directly, $P(x_1, \dots, x_n \mid c)$ needs $O(|X|^n \cdot |C|)$ parameters, one for every possible combination of features. That would need an impossibly large training set, hence the Naive Bayes independence assumptions."""),

("e", "Naive Bayes as a generative model", "nb/generative", "21",
 "Why is Naive Bayes called a generative model?",
 r"""Because its equation can be read as a **story of how a document is generated**:

1. **First a class is sampled** from the prior $P(c)$. For example: "this review will be positive".
2. **Then the words are generated** by sampling from $P(d \mid c)$, i.e. under the Naive Bayes assumptions, each word independently from $P(w \mid c)$.

We could actually run this process and produce artificial documents, or at least their word counts. They would be word salad, since order is ignored, but with the right class-specific vocabulary.

To classify, we **invert the story** with Bayes' rule: given the words we see, which class most probably generated them?

$$c_{NB} = \operatorname{argmax}_c P(c) \prod_i P(w_i \mid c)$$

**Contrast:** a **discriminative** model, such as logistic regression in Chapter 5, models $P(c \mid d)$ directly. It learns which features *separate* the classes, without modelling how documents are produced."""),

("c", "Bag-of-words assumption vs conditional independence", "nb/two-assumptions", "22-23",
 "Multinomial Naive Bayes makes two independence assumptions. What is each one, and how are they different?",
 r"""Both simplify the likelihood $P(x_1, \dots, x_n \mid c)$, which is impossible to estimate directly. They make different simplifications.

**1. Bag-of-words assumption: position doesn't matter.**
- A word has the same probability wherever it appears in the document.
- So we need only one distribution $P(w \mid c)$ per class, not one per position.
- This is about **order**: "great, not boring" and "boring, not great" look the same.

**2. Conditional independence: features are independent given the class.**

$$P(x_1, \dots, x_n \mid c) = P(x_1 \mid c) \cdot P(x_2 \mid c) \cdots P(x_n \mid c)$$

- Knowing that the review contains *great* tells us nothing more about whether it contains *amazing*, once we know it is positive.
- This is about **co-occurrence**. In reality the assumption is false: words strongly influence each other. That is why the model is called "naive".

**Together** they give

$$c_{NB} = \operatorname{argmax}_{c_j} P(c_j) \prod_{i \in positions} P(w_i \mid c_j)$$

with only $|V| \cdot |C|$ word parameters plus the priors."""),

("e", "Naive Bayes in log space", "nb/log-space-linear", "26-27",
 "Why do we compute Naive Bayes in log space, and why does that make it a linear classifier?",
 r"""**The problem:** the score multiplies many small probabilities, like $.0006 \times .0007 \times .0009 \times .01 \times .5 \times .000008 \dots$ With hundreds of words, the product becomes too small to represent and **underflows** to 0.

**The fix:** use $\log(ab) = \log a + \log b$ and **sum log probabilities** instead:

$$c_{NB} = \operatorname{argmax}_{c_j \in C} \left[ \log P(c_j) + \sum_{i \in positions} \log P(x_i \mid c_j) \right]$$

**It doesn't change the decision:** log is monotonically increasing, so the class with the highest probability also has the highest log probability.

**Why it is linear:** for each class, the score is a constant (the log prior) plus a **sum of weights**, one per word token. If $f_w$ is the count of word $w$ in the document, the score is

$$\log P(c) + \sum_w f_w \log P(w \mid c)$$

which is a **linear function of the feature counts**. Naive Bayes picks the class with the largest of these linear scores, so it is a **linear classifier**, like logistic regression in Chapter 5. The two differ in how the weights are learned."""),

("e", "Training Naive Bayes with maximum likelihood", "nb/mle-training", "29-30, 33",
 "How do we estimate the parameters of a multinomial Naive Bayes classifier from training data?",
 r"""With **maximum likelihood estimates**, i.e. relative frequencies in the training data.

**Prior:** the fraction of training documents in each class:

$$\hat{P}(c_j) = \frac{N_{c_j}}{N_{total}}$$

**Likelihood of each word given the class:**

$$\hat{P}(w_i \mid c_j) = \frac{count(w_i, c_j)}{\sum_{w \in V} count(w, c_j)}$$

This is the fraction of all word tokens in class $c_j$'s documents that are $w_i$.

**The "mega-document" trick:** concatenate all training documents of class $c_j$ into one big text, $Text_j$. Then $\hat{P}(w_i \mid c_j)$ is just the frequency of $w_i$ in that mega-document.

**The vocabulary $V$** is the union of all word types across all classes, so every class has a probability for every word, even words it never contained.

**Algorithm:** extract $V$; for each class, compute the prior and build $Text_j$; for each word $w_k$, count its occurrences $n_k$ in $Text_j$. In practice the counts are smoothed, $\frac{n_k + \alpha}{n + \alpha |V|}$, because the raw MLE gives zeros."""),

("e", "Zero probabilities and Laplace smoothing in Naive Bayes", "nb/laplace", "31-32",
 "Why does Naive Bayes need add-one smoothing? What goes wrong with plain maximum likelihood?",
 r"""**The problem:** suppose no positive training document contains *fantastic*. Then

$$\hat{P}(\text{fantastic} \mid +) = \frac{0}{\sum_w count(w, +)} = 0$$

Because Naive Bayes **multiplies** the word probabilities, a single zero makes the whole product 0. A test review full of positive words would get probability 0 for the positive class just because it contains *fantastic*. **Zero probabilities cannot be conditioned away, no matter the other evidence.** In log space it is even worse: $\log 0 = -\infty$.

**Laplace (add-one) smoothing:** add 1 to every count:

$$\hat{P}(w_i \mid c) = \frac{count(w_i, c) + 1}{\sum_{w \in V} (count(w, c) + 1)} = \frac{count(w_i, c) + 1}{\left(\sum_{w \in V} count(w, c)\right) + |V|}$$

- Every word in the vocabulary now has a small non-zero probability in every class.
- The denominator grows by $|V|$, since we added 1 for each of the $|V|$ word types, so the probabilities still sum to 1.

Add-one smoothing works poorly for language models (Chapter 3), but it is fine and commonly used for Naive Bayes text classification."""),

("c", "Add-one vs add-alpha smoothing", "nb/add-alpha", "33",
 "The Naive Bayes learning algorithm has an alpha in the smoothing formula. How is add-alpha different from add-one?",
 r"""The general smoothed estimate is

$$P(w_k \mid c_j) = \frac{n_k + \alpha}{n + \alpha |V|}$$

where $n_k$ is the count of $w_k$ in class $c_j$'s mega-document and $n$ is that document's total number of tokens.

**Add-one (Laplace):** $\alpha = 1$.
- Simple and standard.
- Can move too much probability mass to unseen words when the vocabulary is large compared with the class's data.

**Add-$\alpha$:** any $\alpha > 0$, often less than 1 (e.g. 0.1 or 0.5).
- Smaller $\alpha$ stays closer to the observed frequencies; larger $\alpha$ pulls every word towards uniform.
- **$\alpha$ is a hyperparameter**: it is not learned from the training counts, but **tuned on a development set**, picking the value that gives the best dev accuracy or F1.

Both keep every probability above zero and both distributions sum to 1 (the denominator adds $\alpha$ for each of the $|V|$ words). The difference is only how strongly the counts are flattened."""),

("e", "Unknown words in Naive Bayes", "nb/unknown-words", "34",
 "How does Naive Bayes deal with words in a test document that were never seen in training?",
 r"""It **ignores them**:

- remove them from the test document,
- pretend they weren't there,
- include no probability for them at all, in any class.

**Why this is safe:** an unknown word would contribute the same (or no) information to every class. Leaving it out changes all class scores equally, so the comparison between classes is unaffected.

**Why not build an "unknown word" model**, giving `<UNK>` a probability in each class? Because it **doesn't help**: knowing which class tends to contain more unknown words is generally not useful for deciding the class.

**Don't confuse this with smoothing.** Smoothing handles words that **are** in the vocabulary $V$ (seen in some class) but have a zero count **in a particular class**: *fantastic* seen in negative reviews only. Unknown words are those **not in $V$ at all**.

In the worked sentiment example, *with* in "predictable with no fun" never occurs in training, so it is simply dropped."""),

("e", "Stop words", "nb/stop-words", "35",
 "Should we remove stop words before training a Naive Bayes classifier?",
 r"""**What stop words are:** very frequent words like *the* and *a*. A stop list is typically built by sorting the vocabulary by frequency in the training set and taking the top 10 or 50 words. They are then removed from both training and test documents, as if they had never been there.

**The idea:** these words appear in every class, so they seem to carry no information and only add noise.

**In practice, removing them usually doesn't help.** So most Naive Bayes systems **use all the words** and no stop list.

Reasons:
- Naive Bayes is already **robust to irrelevant features**. A word with similar probability in every class contributes almost the same amount to each class score, so it barely affects the decision.
- Some "stop words" do carry signal. *Not*, *no* and *but* matter for sentiment; pronouns like *I* or *we* help authorship and gender identification.

Stop-word removal remains common in other settings, such as information retrieval indexes, mainly to save space."""),

("e", "Worked Naive Bayes sentiment example", "nb/worked-example", "37-38",
 "Can you walk me through the worked Naive Bayes sentiment example with 'predictable with no fun'?",
 r"""**Training set:** 3 negative reviews (*just plain boring*; *entirely predictable and lacks energy*; *no surprises and very few laughs*), 2 positive (*very powerful*; *the most fun film of the summer*). **Test:** *predictable with no fun*.

**1. Priors:** $P(-) = 3/5$, $P(+) = 2/5$.

**2. Drop unknown words:** *with* isn't in the training vocabulary.

**3. Likelihoods with add-one smoothing.** The negative class has 14 tokens, the positive class 9, and $|V| = 20$:

| word | $P(w \mid -)$ | $P(w \mid +)$ |
|---|---|---|
| predictable | $(1+1)/(14+20)$ | $(0+1)/(9+20)$ |
| no | $(1+1)/34$ | $(0+1)/29$ |
| fun | $(0+1)/34$ | $(1+1)/29$ |

**4. Score:**

$$P(-)P(S \mid -) = \frac{3}{5} \times \frac{2 \times 2 \times 1}{34^3} = 6.1 \times 10^{-5}$$

$$P(+)P(S \mid +) = \frac{2}{5} \times \frac{1 \times 1 \times 2}{29^3} = 3.2 \times 10^{-5}$$

**Prediction: negative.** Two of the three words point to negative, and the prior also favours negative."""),

("c", "Multinomial vs binary Naive Bayes", "nb/binary-nb", "39-41",
 "What is binary Naive Bayes and how does it differ from standard multinomial Naive Bayes?",
 r"""**Multinomial NB** uses word **frequencies**: if *great* occurs 5 times in a document, it contributes 5 times.

**Binary (multinomial) NB** **clips the counts at 1** within each document: it records whether a word **occurs**, not how often.

**Why:** for tasks like sentiment analysis, **occurrence matters more than frequency**. That *fantastic* appears tells us a lot; that it appears 5 times doesn't tell us much more. Repetitions can also let one word dominate a document's score.

**Algorithm differences** (everything else is the same):
- **Training:** for each document, **remove duplicate words** (keep one instance of each type) **before** concatenating the documents into the class mega-document.
- **Testing:** remove duplicate words from the test document, then apply the usual rule $c_{NB} = \operatorname{argmax}_{c_j} P(c_j) \prod_i P(w_i \mid c_j)$.

| | Multinomial NB | Binary NB |
|---|---|---|
| Count of a word in one document | its frequency | 0 or 1 |
| Count in the class mega-document | total occurrences | number of documents containing it |
| Typical use | topic classification | sentiment analysis |"""),

("e", "Binarisation is within-document", "nb/binarisation-example", "42",
 "In binary Naive Bayes, why can a word's count still be 2 after binarisation?",
 r"""Because binarisation happens **inside each document**, before documents are combined.

The slides' four documents:
- − *it was pathetic the worst part was the boxing scenes*
- − *no plot twists or great scenes*
- \+ *and satire and great plot twists*
- \+ *great scenes great film*

After removing duplicates **within each document**:
- *was* and *the* appear once in document 1, not twice.
- *and* appears once in document 3.
- *great* appears once in document 4.

Class counts before and after:

| word | NB + | NB − | Binary + | Binary − |
|---|---|---|---|---|
| great | 3 | 1 | **2** | 1 |
| and | 2 | 0 | 1 | 0 |
| scenes | 1 | 2 | 1 | **2** |
| the | 0 | 2 | 0 | 1 |

*great* still has a binary count of **2** in the positive class because it occurs in **two different positive documents**. Likewise *scenes* occurs in two negative documents.

So the binary count of a word in a class is **the number of that class's documents that contain it**, not 0 or 1."""),

("e", "Handling negation in sentiment", "nb/negation", "43-44",
 "How can a bag-of-words sentiment classifier deal with negation like 'didn't like'?",
 r"""**The problem:** negation changes polarity, but a bag of words just sees *like*.
- "I really like this movie" vs "I really **don't** like this movie": positive becomes negative.
- It also works the other way: "**Don't** dismiss this film", "**Doesn't** let us get bored" are rather positive.

**Simple baseline:** add the prefix `NOT_` to every word after a negation token (*n't*, *not*, *no*, *never*) **until the next punctuation mark**:

```
didn't like this movie , but I
didn't NOT_like NOT_this NOT_movie , but I
```

**Why it works:** the new tokens are ordinary features for Naive Bayes.
- `NOT_like` and `NOT_recommend` occur more in negative reviews and become **negative cues**.
- `NOT_bored` and `NOT_dismiss` acquire **positive associations**.

The comma stops the scope, so *but I* is unaffected.

This simple trick works quite well in practice. The exact scope of a negation is better found with **syntactic parsing**, but that is much more work."""),

("c", "Lexicon features vs all-word features", "nb/lexicon-features", "45, 48",
 "When should a sentiment classifier use lexicon features instead of individual word features?",
 r"""**All-word features (standard NB):** every vocabulary word is a separate feature with its own $P(w \mid c)$.
- **Pro:** captures fine-grained, domain-specific cues. Usually the most accurate option when there is enough labelled data.
- **Con:** many parameters. With little data, most words are rare and their estimates are poor.

**Lexicon features:** use a **sentiment lexicon** (pre-built word lists annotated as positive or negative, such as MPQA or the General Inquirer) and add features like
- "this word occurs in the positive lexicon",
- "this word occurs in the negative lexicon".

Now every positive word (*good*, *great*, *beautiful*, *wonderful*) increments the **same** feature.

| | All words | Lexicon (1-2 features) |
|---|---|---|
| Parameters | $|V|$ per class | a handful |
| Needs | plenty of representative labelled data | a good lexicon |
| Best when | data is plentiful | data is **sparse or unrepresentative** of the test set |

Using only 1-2 features isn't as good as using all the words. But when training data is scarce, these **dense** features pool evidence across many rare words, and that can improve performance."""),

("e", "Naive Bayes for spam filtering", "nb/spam-features", "49",
 "How is Naive Bayes used for spam filtering, and what kind of features does SpamAssassin use?",
 r"""Features in Naive Bayes can express **any property** of the input, not just individual words. Spam filtering uses this freedom.

Instead of (or in addition to) all individual words, a common solution is to **predefine likely sets of words or phrases** as features, combined with **non-linguistic features**.

SpamAssassin examples:
- mentions millions of dollars, detected with a regular expression for amounts like NN,NNN,NNN.NN,
- the From: address starts with many numbers,
- the subject line is all capitals,
- the HTML has a low ratio of text to image area (not linguistic at all),
- phrases like "One hundred percent guaranteed",
- claims that you can be removed from the mailing list.

Each feature fires or not, and Naive Bayes learns from labelled spam and non-spam emails how strongly each one indicates spam.

This combines the two approaches from the start of the chapter: **expert knowledge in the features**, and **machine learning to weigh them**."""),

("e", "Naive Bayes and language modelling", "nb/class-unigram-lm", "53-55",
 "The slides say each Naive Bayes class is a unigram language model. What does that mean?",
 r"""If Naive Bayes uses **only word features** and **all the words** of the text, then each class $c$ defines a probability for every word, $P(w \mid c)$, and a sentence probability

$$P(s \mid c) = \prod_{i \in positions} P(w_i \mid c)$$

That is exactly a **unigram language model**, one per class.

The slides' example, $s$ = *I love this fun film*:

| | I | love | this | fun | film |
|---|---|---|---|---|---|
| pos | 0.1 | 0.1 | 0.01 | 0.05 | 0.1 |
| neg | 0.2 | 0.001 | 0.01 | 0.005 | 0.1 |

- $P(s \mid pos) = 0.1 \times 0.1 \times 0.01 \times 0.05 \times 0.1 = 5 \times 10^{-7}$
- $P(s \mid neg) = 0.2 \times 0.001 \times 0.01 \times 0.005 \times 0.1 = 1 \times 10^{-9}$

So the positive LM assigns the sentence a higher probability.

**Caveat:** this is only the **likelihood**. Naive Bayes also multiplies in the prior $P(c)$, which could change the decision if one class is much more frequent. Classification is then "which class's language model better explains this text?"."""),

("e", "Strengths of Naive Bayes", "nb/strengths", "51",
 "If the independence assumption is wrong, why is Naive Bayes still used? What are its strengths?",
 r"""The slides' summary: **Naive Bayes is not so naive.**

- **Very fast, with low storage requirements.** Training is one pass of counting; prediction is a sum of log probabilities.
- **Works well with very small amounts of training data.** Few parameters, and each one is a simple relative frequency.
- **Robust to irrelevant features.** A word with similar probability in every class adds nearly the same amount to each score, so it barely affects the decision.
- **Very good in domains with many equally important features**, such as text, where evidence is spread over many words.
- **Optimal if the independence assumptions hold.**

**Why it works despite the false assumption:** for classification we only need the **correct class to get the highest score**, not accurate probabilities. Errors from ignoring word correlations often affect all classes similarly.

**Its place:** a **good, dependable baseline** for text classification. Classifiers such as logistic regression (Chapter 5) usually give better accuracy, especially with correlated features and more data."""),

("e", "Confusion matrix", "nb/confusion-matrix", "57-58",
 "What is a confusion matrix and how are precision, recall and accuracy read from it?",
 r"""To evaluate a binary classifier we need, for each item, **what the system said** and **what it should have said** (the human **gold label**). The confusion matrix crosses the two:

| | gold positive | gold negative |
|---|---|---|
| **system positive** | true positive (tp) | false positive (fp) |
| **system negative** | false negative (fn) | true negative (tn) |

From it:

- **Precision** $= \frac{tp}{tp + fp}$: of the items the system labelled positive, the share that really are positive. Read **along the system-positive row**.
- **Recall** $= \frac{tp}{tp + fn}$: of the truly positive items, the share the system found. Read **down the gold-positive column**.
- **Accuracy** $= \frac{tp + tn}{tp + fp + tn + fn}$: the share of all items labelled correctly.

Example: "Is this email spam?" A false positive is a real email sent to the spam folder; a false negative is spam that reaches the inbox.

For more than two classes the matrix becomes $k \times k$, and precision and recall are computed per class."""),

("c", "Accuracy vs precision and recall", "nb/accuracy-vs-pr", "59-62",
 "Why don't we just use accuracy to evaluate classifiers? What's wrong with it?",
 r"""**Accuracy fails with imbalanced classes.**

The slides' example: among 1,000,000 social media posts, **100** are about Delicious Pie Company and 999,900 are not. Take a useless classifier that says **"not about pie" for every post**:

- 999,900 true negatives, 100 false negatives, 0 true positives.
- **Accuracy** $= 999{,}900 / 1{,}000{,}000 = 99.99\%$.

It looks excellent, yet it **never finds a single pie post**, which was the whole goal.

**Precision and recall are not fooled:**
- **Recall** $= \frac{tp}{tp + fn} = \frac{0}{0 + 100} = 0$.
- **Precision** $= \frac{tp}{tp + fp} = \frac{0}{0}$: undefined, since it never says "yes".

| | Accuracy | Precision and recall |
|---|---|---|
| Counts true negatives | yes, and they dominate | no |
| Focus | all items | **true positives**: the things we're looking for |

Precision is the percentage of selected items that are correct; recall is the percentage of correct items that are selected. That is why they, and F1, are standard for tasks where the interesting class is rare."""),

("e", "F1 measure", "nb/f1", "63",
 "What is the F1 measure and why is it the harmonic mean instead of the ordinary average?",
 r"""**F1** combines precision $P$ and recall $R$ into one number:

$$F_1 = \frac{2PR}{P + R}$$

This is the **harmonic mean** of $P$ and $R$.

**Why not the arithmetic mean?** The harmonic mean is **pulled towards the lower value**, so a system cannot score well by maximising one measure and neglecting the other.

Example: a classifier that labels **everything** positive has $R = 1.0$, and suppose $P = 0.02$.
- Arithmetic mean: $(1.0 + 0.02)/2 = 0.51$, which looks decent.
- F1: $\frac{2 \times 1.0 \times 0.02}{1.0 + 0.02} \approx 0.039$, which correctly says it is bad.

F1 is high only when **both** precision and recall are high. When they are equal, F1 equals them: $P = R = 0.8$ gives $F_1 = 0.8$.

The "1" means precision and recall are weighted equally. The general $F_\beta$ weights recall $\beta$ times as much as precision."""),

("e", "Precision and recall with more than two classes", "nb/multiclass-pr", "64",
 "How do we compute precision and recall when there are more than two classes?",
 r"""We compute them **per class**, from a $k \times k$ confusion matrix (rows: system output, columns: gold labels).

The slides' 3-way email task:

| system \ gold | urgent | normal | spam |
|---|---|---|---|
| **urgent** | 8 | 10 | 1 |
| **normal** | 5 | 60 | 50 |
| **spam** | 3 | 30 | 200 |

**Precision of a class:** the diagonal cell divided by its **row** total (everything the system put in that class).
- $P_{urgent} = 8/(8+10+1) = 0.42$
- $P_{normal} = 60/(5+60+50) = 0.52$
- $P_{spam} = 200/(3+30+200) = 0.86$

**Recall of a class:** the diagonal cell divided by its **column** total (everything that truly belongs to that class).
- $R_{urgent} = 8/(8+5+3) = 0.50$
- $R_{normal} = 60/(10+60+30) = 0.60$
- $R_{spam} = 200/(1+50+200) = 0.80$

Off-diagonal cells show *which* classes get confused, e.g. 50 spam emails labelled normal. The per-class values are then combined by **micro** or **macro** averaging."""),

("c", "Microaveraging vs macroaveraging", "nb/micro-vs-macro", "65-66",
 "What is the difference between microaveraging and macroaveraging precision?",
 r"""Both combine per-class results into one number, in different ways.

**Macroaveraging:** compute the metric **for each class**, then take the **plain average**.
- Slides: $P_{urgent} = .42$, $P_{normal} = .52$, $P_{spam} = .86$.
- Macro precision $= (.42 + .52 + .86)/3 = .60$.

**Microaveraging:** **pool the counts** of all classes into one binary confusion matrix, then compute the metric once.
- Pooled: $tp = 8 + 60 + 200 = 268$ and $fp = 11 + 55 + 33 = 99$.
- Micro precision $= 268 / (268 + 99) = .73$.

| | Micro | Macro |
|---|---|---|
| Each class weighted by | its size (number of items) | equally |
| Dominated by | the most frequent class (here spam) | no class |
| Use when | overall item-level performance matters | **performance on every class matters equally** |

Here micro (.73) is higher than macro (.60) because the large spam class has the best precision. Macroaveraging reveals that the small urgent class does much worse."""),

("e", "Representational harms in classification", "nb/representational-harms", "68-69",
 "What are representational harms in text classification? Is there a concrete example?",
 r"""Classifiers, like any NLP system and whatever the algorithm, can cause harm. **Representational harms** are caused by a system that **demeans a social group**, for example by perpetuating negative stereotypes about it.

**Example: Kiritchenko and Mohammad (2018).**
- They tested **200 sentiment analysis systems** on pairs of sentences that were **identical except for a name**, either a common African American name or a common European American name: "I talked to **Shaniqua** yesterday" vs "I talked to **Stephanie** yesterday".
- **Result:** systems assigned **lower sentiment and more negative emotion** to sentences with African American names.

The sentences say nothing positive or negative about anyone. The difference comes entirely from **associations the systems learned from their training data**.

**Downstream harm:**
- it perpetuates stereotypes about African Americans,
- African Americans are treated differently by tools that use sentiment analysis, which is widely used in marketing research, mental health studies and more.

This is why systems should be evaluated not only for accuracy but also on **controlled tests** like these name-swap pairs."""),

("e", "Causes of harm in classification", "nb/harm-causes", "72",
 "Where do harms in text classifiers come from, and can they be fixed?",
 r"""**Causes:**
- **The data:** NLP systems learn, and often **amplify**, biases present in their training data. If a group is described negatively more often in the corpus, the model learns that association.
- **The labels:** annotators bring their own judgements. Dialect may be labelled "toxic" more often, for example.
- **The algorithm:** what the model is trained to optimise. Maximising overall accuracy can sacrifice performance on small groups.

**Prevalence:** these are not Naive Bayes problems. The same issues occur **throughout NLP, including large language models**.

**Solutions:** there are **no general mitigations**. But:
- harm mitigation is an active research area,
- there are **standard benchmarks and tools** to *measure* some harms (e.g. name-swap tests, disaggregated accuracy per dialect or group),
- documenting data (datasheets, Chapter 2) helps identify where problems may come from.

The practical lesson: evaluate classifiers not only on aggregate accuracy, but also **per group and per variety of language**, before deploying them."""),
]

EVAL = [
("e", "Authorship attribution: the Federalist papers", "nb/federalist", "5, 18",
 "What is the Federalist papers story and why is it mentioned in a chapter on Naive Bayes?",
 r"""**The story:** in 1787-1788, Alexander Hamilton, James Madison and John Jay wrote anonymous essays to convince New York to ratify the U.S. Constitution. The **authorship of 12 of the essays was disputed** between Hamilton and Madison.

**The solution:** in 1963-1964, **Mosteller and Wallace** settled the question using **Bayesian methods**. It was the first application of Bayesian inference to text classification. They modelled how often each author used particular function words (like *upon*, *while* and *whilst*) and computed which author more probably produced each disputed essay. The evidence pointed strongly to Madison.

**Why it matters here:**
- It is a classic example of **authorship identification**, one of the standard text classification tasks.
- It shows the **Bayesian idea** behind Naive Bayes: choose the class (here, the author) with the highest posterior, computed from the prior and the likelihood of the observed words.
- It shows that **frequent, "uninteresting" words** can carry a strong signal. Style lives in function words, which is another reason not to throw away stop words."""),

("e", "Language identification with Naive Bayes", "nb/language-id", "50",
 "How is Naive Bayes used for language identification, and what features work best?",
 r"""**The task:** determine which language a piece of text is written in. It is often the first step of an NLP pipeline.

**Features: character n-grams**, not words. They work very well:
- 2-grams like *zw*, 3-grams like *nya*, 4-grams like *ie z* or *thei*,
- or, even simpler, **byte n-grams**.

Why characters? Each language has characteristic letter sequences and spelling patterns. They appear even in very short texts, and they don't require tokenising a language you haven't identified yet.

**Training data:** multilingual text such as Wikipedia (Lui and Baldwin, 2011, used Wikipedia in 68 languages) or newswire.

**Important:** train on **many varieties of each language**: regional and social varieties of English such as African American English or Indian English, for example. Otherwise the classifier works well for the "standard" variety and **misidentifies** text written by other groups as "not English". That is a documented performance disparity, and since language ID comes first in the pipeline, those writers' text may be dropped from everything downstream."""),

("c", "MPQA lexicon vs General Inquirer", "nb/lexicons", "46-47",
 "What are the MPQA Subjectivity lexicon and the General Inquirer, and how do they differ?",
 r"""Both are **sentiment lexicons**: pre-built word lists annotated for polarity, used when there isn't enough labelled data to learn sentiment from scratch.

**MPQA Subjectivity Cues Lexicon** (Multi-Perspective QA)
- 6,885 words from 8,221 lemmas.
- 2,718 positive and 4,912 negative.
- Each entry is annotated for **intensity**: strong or weak.
- Positive: *admirable, beautiful, confident, dazzling, ecstatic, favor, glee, great*. Negative: *awful, bad, bias, catastrophe, cheat, deny, envious, foul, harsh, hate*.

**The General Inquirer**
- Positiv (1,915 words) and Negativ (2,291 words).
- Many **other categories** too: Strong vs Weak, Active vs Passive, Overstated vs Understated, Pleasure, Pain, Virtue, Vice, Motivation, Cognitive Orientation...
- Free for research use; downloadable as a spreadsheet.

| | MPQA | General Inquirer |
|---|---|---|
| Focus | subjectivity and polarity | broad content analysis |
| Extra annotation | strong/weak intensity | dozens of semantic and psychological categories |

In a classifier, either one is used the same way: add features that count how many words of the text are in the positive and negative lists."""),

("e", "Censorship harms in toxicity detection", "nb/toxicity-censorship", "70",
 "How can toxicity classifiers end up censoring the groups they are supposed to protect?",
 r"""**Toxicity detection** classifies text as hate speech, abuse, harassment or other toxic language. It is widely used for **online content moderation**.

**The problem:** these classifiers **incorrectly flag non-toxic sentences that simply mention minority identities**. Studies found this for:
- sentences mentioning **women** (Park et al., 2018),
- sentences mentioning **disabled people**, e.g. containing the word *blind* (Hutchinson et al., 2020).

The classifier has learned that these identity words often appear in toxic training examples, since they are frequent *targets* of abuse, so it treats the words themselves as toxic.

**Downstream harms:**
- **censorship** of speech by disabled people and other groups,
- their speech becomes **less visible** online,
- writers may be **nudged to avoid these words**, making people less likely to write about themselves or their communities.

So a tool meant to protect these groups ends up silencing them. It is a clear case of a classifier that is accurate on average but harmful for specific groups, and it illustrates why per-group evaluation matters."""),

("e", "Performance disparities across languages and varieties", "nb/performance-disparities", "71",
 "What are performance disparities in text classification?",
 r"""A performance disparity occurs when a classifier **works well for some groups of users or texts and badly for others**.

**Two sources:**

1. **Across languages.** Text classifiers perform worse on many of the world's languages because of **lack of data or labels**. Most labelled datasets are in English and a few other high-resource languages.

2. **Across varieties of the same language.** Even for English, classifiers perform worse on **non-standard varieties**.
   - Example task: **language identification** ("Is this post in English?"), often the first step of an NLP pipeline.
   - English detection performs worse for African American writers (Blodgett and O'Connor, 2017) and writers from India (Jurgens et al., 2017).

**Why it is serious:** if language ID wrongly says "not English", the post is **dropped before any later processing**: sentiment analysis, search, moderation. Those writers become invisible to every downstream system.

**Remedy:** train on **many varieties of each language**, and evaluate accuracy **separately per variety**, not only in aggregate."""),

("e", "Topic classification of medical articles", "nb/mesh-topics", "7-8",
 "The slides show a MEDLINE article with MeSH categories. What kind of classification task is that?",
 r"""It is **topic (subject category) classification**: assigning a document to one or more categories from a predefined set.

**MeSH** (Medical Subject Headings) is a controlled hierarchy of subject categories used to index the MEDLINE database of biomedical articles. Example categories: *Antagonists and Inhibitors*, *Blood Supply*, *Chemistry*, *Drug Therapy*, *Embryology*, *Epidemiology*...

**What makes it different from spam or sentiment:**
- **Many classes**, not two. Evaluation needs per-class precision and recall, combined by micro- or macro-averaging.
- Often **multi-label**: one article can be about both *Drug Therapy* and *Epidemiology*. A common approach is one binary classifier per category.
- The classes are organised in a **hierarchy**, so an error between sibling categories is less serious than one between distant branches.

**Why it matters:** indexing millions of articles by hand is slow and expensive. Automatic classification lets researchers find relevant literature by subject.

Bag-of-words Naive Bayes is a natural baseline here, since topic is largely determined by which content words occur (*receptor*, *dose*, *prevalence*...)."""),
]

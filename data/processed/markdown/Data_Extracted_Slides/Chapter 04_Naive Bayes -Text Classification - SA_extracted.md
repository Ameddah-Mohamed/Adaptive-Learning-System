---
Chapter: 04
Topic: Chapter 04 Naive Bayes -Text Classification - SA
Source_Type: Lecture_Slides
Linked_File: Chapter 04_Naive Bayes -Text Classification - SA.pdf
Pages: 74
Extraction: marker-1.10.1 force_ocr + llm(gemini)
---

<!-- Page 1 -->

## **Natural Language Processing**

## Prof. Ahmed Guessoum The National Higher School of AI

**Chapter 4**

# Naïve Bayes, Text Classification & Sentiment Analysis

<!-- Page 2 -->

## The Task of Text Classification

<!-- Page 3 -->

### Classification

- Classification lies at the heart of both human and machine intelligence.
  - Deciding what letter, word, or image has been presented to our senses,
  - recognizing faces or voices,
  - sorting mail,
  - assigning grades to homeworks;
- These are all examples of assigning a category to an input.

<!-- Page 4 -->

## Classification: Is this spam?

Subject: Important notice!

From: Stanford University <newsforum@stanford.edu>

Date: October 28, 2011 12:34:16 PM PDT

To: undisclosed-recipients:;

#### **Greats News!**

You can now access the latest news by using the link below to login to Stanford University News Forum.

#### http://www.123contactform.com/contact-form-StanfordNew1-236335.html

Click on the above link to login for more information about this new exciting forum. You can also copy the above link to your browser bar and login for more information about the new services.

© Stanford University. All Rights Reserved.

<!-- Page 5 -->

# Who wrote which Federalist papers?

- 1787-1788: anonymous essays try to convince New York to ratify U.S Constitution: Alexander Hamilton, James Madison, and John Jay.
- Authorship of 12 of the letters in dispute
- 1963: solved by Mosteller and Wallace using Bayesian methods

John Jay

<!-- Page 6 -->

## Positive or negative movie review?

- Unbelievably disappointing
- Full of zany characters and richly applied satire, and some great plot twists
- This is the greatest screwball comedy ever filmed
- It was pathetic. The worst part about it was the boxing scenes.

<!-- Page 7 -->

## What is the subject of this article?

#### **MEDLINE Article**

## MeSH (Medical Subject Headings) Subject Category Hierarchy

- Antogonists and Inhibitors
- Blood Supply
- Chemistry
- Drug Therapy
- Embryology
- Epidemiology

. .

<!-- Page 8 -->

#### **Text Classification**

- Assigning subject categories, topics, or genres
- Spam detection
- Authorship identification
- Age/gender identification
- Language Identification
- Sentiment analysis
- •

<!-- Page 9 -->

## Classification below document level

- Period disambiguation (period is EOS or part of a word)
- Word tokenization (deciding if a character should be a word boundary)
- Sentence tokenization or sentence type categorization
- Part-of-speech tagging
- Etc.

<!-- Page 10 -->

### **Text Classification: definition**

- Input:
  - a document d
  - a fixed set of classes  $C = \{c_1, c_2, ..., c_l\}$

• Output: a predicted class  $c \in C$

<!-- Page 11 -->

## Classification Methods: Hand-coded rules

- Rules based on combinations of words or other features
- Spam: black-list-address OR (expressions like "dollars" AND "have been selected"; or "Without any cost"; or "Dear Winner")
- Accuracy can be high
  - If-rules carefully refined by expert
- But building and maintaining these rules is expensive

<!-- Page 12 -->

# Classification Methods: Supervised Machine Learning

#### • Input:

- A document d
- A fixed set of classes  $C = \{c_1, c_2, ..., c_J\}$
- A training set of m hand-labeled documents  $(d_1, c_1), ...., (d_m, c_m)$
- Output:
  - A learned classifier  $\gamma:d \rightarrow c_i$

<!-- Page 13 -->

# Classification Methods: Supervised Machine Learning

- Any kind of classifier
  - Naïve Bayes
  - Logistic regression
  - Support-vector machines
  - k-Nearest Neighbors

**•**

<!-- Page 14 -->

## **The Naive Bayes Classifier**

<!-- Page 15 -->

## **Naive Bayes Intuition**

- Simple ("naive") classification method based on Bayes rule
- Relies on a very simple representation of document
  - Bag of words

<!-- Page 16 -->

# The Bag of Words Representation

I love this movie! It's sweet, but with satirical humor. The dialogue is great and the adventure scenes are fun... It manages to be whimsical and romantic while laughing at the conventions of the fairy tale genre. I would recommend it to just about anyone. I've seen it several times, and I'm always happy to see it again whenever I have a friend who hasn't seen it yet!

6 5 the to and seen yet would whimsical times sweet satirical adventure genre fairy humor have great

.. ..

<!-- Page 17 -->

# The bag of words representation

| seen      | 2     |            |
|-----------|-------|------------|
| sweet     | 1     |            |
| whimsical | 1     | <b>)</b> = |
| recommend | 1     |            |
| happy     | 1     |            |
|           | • • • |            |

<!-- Page 18 -->

## **Bayes' Rule Applied to Documents and Classes**

- Bayesian inference has been known since the work of Bayes (1763)
- First applied to text classification by Mosteller and Wallace (1964)
- Bayesian classification intuition: use Bayes' rule to transform  $c_{MAP} = \underset{c \in C}{\operatorname{argmax}} P(c|d)$  into other probabilities that have some useful properties

<!-- Page 19 -->

## **Naive Bayes Classifier**

For a document d and a

$$P(c \mid d) = \frac{P(d \mid c)P(c)}{P(d)}$$

$$c_{MAP} = \underset{c \in C}{\operatorname{argmax}} P(c|d)$$

MAP is "maximum a posteriori" = most likely class

$$= \underset{c \in \mathcal{C}}{\operatorname{argmax}} \frac{P(d|c)P(c)}{P(d)}$$

Bayes Rule

$$= \underset{c \in C}{\operatorname{argmax}} P(d|c)P(c)$$

Dropping the denominator

<!-- Page 20 -->

## **Naive Bayes Classifier**

"Likelihood"

"Prior"

$$c_{MAP} = \underset{c \in C}{\operatorname{argmax}} P(d|c) \quad P(c)$$

$$= \underset{c \in C}{\operatorname{argmax}} P(x_1, x_2, ...., x_n \mid c) P(c)$$

Document d represented as features x1..xn

<!-- Page 21 -->

### **Generative NB**

- Naive Bayes is said to be a generative model because the previous equation can be read as stating a kind of implicit assumption about how a document is generated:
  - First a class is sampled from P(c)
  - Then the words are generated by sampling from P(d|c).
- We could imagine generating artificial documents, or at least their word counts, by following this process).

<!-- Page 22 -->

## **Naïve Bayes Classifier**

$$c_{MAP} = \underset{c \in C}{\operatorname{argmax}} P(x_1, x_2, ..., x_n \mid c) P(c)$$

 $O(|X|^n \bullet |C|)$  parameters

Could only be estimated if a very, very large number of training examples was available. → Too hard to compute

How often does this class occur?

We can just count the relative frequencies in a corpus

<!-- Page 23 -->

# Multinomial Naive Bayes Independence Assumptions

$$P(x_1, x_2, ..., x_n \mid c)$$

- Bag of Words assumption: Assume position doesn't matter (for text classification)
- Conditional Independence: Assume the feature probabilities  $P(x_i | c_i)$  are independent given the class c.

$$P(x_1,...,x_n \mid c) = P(x_1 \mid c) \bullet P(x_2 \mid c) \bullet P(x_3 \mid c) \bullet ... \bullet P(x_n \mid c)$$

<!-- Page 24 -->

# Multinomial Naive Bayes Classifier

$$c_{MAP} = \underset{c \in C}{\operatorname{argmax}} P(x_1, x_2, ..., x_n \mid c) P(c)$$

$$c_{NB} = \underset{c \mid C}{\operatorname{argmax}} P(c_j) \widetilde{O}_{X \mid X} P(x \mid c)$$

<!-- Page 25 -->

## **Applying Multinomial Naive Bayes Classifiers to Text Classification**

- To apply the NB classifier to text:
  - Each word in the documents is used as a feature
  - Each of the words in the document is considered by walking an index through every word position in the document

positions ← all word positions in test document

$$c_{NB} = \underset{c_{j} \mid C}{\operatorname{argmax}} P(c_{j}) \underbrace{\tilde{O}}_{i \mid positions} P(x_{i} \mid c_{j})$$

<!-- Page 26 -->

# Problems with multiplying lots of probas

There's a problem with this:

$$c_{NB} = \underset{c_{j} \mid C}{\operatorname{argmax}} P(c_{j}) \underbrace{\widetilde{O}}_{i \mid positions} P(x_{i} \mid c_{j})$$

Multiplying lots of probabilities can result in floating-point underflow!

```
.0006 * .0007 * .0009 * .01 * .5 * .000008....
```

- Idea: Use logs, because log(ab) = log(a) + log(b)
- We'll sum logs of probabilities instead of multiplying probabilities!

<!-- Page 27 -->

## Work in log space

Instead of this:
$$c_{NB} = \underset{c_j \cap C}{\operatorname{argmax}} P(c_j) \underbrace{\widetilde{O}}_{i \cap positions} P(x_i \mid c_j)$$

This:
$$c_{\text{NB}} = \operatorname*{argmax}_{c_j \in C} \left[ \log P(c_j) + \sum_{i \in \text{positions}} \log P(x_i | c_j) \right]$$

#### Notes:

- Taking log doesn't change the ranking of classes!
- The class with highest probability also has highest log probability!
- It's a linear model:
  - ◆ Just a max of a sum of weights: a linear function of the inputs → Naive Bayes is a linear classifier

<!-- Page 28 -->

# Training the Naive Bayes Classifier

<!-- Page 29 -->

# Learning the Multinomial Naive Bayes Model

- Maximum likelihood estimates
  - simply use the frequencies in the data

$$\widehat{P}(c_j) = \frac{N_{c_j}}{N_{total}}$$

Class C<sub>j</sub> prior, i.e. percentage of documents that are in class C<sub>j</sub>; and N<sub>i</sub> total number of documents in training set

$$\hat{P}(w_i | c_j) = \frac{count(w_i, c_j)}{\underset{w \in V}{\mathring{a}} count(w, c_j)}$$

Fraction of times the word wi appears among all words in all documents of topic c<sub>j</sub>

The vocabulary V consists of the union of all the word types in all classes

<!-- Page 30 -->

#### Parameter estimation

$$\hat{P}(w_i \mid c_j) = \frac{count(w_i, c_j)}{\sum_{w \in V} count(w, c_j)}$$

- Create mega-document for topic j (class c<sub>i</sub>)
   by concatenating all docs in this topic
  - Use frequency of w<sub>i</sub> in the mega-document

<!-- Page 31 -->

#### Problem with Maximum Likelihood

What if we have seen no training documents with the word *fantastic* and classified in the topic positive (thumbs-up)?

$$\hat{P}(\text{"fantastic" | positive}) = \frac{count(\text{"fantastic", positive})}{\sum_{w \in V}^{\infty} count(w, positive)} = 0$$

Zero probabilities cannot be conditioned away, no matter the other evidence!

$$c_{MAP} = \operatorname{argmax}_{c} \hat{P}(c) \tilde{O}_{i} \hat{P}(x_{i} \mid c)$$

<!-- Page 32 -->

# Laplace (add-1) smoothing for Naïve Bayes

$$\begin{split} \hat{P}(w_{i} \mid c) &= \frac{count(w_{i}, c)}{\overset{\circ}{\mathbb{A}} \left( count(w, c) \right)} \\ \hat{P}(w_{i} \mid c) &= \frac{count(w_{i}, c) + 1}{\overset{\circ}{\mathbb{A}} \left( count(w, c) + 1 \right)} \\ &= \frac{count(w_{i}, c) + 1}{\overset{\circ}{\mathbb{A}} \left( count(w_{i}, c) + 1 \right)} \\ &\in \overset{\circ}{\mathbb{A}} count(w, c) \vdots \\ \overset{\circ}{\mathbb{A}} count(w, c) \vdots \\ \overset{\circ}{\mathbb{A}} v & \overset{\circ}{\mathbb{A}} \end{split}$$

<!-- Page 33 -->

# Multinomial Naïve Bayes: Learning

- From training corpus, extract Vocabulary
- Calculate  $P(c_j)$  terms For each  $c_j$  in C do  $docs_j \leftarrow$  all docs with class =  $c_j$

$$P(c_j) \neg \frac{|docs_j|}{|total \# documents|}$$

- Calculate  $P(w_k \mid c_i)$  terms
  - $Text_j \leftarrow single doc containing all <math>docs_j$
  - For each word  $w_k$  in *Vocabulary*  $n_k \leftarrow \#$  of occurrences of  $w_k$  in  $Text_i$

$$P(w_k | c_j) \neg \frac{n_k + \partial}{n + \partial |Vocabulary|}$$

 $\alpha > 0$  ( $\alpha = 1$ : add-1 smoothing) In this case,  $\alpha$  is a hyper-parameter to be fine-tuned.

<!-- Page 34 -->

### **Unknown words**

- What about unknown words
  - that appear in our test data
  - but not in our training data or vocabulary?
- We ignore them
  - Remove them from the test document!
  - Pretend they weren't there!
  - Don't include any probability for them at all!
- Why don't we build an unknown word model?
  - It doesn't help: knowing which class has more unknown words is not generally helpful!

<!-- Page 35 -->

## **Stop words**

- Some systems ignore stop words
  - Stop words: very frequent words like the and a.
    - Sort the vocabulary by word frequency in training set
    - Call the top 10 or 50 most frequent words the stopword list.
    - Remove all stop words from both training and test sets as if they were never there!
- But removing stop words doesn't usually help
  - So in practice most NB algorithms use all words and don't use stopword lists

<!-- Page 36 -->

## **Sentiment and Binary Naive Bayes**

<!-- Page 37 -->

## Worked sentiment example!

A number of sentences from movie reviews:

|          | Cat | Documents                             |
|----------|-----|---------------------------------------|
| Training | -   | just plain boring                     |
|          | _   | entirely predictable and lacks energy |
|          | -   | no surprises and very few laughs      |
|          | +   | very powerful                         |
|          | +   | the most fun film of the summer       |
| Test     | ?   | predictable with no fun               |

<!-- Page 38 -->

## Worked sentiment example with add-1 smoothing

|          | Cat | Documents                             |
|----------|-----|---------------------------------------|
| Training | -   | just plain boring                     |
|          | _   | entirely predictable and lacks energy |
|          | _   | no surprises and very few laughs      |
|          | +   | very powerful                         |
|          | +   | the most fun film of the summer       |
| Test     | ?   | predictable with no fun               |

#### 3. Likelihoods from training:

$$p(w_i|c) = \frac{count(w_i, c) + 1}{(\sum_{w \in V} count(w, c)) + |V|}$$

$$P(\text{"predictable"}|-) = \frac{1+1}{14+20} \qquad P(\text{"predictable"}|+) = \frac{0+1}{9+20}$$

$$P(\text{"no"}|-) = \frac{1+1}{14+20} \qquad P(\text{"no"}|+) = \frac{0+1}{9+20}$$

$$P(\text{"fun"}|-) = \frac{0+1}{14+20} \qquad P(\text{"fun"}|+) = \frac{1+1}{9+20}$$

#### 1. Prior from training:

$$\hat{P}(c_j) = \frac{N_{c_j}}{N_{total}}$$
  $P(-) = 3/5$   $P(+) = 2/5$

#### 2. Drop "with"

#### 4. Scoring the test set:

$$P(-)P(S|-) = \frac{3}{5} \times \frac{2 \times 2 \times 1}{34^3} = 6.1 \times 10^{-5}$$

$$P(+)P(S|+) = \frac{2}{5} \times \frac{1 \times 1 \times 2}{29^3} = 3.2 \times 10^{-5}$$

<!-- Page 39 -->

## Optimizing for sentiment analysis

- Standard naive Bayes text classification can work well for SA, but some small changes are generally employed that improve performance
- For tasks like SA, word occurrence seems to be more important than word frequency.
  - The occurrence of the word *fantastic* tells us a lot
  - The fact that it occurs 5 times may not tell us much more.
- This variant is called Binary multinomial Naive Bayes, or just Binary NB:
  - Clip the word counts at 1
  - Same algorithm as before except that
    - For each document remove all duplicate words before concatenating them into the single big document during training and
    - Remove duplicate words from test documents.

<!-- Page 40 -->

# Binary Multinomial Naïve Bayes: Learning

- From training corpus, extract *Vocabulary*
- Calculate  $P(c_j)$  terms Ca For each  $c_j$  in C do •  $docs_j \leftarrow$  all docs with class  $=c_j$

$$P(c_j) \neg \frac{|docs_j|}{|total \# documents|}$$

- Calculate  $P(w_k \mid c_i)$  terms
  - Remove duplicates in each doc:
    - For each word type w in doc<sub>i</sub>
      - Retain only a single instance of w
  - $Text_j \leftarrow single doc containing all <math>docs_j$
  - For each word  $w_k$  in *Vocabulary*  $n_k \leftarrow \#$  of occurrences of  $w_k$  in  $Text_i$

$$P(w_k | c_j) \neg \frac{n_k + \partial}{n + \partial |Vocabulary|}$$

<!-- Page 41 -->

## Binary Multinomial Naïve Bayes on a test document *d*

- First remove all duplicate words from d
- Then compute NB using the same equation:

$$c_{NB} = \underset{c_{j} \mid C}{\operatorname{argmax}} P(c_{j}) \underbrace{\widetilde{O}}_{i \mid positions} P(w_{i} \mid c_{j})$$

<!-- Page 42 -->

## Binary Multinomial Naïve Bayes

<u>Example</u>: 4 documents (shortened and text-normalized for this example) are remapped to binary, with the modified counts shown in the table.

#### Four original documents:

- it was pathetic the worst part was the boxing scenes
- no plot twists or great scenes
- + and satire and great plot twists
- + great scenes great film

#### After per-document binarization:

- it was pathetic the worst part boxing scenes
- no plot twists or great scenes
- + and satire great plot twists
- + great scenes film

|          | NB  |      | Binary |   |
|----------|-----|------|--------|---|
|          | Coi | ınts | Counts |   |
|          | +   |      | +      |   |
| and      | 2   | 0    | 1      | 0 |
| boxing   | O   | 1    | O      | 1 |
| film     | 1   | O    | 1      | 0 |
| great    | 3   | 1    | 2      | 1 |
| it       | O   | 1    | O      | 1 |
| no       | O   | 1    | O      | 1 |
| or       | O   | 1    | O      | 1 |
| part     | 0   | 1    | O      | 1 |
| pathetic | 0   | 1    | O      | 1 |
| plot     | 1   | 1    | 1      | 1 |
| satire   | 1   | O    | 1      | 0 |
| scenes   | 1   | 2    | 1      | 2 |
| the      | 0   | 2    | O      | 1 |
| twists   | 1   | 1    | 1      | 1 |
| was      | 0   | 2    | O      | 1 |
| worst    | 0   | 1    | O      | 1 |

Counts can still be 2! Binarization is within-doc!

<!-- Page 43 -->

# Sentiment Classification: Dealing with Negation

• I really like this movie I really don't like this movie

Negation changes the meaning of "like" to negative.

Negation can also change negative to (rather) positive

- Don't dismiss this film
- Doesn't let us get bored

<!-- Page 44 -->

### Sentiment Classification: Handling Negation

#### Simple baseline method:

Add NOT\_ to every word after a token of logical negation (n't, not, no, never) until the next punctuation mark:

```
didn't like this movie, but I
```

```
didn't NOT like NOT this NOT movie, but I
```

- Newly formed 'words' like NOT like, NOT recommend will thus occur more often in negative documents and act as cues for negative sentiment,
- Words like NOT bored, NOT dismiss will acquire positive associations.
- Syntactic parsing (Chapter 18) can be used to handle the details of the grammatical relationships
- This simple baseline works quite well in practice.

<!-- Page 45 -->

#### **Sentiment Classification: Lexicons**

- Sometimes not enough labeled training data to estimate +ve and -ve sentiment.
- In such cases one can instead derive the +ve and -ve word features from sentiment lexicons, i.e. pre-built word lists that are pre-annotated with +ve or -ve sentiment.
- Various publically available lexicons exist

<!-- Page 46 -->

## MPQA Subjectivity Cues Lexicon

- MPQA (Multi-Perspective QA) Home page: <a href="https://mpqa.cs.pitt.edu/lexicons/subj-lexicon/">https://mpqa.cs.pitt.edu/lexicons/subj-lexicon/</a>
- 6885 words from 8221 lemmas, annotated for intensity (strong/weak)
  - 2718 positive
  - 4912 negative
- +: admirable, beautiful, confident, dazzling, ecstatic, favor, glee, great
  - awful, bad, bias, catastrophe, cheat, deny, envious, foul, harsh, hate

<!-- Page 47 -->

### The General Inquirer

- Home page: <a href="https://inquirer.sites.fas.harvard.edu/">https://inquirer.sites.fas.harvard.edu/</a>
- List of Categories: <u>https://inquirer.sites.fas.harvard.edu/homecat.htm</u>
- Spreadsheet (can be downloaded): <u>http://www.wjh.harvard.edu/~inquirer/inquirerbasic.xls</u>
- Categories:
  - Positiv (1915 words) and Negativ (2291 words)
  - Strong vs Weak, Active vs Passive, Overstated versus Understated
  - Pleasure, Pain, Virtue, Vice, Motivation, Cognitive Orientation, etc.
- Free for Research Use

<!-- Page 48 -->

### **Using Lexicons in Sentiment Classification**

- Add a feature that gets a count whenever a word from the lexicon occurs
  - E.g., a feature called "this word occurs in the positive lexicon" or "this word occurs in the negative lexicon"
- Now all positive words (good, great, beautiful, wonderful)
  or negative words count for that feature.
- Worked out scenario.
- Using 1-2 features isn't as good as using all the words.
- But when training data is sparse or not representative of the test set, dense lexicon features can help
- Using just two features (positive and negative counts), the model is simplified while still capturing important sentiment information.
- → This can help improve performance, especially in cases where individual words might not provide enough data due to sparsity.

<!-- Page 49 -->

### Naive Bayes in Other tasks: Spam Filtering

- From previous case we see that features in Naïve Bayes can express <u>any property</u> of the input text we want.
- Spam detection: A common solution, rather than using all the words as individual features, is to predefine likely sets of words or phrases as features, combined with features that are not purely linguistic.
- SpamAssassin Features (<u>https://spamassassin.apache.org</u>):
  - Mentions millions of (dollar) ((dollar) NN,NNN,NNN.NN) (regular expression)
  - From: starts with many numbers
  - Subject is all capitals
  - HTML has a low ratio of text to image area (not linguistic)
  - "One hundred percent guaranteed"
  - Claims you can be removed from the list

<!-- Page 50 -->

## Naive Bayes in Language ID

- Determining what language a piece of text is written in:
  - Features based on <u>character n-grams</u> do very well
  - E.g. 2-grams ('zw') 3-grams ('nya', 'Vo'), or 4-grams ('ie z', 'thei'), or, even simpler byte n-grams
- Language ID systems are trained on multilingual text, such as Wikipedia (Wikipedia text in 68 different languages was used in (Lui and Baldwin, 2011)), or newswire
- Important to train on lots of varieties of each language (e.g., American English varieties like African-American English, or English varieties around the world like Indian English)

<!-- Page 51 -->

## Summary: Naive Bayes is Not So Naive

- Very Fast, low storage requirements
- Works well with very small amounts of training data
- Robust to Irrelevant Features
- Very good in domains with many equally important features
- Optimal if the independence assumptions hold.
- A good dependable baseline for text classification
  - But we will see other classifiers that give better accuracy

<!-- Page 52 -->

## Naïve Bayes: Relationship to Language Modeling

<!-- Page 53 -->

## Naïve Bayes and Language Modeling

- Naïve Bayes classifiers can use any sort of feature
  - URL, email address, dictionaries, network features
- But if, as in the previous slides,
  - We use only word features and
  - We use all of the words in the text (not a subset)
- Then
  - Naïve Bayes has an important similarity to language modeling.

<!-- Page 54 -->

## Each class = a unigram language model

- A NB model can be viewed as a set of class-specific unigram language models.
- Assigning each word: P(word | c)
- Assigning each sentence:  $P(s|c) = \prod_{i \in Positions} P(w_i|c)$

| Class | pos  | ı        | love    | this      | fun    | film |
|-------|------|----------|---------|-----------|--------|------|
| 0.1   | 1    | <u> </u> | ——      |           |        |      |
| 0.1   | love | 0 1      | 0 1     | 0.01      | O 05   | 0 1  |
| 0.01  | this | 0.1      | 0.1     | 0.01      | 0.05   | 0.1  |
| 0.05  | fun  |          |         |           |        |      |
| 0.1   | film |          | P(s   p | os) = 0.0 | 00000! | 5    |

•••

<!-- Page 55 -->

## Naïve Bayes as a Language Model

Which class assigns the higher probability to s?

| Model pos |  |  |  |  |
|-----------|--|--|--|--|
| I         |  |  |  |  |
| love      |  |  |  |  |
| this      |  |  |  |  |
| fun       |  |  |  |  |
| film      |  |  |  |  |
|           |  |  |  |  |

```
Model neg
0.2 I
0.001 love
0.01 this
0.005 fun
0.1 film
```

| <u>I</u>   | love         | this         | fun           | fi <u>lm</u> |
|------------|--------------|--------------|---------------|--------------|
| 0.1<br>0.2 | 0.1<br>0.001 | 0.01<br>0.01 | 0.05<br>0.005 | 0.1<br>0.1   |
| ŀ          | P(s pos      | s) > P(s     | neg)          |              |

<u>Note</u>: this is just the likelihood part of the Naive Bayes model; once we multiply in the prior, a full NB model might well make a different classification decision.

<!-- Page 56 -->

Precision, Recall, and F1

<!-- Page 57 -->

## **Evaluating Classifiers: How well does our classifier work?**

Let us first address binary classifiers:

• Is this email spam?

```
spam (+) or not spam (-)
```

• Is this post about Delicious Pie Company? about Del. Pie Co (+) or not about Del. Pie Co(-)

#### We will need to know

- 1. What did our classifier say about each email or post?
- 2. What should our classifier have said, i.e., the correct answer, usually as defined by humans ("gold label")

<!-- Page 58 -->

### **Confusion Matrix & Evaluation Metrics**

gold standard labels

|                  |                    | gold positive                                              | gold negative  |             |                      |
|------------------|--------------------|------------------------------------------------------------|----------------|-------------|----------------------|
| system<br>output | system<br>positive | true positive                                              | false positive | precision = | tp<br>tp+fp          |
| labels           | system<br>negative | false negative                                             | true negative  |             |                      |
|                  |                    | $\frac{1}{\text{recall}} = \frac{\text{tp}}{\text{tp+fn}}$ |                | accuracy =  | tp+tn<br>tp+fp+tn+fn |

<!-- Page 59 -->

## Why don't we use accuracy?

- Accuracy doesn't work well when we're dealing with uncommon or imbalanced classes
- Suppose we look at 1,000,000 social media posts to find Delicious Pie-lovers (or haters)
  - 100 of them talk about our pie
  - 999,900 are posts about something unrelated
- Imagine the following simple classifier
   Every post is "not about Pie"

<!-- Page 60 -->

## Why don't we use accuracy?

- Accuracy of our "nothing is Pie" classifier
  - 999,900 true negatives and 100 false negatives
  - Accuracy is 999,900/1,000,000 = 99.99%!
  - But useless at finding posts about Pie!!
  - Which was our goal!
- Accuracy doesn't work well for unbalanced classes
  - Most tweets are not about Pie!

<!-- Page 61 -->

## Instead of Accuracy we use Precision and Recall

#### gold standard labels

|                  |                    | gold positive               | gold negative  |                                           |
|------------------|--------------------|-----------------------------|----------------|-------------------------------------------|
| system<br>output | system<br>positive | true positive               | false positive | $\mathbf{precision} = \frac{tp}{tp + fp}$ |
| labels           | system<br>negative | false negative              |                |                                           |
|                  |                    | $recall = \frac{tp}{tp+fn}$ |                | $accuracy = \frac{tp+tn}{tp+fp+tn+fn}$    |

**Precision**: % of selected items that are correct

Recall: % of correct items that are selected

<!-- Page 62 -->

# Precision/Recall not fooled by the 'just call everything negative' classifier!

- Stupid classifier: Just say no: every tweet is "not about pie"
  - 100 tweets talk about pie, 999,900 tweets don't
  - Accuracy = 999,900/1,000,000 = 99.99%
- But the Recall and Precision for this classifier are terrible:

Thus precision and recall, unlike accuracy, emphasize true positives: finding the things that we are supposed to be looking for.

<!-- Page 63 -->

### A combined measure: F1

F1-measure is a combination of precision and recall.

$$F_1 = \frac{2PR}{P+R}$$

<!-- Page 64 -->

### Suppose we have more than 2 classes

- Lots of text classification tasks have more than two classes.
  - Sentiment Analysis (positive, negative, neutral) ,
  - Named Entities (person, location, organization)
- We can define precision and recall for multiple classes like this 3-way email task:

|                  |        | gold labels |                       |           |                                               |
|------------------|--------|-------------|-----------------------|-----------|-----------------------------------------------|
|                  |        | urgent      | normal                | spam      |                                               |
|                  | urgent | 8           | 10                    | 1         | $\mathbf{precisionu} = \frac{8}{8+10+1}$      |
| system<br>output | normal | 5           | 60                    | 50        | $\mathbf{precision}_{n} = \frac{60}{5+60+50}$ |
|                  | spam   | 3           | 30                    | 200       | <b>precision</b> s= $\frac{200}{3+30+200}$    |
|                  |        | recallu =   | recall <sub>n</sub> = | recalls = |                                               |
|                  |        | 8           | 60                    | 200       |                                               |
|                  |        | 8+5+3       | 10+60+30              | 1+50+200  |                                               |

<!-- Page 65 -->

## How to combine P/R values for different classes: Microaveraging vs Macroaveraging

| Class 1: Urgen   |                |             |  |  |
|------------------|----------------|-------------|--|--|
|                  | true<br>urgent | true<br>not |  |  |
| system<br>urgent | 8              | 11          |  |  |
| system<br>not    | 8              | 340         |  |  |

**Pooled**

$$precision = \frac{8}{8+11} = .42$$

$$precision = \frac{60}{60+55} = .52$$

precision =
$$\frac{200}{200+33}$$
 = .86

precision =
$$\frac{8}{8+11}$$
 = .42 precision =  $\frac{60}{60+55}$  = .52 precision =  $\frac{200}{200+33}$  = .86 microaverage precision =  $\frac{268}{268+99}$  = .73

$$\frac{\text{macroaverage}}{\text{precision}} = \frac{.42 + .52 + .86}{3} = .60$$

<!-- Page 66 -->

## Microaveraging vs Macroaveraging

- Microaverage is dominated by the more frequent class (in this case spam), since the counts are pooled
  - F1 is dominated by the count of true positives.
- Macroaverage better reflects the statistics of the smaller classes → more appropriate when performance on all the classes is equally important.

<!-- Page 67 -->

## **Avoiding Harms in Classification**

<!-- Page 68 -->

#### Harms of classification

- Classifiers, like any NLP algorithm, can cause harms
- This is true for any classifier, whether Naive Bayes or other algorithms.

<!-- Page 69 -->

### Representational Harms

- Harms caused by a system that demeans a social group
  - Such as by perpetuating negative stereotypes about them.
- Kiritchenko and Mohammad 2018 study
  - Examined 200 sentiment analysis systems on pairs of sentences
  - Identical except for names:
    - common African American (Shaniqua) or European American (Stephanie).
    - Like "I talked to Shaniqua yesterday" vs "I talked to Stephanie yesterday"
- Result: systems assigned lower sentiment and more negative emotion to sentences with African American names
- Downstream harm:
  - Perpetuates stereotypes about African Americans
  - African Americans treated differently by NLP tools like sentiment
     A. (widely used in marketing research, mental health studies, etc.)

<!-- Page 70 -->

## Harms of Censorship

- Toxicity detection: text classification task of detecting hate speech, abuse, harassment, or other kinds of toxic language.
  - Widely used in online content moderation
- Toxicity classifiers incorrectly flag non-toxic sentences that simply mention minority identities (like the words "blind")
  - women (Park et al., 2018),
  - disabled people (Hutchinson et al., 2020)
- Downstream harms:
  - Censorship of speech by disabled people and other groups
  - Speech by these groups becomes less visible online
  - Writers might be nudged by these algorithms to avoid these words making people less likely to write about themselves or these groups.
- Any positive facet of this?

<!-- Page 71 -->

## **Performance Disparities**

- Text classifiers perform worse on many languages of the world due to lack of data or labels
- 2. Text classifiers perform worse on **varieties** of even high-resource languages like English
  - Example task: language identification, a first step in NLP pipeline ("Is this post in English or not?")
  - English language detection performance worse for writers who are African American (Blodgett and O'Connor 2017) or from India (Jurgens et al., 2017)

<!-- Page 72 -->

#### Harms in Text Classification

#### Causes:

- Issues in the data; NLP systems amplify biases in training data
- Problems in the labels
- Problems in the algorithms (like what the model is trained to optimize)
- Prevalence: The same problems occur throughout NLP (including large language models)
- Solutions?: There are no general mitigations or solutions
  - But harm mitigation is an active area of research
  - And there are standard benchmarks and tools that we can use for measuring some of the harms

<!-- Page 73 -->

## References used by the authors

- Das, Sanjiv and Mike Chen. 2001. Yahoo! for Amazon: Extracting market sentiment from stock message boards. In Proceedings of the Asia Pacific Finance Association Annual Conference (APFA).
- Bo Pang, Lillian Lee, and Shivakumar Vaithyanathan. 2002. Thumbs up? Sentiment Classification using Machine Learning Techniques. EMNLP-2002, 79—86.
- Theresa Wilson, Janyce Wiebe, and Paul Hoffmann (2005). Recognizing Contextual Polarity in Phrase-Level Sentiment Analysis. Proc. of HLT-EMNLP-2005.
- Riloff and Wiebe (2003). Learning extraction patterns for subjective expressions. EMNLP-2003.
- Philip J. Stone, Dexter C Dunphy, Marshall S. Smith, Daniel M. Ogilvie. 1966. The General Inquirer: A Computer Approach to Content Analysis. MIT Press

<!-- Page 74 -->

#### **Textbook**

Jurafsky, D. and Martin, J.H. (2024) Speech and Language Processing: An Introduction to Natural Language Processing, Computational Linguistics, and Speech Recognition with Language Models (3rd ed. draft), Prentice Hall.

https://web.stanford.edu/~jurafsky/slp3/ed3bookaug20 2024.pdf

The draft version of the 3<sup>rd</sup> edition will be used; it has been updated to include more recent topics such as Vector Semantics and Embeddings, ANNs and Deep Learning for NLP, Transformers, etc.

This course **slides** are largely based on this textbook and its authors' slides with light customisations whenever seen fit.

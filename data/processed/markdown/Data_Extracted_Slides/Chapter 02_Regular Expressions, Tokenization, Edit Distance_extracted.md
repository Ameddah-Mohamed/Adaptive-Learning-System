---
Chapter: 02
Topic: Chapter 02 Regular Expressions, Tokenization, Edit Distance
Source_Type: Lecture_Slides
Linked_File: Chapter 02_Regular Expressions, Tokenization, Edit Distance.pdf
Pages: 90
Extraction: marker-1.10.1 force_ocr + llm(gemini)
---

<!-- Page 1 -->

# **Natural Language Processing**

# Prof. Ahmed Guessoum The National Higher School of AI

**Chapter 2**

# Regular Expressions, Tokenization, Edit Distance

<!-- Page 2 -->

## **Outline**

- Regular Expressions
- Words
- Corpora
- Simple Unix Tools for Word Tokenization
- Word and Subword Tokenization
- Word Normalization, Lemmatization and Stemming
- Sentence Segmentation
- Minimum Edit Distance

<!-- Page 3 -->

# **Basic Text Processing:**Regular Expressions

- Regular expressions are used everywhere:
  - Part of every text processing task
    - Not a general NLP solution (for that we use large NLP systems we will see in later lectures)
    - But very useful as part of those systems
      - E.g., searching in text, web scraping, data formatting, text pre-processing.
  - Necessary for data analysis of text data:
    - E.g., pattern-matching
  - A widely used tool in industry and academia

<!-- Page 4 -->

# Regular expressions

- A formal language for specifying text strings
- How can we search for mentions of these cute animals in text?
  - woodchuck
  - woodchucks
  - Woodchuck
  - Woodchucks
  - Groundhog
  - groundhogs

<!-- Page 5 -->

## **Regular Expressions: Disjunctions**

Letters inside square brackets []

| Pattern      | Matches              |
|--------------|----------------------|
| [wW]oodchuck | Woodchuck, woodchuck |
| [1234567890] | Any one digit        |

Ranges using the dash [A-Z]

| Pattern | Matches                |                                 |
|---------|------------------------|---------------------------------|
| [A-Z]   | An upper case letter   | Drenched Blossoms               |
| [a-z]   | A lower case<br>letter | my beans were impatient         |
| [0-9]   | A single digit         | Chapter 1: Down the Rabbit Hole |

<!-- Page 6 -->

# Regular Expressions: Negation in Disjunction

- Caret as first character in [] negates the list
  - Note: Caret means negation only when it's first in []
  - Special characters (., \*, +, ?) lose their special meaning inside []

| Pattern | Matches                  | Examples                               |
|---------|--------------------------|----------------------------------------|
| [^A-Z]  | Not an upper case letter | O <u>y</u> fn pripetchik               |
| [^Ss]   | Neither 'S' nor 's'      | <pre>I have no exquisite reason"</pre> |
| [^.]    | Not a period             | Our resident Djinn                     |
| [e^]    | Either e or ^            | Look up ^ now                          |

<!-- Page 7 -->

# Regular Expressions: Convenient aliases

| Pattern    | Expansion    | Matches                 | Examples      |
|------------|--------------|-------------------------|---------------|
| \d         | [0-9]        | Any digit               | Fahreneit 451 |
| \D         | [^0-9]       | Any non-digit           | Blue Moon     |
| \w         | [a-ZA-Z0-9_] | Any alphanumeric or  –  | Daiyu         |
| \W         | [^\w]        | Not alphanumeric or –   | Look!         |
| <b>\</b> s | [ \r\t\n\f]  | Whitespace (space, tab) | Look _ up     |
| \S         | [^\s]        | Not whitespace          | Look up       |

<!-- Page 8 -->

# Regular Expressions: More Disjunction

- Groundhog is another name for woodchuck!
- The pipe symbol | for disjunction

| Pattern                     | Matches   |
|-----------------------------|-----------|
| groundhog   woodchuck       | woodchuck |
| yours   mine                | yours     |
| a b c                       | = [abc]   |
| [gG]roundhog   [Ww]oodchuck | Woodchuck |

<!-- Page 9 -->

# Wildcards, optionality, repetition: . ? \* +

| Pattern     | Matches                    | Examples                 |
|-------------|----------------------------|--------------------------|
| beg.n       | Any char                   | begin begun beg3n beg n  |
| woodchucks? | Optional s                 | woodchucks<br>woodchucks |
| to*         | 0 or more of previous char | t to too tooo            |
| to+         | 1 or more of previous char | to too tooo              |

Stephen C Kleene

<!-- Page 10 -->

# Regular Expressions: Anchors

| <b>^</b> | \$ |
|----------|----|
|          |    |

| Pattern    | Matches           |
|------------|-------------------|
| ^[A-Z]     | Palo Alto         |
| ^[^A-Za-z] | 1 "Hello"         |
| \.\$       | The end.          |
| .\$        | The end? The end! |

The carat matches the start of the line, and the \$ matches the end of the line.

<!-- Page 11 -->

# A note about Python regular expressions

- In Python regular expressions use backslash "\" for special characters. You must type extra backslashes!
  - "\\d+" to search for 1 or more digits
  - "\n" in Python means the "newline" character, not a "slash" followed by an "n". Need "\\n" for the two characters.
- Instead: use Python's raw string notation for regex:
  - r"[tT]he"
  - r"\d+" matches one or more digits
    - instead of "\\d+"

<!-- Page 12 -->

# The iterative process of writing regex's

Find me all instances of the word "the" in a text.

the Misses capitalized examples

[tT]he Incorrectly returns "other" or "Theology"

\W[tT]he\W

<!-- Page 13 -->

# False positives and false negatives

The process we just went through was based on fixing two kinds of errors:

1. Not matching things that we should have matched (The)

#### **False negatives**

2. Matching strings that we should not have matched (there, then, other)

#### **False positives**

<!-- Page 14 -->

# **Characterizing work on NLP**

- In NLP we are always dealing with these kinds of errors.
- Reducing the error rate for an application often involves two antagonistic efforts:
  - Increasing coverage (or recall) (minimizing false negatives).
  - Increasing accuracy (or *precision*) (minimizing false positives)

<!-- Page 15 -->

# Regular expressions play a surprisingly large role

- Widely used in both academia and industry
  - Part of most text processing tasks, even for big neural language model pipelines
    - including text formatting and pre-processing
  - 2. Very useful for data analysis of any text data

<!-- Page 16 -->

# **Basic Text Processing: More Regular Expressions – Substitutions and ELIZA**

<!-- Page 17 -->

# **Basic Text Processing: Substitutions**

- Substitution in UNIX commands:
  - s/regexp1/pattern/
     change a string matched by a regex to the substitute, another string.
  - e.g.: s/colour/color/
- In Python:

```
import re
text = "The colour of the sky is beautiful."
result = re.sub(r'colour', 'color', text)
print(result)
```

#Outputs: The color of the sky is beautiful.

<!-- Page 18 -->

# **Capturing Groups**

Say we want to put angles around all numbers:

the 35 boxes
$$\rightarrow$$
 the  $<35 > boxes$

- Use parentheses () to "capture" a pattern into a numbered register (1, 2, 3...)
- Use \1 to refer to the contents of the register
   s/([0-9]+)/<\1>/

In Python:

```
result2 = re.sub(r'(\d+)',r'<\1>',text2)
```

<!-- Page 19 -->

# Capturing groups: multiple registers

- /the (.\*)er they (.\*), the \1er we \2/
   Matches
- the faster they ran, the faster we ran
   But not
- the faster they ran, the faster we ate

<!-- Page 20 -->

# Question

### **Exercise:**

What if in Python I wanted to surround any first number in a string with "<" and ">" and ">" and the second with "[" and "]"?\ne.g.

"The 35 boxes and 42 items are nice."

"The <35> boxes and [42] items are nice." Think about it.

<!-- Page 21 -->

# But suppose we don't want to capture?

- Parentheses have a double function: grouping terms, and capturing
- Non-capturing groups: add a ?: after parentheses: /(?:some|a few) (people|cats) like some \1/
- matches
  - some cats like some cats
- but not
  - some cats like some people

<!-- Page 22 -->

## Lookahead assertions

- (?= pattern) is true if pattern matches, but is zerowidth; doesn't advance character pointer
- (?! pattern) true if a pattern does not match
- How to match, at the beginning of a line, any single word that doesn't start with "Volcano":

```
/^(?!Volcano)[A-Za-z]+/
```

In Python:

```
# Pattern to match "First" at the beginning of a
line
pattern = r'^First'
# Using re.MULTILINE to allow ^ to match the start
# of each line (e.g. text string on several lines)
matches = re.findall(pattern, text, re.MULTILINE)
```

<!-- Page 23 -->

# Simple Application: ELIZA

Early NLP system that imitated a Rogerian psychotherapist. Developed by Joseph Weizenbaum, 1966.

- Uses pattern matching to match, e.g.,:
  - "I need X"

and translates them into, e.g.

"What would it mean to you if you got X?

<!-- Page 24 -->

# Simple Application: ELIZA

Men are all alike.

IN WHAT WAY

They're always bugging us about something or other.

CAN YOU THINK OF A SPECIFIC EXAMPLE

Well, my friend made me come here.

YOUR FRIEND MADE YOU COME HERE

He says I'm depressed much of the time.

I AM SORRY TO HEAR YOU ARE DEPRESSED

<!-- Page 25 -->

## **How ELIZA works**

- s/.\* I'M (depressed|sad) .\*/I AM SORRY
   TO HEAR YOU ARE \1/
- s/.\* I AM (depressed|sad) .\*/WHY DO YOU THINK YOU ARE \1/
- s/.\* all .\*/IN WHAT WAY?/
- s/.\* always .\*/CAN YOU THINK OF A SPECIFIC EXAMPLE?/

<!-- Page 26 -->

# Words and Corpora

<!-- Page 27 -->

# How many words in a sentence?

- "I do uh main- mainly business data processing"
  - Fragments, filled pauses
- "Khaled's cat in the hat is different from other cats!"
  - Lemma: same stem, part of speech, rough word sense
    - cat and cats = same lemma
  - Word form: the full inflected surface form
    - cat and cats = different word forms

<!-- Page 28 -->

# How many words in a sentence?

they lay back on the Hassi Dalla3ah grass and looked at the stars and their

- Type: an element of the vocabulary.
- Token: an instance of that type in running text.
- How many?
  - ◆ 15 tokens (or 14)
  - 13 types (or 12) (or 11?)

<!-- Page 29 -->

# How many words in a corpus?

N = number of tokens

V = vocabulary = set of types, |V| is size of vocabulary Heaps Law = Herdan's Law =  $|V| = kN^{\beta}$  where often .67 <  $\beta$  < .75 and 10 < k < 100 (empirical parameters) i.e., the vocabulary size grows with more than the square root of the number of word tokens

| Corpus                                     | Tokens = N  | Types =  V  |
|--------------------------------------------|-------------|-------------|
| Switchboard phone conversations            | 2.4 million | 20 thousand |
| Shakespeare                                | 884,000     | 31 thousand |
| Corpus of Contemporary<br>American English | 440 million | 2 million   |
| Google N-grams                             | 1 trillion  | 13+ million |

<!-- Page 30 -->

## Corpora

Words don't appear out of nowhere!

A text is produced by

- a specific writer (or specific writers),
- at a specific time,
- in a specific variety,
- of a specific language,
- for a specific function.

<!-- Page 31 -->

# Corpora vary along dimensions like

- Language: 7097 languages in the world
- Variety, like African American Language (AAE) varieties.
  - AAE Twitter posts might include forms like "iont" (I don't)
- Code switching, e.g., Spanish/English, Hindi/English:
  - S/E: Por primera vez veo a @username actually being hateful! It was beautiful:)

[For the first time I get to see @username actually being hateful! it was beautiful:) ]

- H/E: dost that or ra- hega ... don't wory ... but dherya rakhe ["he was and will remain a friend ... don't worry ... but have faith"]
- Genre: newswire, fiction, scientific articles, Wikipedia
- Author Demographics: writer's age, gender, ethnicity, etc.

<!-- Page 32 -->

# **Corpus datasheets**

Whenever you build a corpus, you should be documenting these decisions in a datasheet for the corpus.

#### **Motivation:**

- Why was the corpus collected?
- By whom?
- Who funded it?

**Situation**: In what situation was the text written? (e.g. from work situations like doctors' notes, legal text, parliamentary or congressional proceedings, ...)

**Collection process**: Data size? If it is a subsample how was it sampled? Was there consent? Preprocessing?

Annotation process, language variety, demographics, etc.

<!-- Page 33 -->

## **Text Normalization**

- Every NLP task requires text normalization:
  - 1. Tokenizing (segmenting into) words
  - 2. Normalizing word formats
  - 3. Segmenting (into) sentences

<!-- Page 34 -->

# Space-based tokenization

- A very simple way to tokenize
  - For languages that use space characters between words
    - Arabic, Cyrillic, Greek, Latin, etc., based writing systems
  - Segment off a token between instances of spaces
  - Additionally, punctuation can be used for this.
- Unix tools for space-based tokenization
  - The "tr" (translate character) command
  - Given a text file, output the word tokens and their frequencies

<!-- Page 35 -->

# Simple Tokenization in UNIX

Given a text file, output the word tokens and their frequencies

tr -sc 'A-Za-z' ' n' < shakes.txt

Change all non-alpha to newlines

```
l sort
                          Sort in alphabetical order
        uniq -c
                       Merge and count each type
1945 A
                25 Aaron
  72 AARON
                  6 Abate
  19 ABBESS
                                -s stands for "squeeze
                  1 Abates
                                -c stands for complement
   5 ABBOT
                  5 Abbess
                  6 Abbey
                  3 Abbot
```

<!-- Page 36 -->

# The first step: tokenizing

```
tr -sc 'A-Za-z' ' n' < shakes.txt | head
    # head, displays the first few lines of
    # its input (10 by default).
THE
SONNETS
by
William
Shakespeare
From
fairest
creatures
We
```

<!-- Page 37 -->

# The second step: sorting

tr -sc 'A-Za-z' '\n' < shakes.txt | sort | head

A

A

A

A

A

A

A

A

A

. . .

<!-- Page 38 -->

## More counting (with Normalisation)

Merging upper and lower case

```
tr A-Z' a-z' < shakes.txt | tr -sc <math>A-Za-z' n' | sort | uniq -c
```

Sorting the counts

8954 d

```
tr 'A-Z' 'a-z' < shakes.txt | tr -sc 'A-Za-z'
'\n' | sort | uniq -c | sort -n -r
   23243 the
   22225 i
   18618 and
   16339 to
   15687 of
   12780 a
   12163 you
                      What happened here?
   10839 my
   10005 in
```

<!-- Page 39 -->

## **Issues in Tokenization**

- Can't just blindly remove punctuation:
  - m.p.h., Ph.D., AT&T, ...
  - prices (\$45.55)
  - dates (01/02/06)
  - URLs (http://www.stanford.edu)
  - hashtags (#nlproc)
  - email addresses (someone@cs.colorado.edu)
- Clitic: a word that doesn't stand on its own
  - "are" in we're, French "je" in j'ai, "le" in "l'honneur"
- When should multiword expressions (MWE) be words?
  - Hassi Dalla3ah, rock 'n' roll

<!-- Page 40 -->

## **Tokenization in NLTK**

Bird, Loper and Klein (2009), Natural Language Processing with Python. O'Reilly

```
>>> text = 'That U.S.A. poster-print costs $12.40...'
>>> pattern = r'''(?x)  # set flag to allow verbose regexps
... ([A-Z]\setminus.)+ # abbreviations, e.g. U.S.A.
... | \w+(-\w+)^*  # words with optional internal hyphens
| \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \
... | \.\.\.
             # ellipsis
... | [][.,;"'?():-_'] # these are separate tokens; includes ], [
   ,,,
>>> nltk.regexp_tokenize(text, pattern)
['That', 'U.S.A.', 'poster-print', 'costs', '$12.40', '...']
```

<!-- Page 41 -->

# Tokenization in languages without spaces

Many languages (like Chinese, Japanese, Thai) don't use spaces to separate words!

How do we decide where the token boundaries should be?

<!-- Page 42 -->

## Word tokenization in Chinese

- Chinese words are composed of characters called "hanzi" (or sometimes just "zi")
- Each one represents a <u>meaning unit</u> called a morpheme.
- Each word has on average 2.4 of them.
- But deciding what counts as a word is complex and not agreed upon.

<!-- Page 43 -->

## How to do word tokenization in Chinese?

•姚明进入总决赛

"Yao Ming reaches the finals"

•3 words?

姚明 进入 总决赛

YaoMing reaches finals

•5 words?

姚 明 进入 总 决赛

Yao Ming reaches overall finals

•7 characters? (don't use words at all):

姚明进入总决

Yao Ming enter enter overall decision game

<!-- Page 44 -->

# Word tokenization / segmentation

- In Chinese it is common to just treat each character (zi) as a token.
  - So the segmentation step is very simple
- In other languages (like Thai and Japanese), more complex word segmentation is required.
  - The standard algorithms are neural sequence models trained by supervised machine learning.

<!-- Page 45 -->

# Another option for text tokenization: Byte Pair Encoding

- Instead of
  - white-space segmentation
  - single-character segmentation
- Use the data to tell us how to tokenize.
- Subword tokenization (because tokens can be parts of words as well as whole words)

<!-- Page 46 -->

## **Subword tokenization**

- Three common algorithms:
  - Byte-Pair Encoding (BPE) (Sennrich et al., 2016)
  - Unigram language modeling tokenization (Kudo, 2018)
  - WordPiece (Schuster and Nakajima, 2012)
- All have 2 parts:
  - A token learner that takes a raw training corpus and induces a vocabulary (a set of tokens).
  - A token segmenter that takes a raw test sentence and tokenizes it according to that vocabulary.

<!-- Page 47 -->

# **Byte Pair Encoding (BPE) token learner**

Let a vocabulary be the set of all individual characters

$$= \{A, B, C, D, ..., a, b, c, d....\}$$

- Repeat:
  - Choose the two symbols that are most frequently adjacent in the training corpus (say 'A', 'B')
  - Add a new merged symbol 'AB' to the vocabulary
  - Replace every adjacent 'A' 'B' in the corpus with 'AB'.
- Until k merges have been done.

<!-- Page 48 -->

# **BPE token learner algorithm**

function BYTE-PAIR ENCODING(strings C, number of merges k) returns vocab V

```
V \leftarrow all unique characters in C # initial set of tokens is characters

for i = 1 to k do # merge tokens til k times

t_L, t_R \leftarrow Most frequent pair of adjacent tokens in C

t_{NEW} \leftarrow t_L + t_R # make new token by concatenating

V \leftarrow V + t_{NEW} # update the vocabulary

Replace each occurrence of t_L, t_R in C with t_{NEW} # and update the corpus

return V
```

<!-- Page 49 -->

# Byte Pair Encoding (BPE) Addendum

Most subword algorithms are run inside space-separated tokens.

```
So we commonly first add a special end-of-word symbol '___' before space in training corpus

Next, separate into letters.
```

```
def add_end_of_word_symbol(text):
  words = text.split() # Split by spaces
  return ' '.join([word+'__' for word in words])

text = "Hello world! This is an example."
  processed_text = add_end_of_word_symbol(text)
  print(processed_text)
```

<!-- Page 50 -->

## **BPE token learner**

Original (very fascinating corpus:

low low low low lowest lowest newer newer newer newer newer wider wider wider new new

Add end-of-word tokens, resulting in this vocabulary:

```
      corpus representation
      vocabulary

      1 o w __
      __, d, e, i, 1, n, o, r, s, t, w

      1 o w e s t __

      n e w e r __

      w i d e r __

      n e w __
```

<!-- Page 51 -->

## **BPE token learner**

# corpus 5

#### vocabulary

\_, d, e, i, l, n, o, r, s, t, w

#### Merge e r to er

#### corpus

5 1 0 w

new\_

#### vocabulary

\_, d, e, i, l, n, o, r, s, t, w, er

<!-- Page 52 -->

## **BPE**

#### corpus

- 5 low\_
- 2 lowest\_
- 6 newer\_
- 3 wider  $\_$
- 2 new\_

#### Merge er \_ to er\_

#### corpus

- 5 low\_
- 2 lowest\_
- 6 newer\_
- 3 wider\_
- 2 new\_

#### vocabulary

\_, d, e, i, l, n, o, r, s, t, w, er

#### vocabulary

\_\_, d, e, i, l, n, o, r, s, t, w, er, er\_\_

<!-- Page 53 -->

#### corpus

- 5 1 o w \_
- 2 lowest\_
- 6 newer\_
- 3 wider\_
- 2 new\_

#### Merge n e to ne

#### corpus

- 5 low\_
- 2 lowest\_
- 6 ne w er\_
- 3 wider\_
- 2 ne w \_

### **BPE**

#### vocabulary

\_\_, d, e, i, l, n, o, r, s, t, w, er, er\_\_

#### vocabulary

 $\_$ , d, e, i, l, n, o, r, s, t, w, er, er $\_$ , ne

<!-- Page 54 -->

## BPE

### The next merges are:

```
      Merge
      Current Vocabulary

      (ne, w)
      __, d, e, i, l, n, o, r, s, t, w, er, er__, ne, new

      (l, o)
      __, d, e, i, l, n, o, r, s, t, w, er, er__, ne, new, lo

      (lo, w)
      __, d, e, i, l, n, o, r, s, t, w, er, er__, ne, new, lo, low, newer__

      (low, __)
      __, d, e, i, l, n, o, r, s, t, w, er, er__, ne, new, lo, low, newer__, low__
```

<!-- Page 55 -->

# **BPE token segmenter** algorithm

On the test data, run each merge learned from the training data:

- Greedily
- In the order we learned them
- (<u>test</u> data frequencies don't play a role, just the training data frequencies)

So: merge every e r to er, then merge er \_ to er\_, etc.

- Result:
  - Test set "n e w e r \_" would be tokenized as a full word
  - Test set "I o w e r \_" would be two tokens: "low er\_"

<!-- Page 56 -->

# **Properties of BPE tokens**

These tokens usually include frequent words and frequent subwords which are often morphemes like *-est* or *-er*

- A morpheme is the smallest meaningbearing unit of a language.
  - unlikeliest has 3 morphemes un-, likely, and est

<!-- Page 57 -->

# Basic Text Processing: Word Normalization & and other issues

- Putting words/tokens in a standard format (normalization)
  - U.S.A. or USA
  - uhhuh or uh-huh
  - Fed or fed
  - am, is, be, are
- This is important, e.g. in Information Extraction and Information Retrieval.

<!-- Page 58 -->

# Case folding

- Applications like IR: reduce all letters to lower case
  - Since users tend to use lower case
  - Possible exception: upper case in mid-sentence?
    - e.g., *General Motors*
    - Fed vs. fed
    - SAIL vs. sail
- For sentiment analysis, MT, Information extraction
  - Case is helpful (*US* versus *us* is important)

<!-- Page 59 -->

## Lemmatization

Represent all words as their lemma, their shared root

- = dictionary headword form:
- am, are, is  $\rightarrow$  be
- car, cars, car's, cars' → car
- Spanish quiero ('I want'), quieres ('you want')
  - → querer 'want'
- He is reading detective stories
  - → He be read detective story

<!-- Page 60 -->

# Lemmatization: done by Morphological Parsing

- Morphemes:
  - The small meaningful units that make up words
  - Stems: The core meaning-bearing units
  - Affixes: Parts that adhere to stems, often with grammatical functions
- Morphological Parsers:
  - Parse cats into two morphemes cat and s
  - Parse Spanish amaren (if in the future "they would love") into morpheme amar 'to love", and the morphological features 3PL and future subjunctive.

<!-- Page 61 -->

## **Stemming**

Reduce terms to stems, chopping off affixes crudely

This was not the map we found in Billy Bones's chest, but an accurate copy, complete in all things-names and heights and soundingswith the single exception of the red crosses and the written notes.

Thi wa not the map we found in Billi Bone s chest but an accur copi complet in all thing name and height and sound with the singl except of the red cross and the written note

<!-- Page 62 -->

## **Porter Stemmer**

- Based on a series of rewrite rules run in series
  - A cascade, in which output of each pass is fed to the next pass
- Some sample rules:

```
ATIONAL \rightarrow ATE (e.g., relational \rightarrow relate)

ING \rightarrow \epsilon if stem contains vowel (e.g., motoring \rightarrow motor)

SSES \rightarrow SS (e.g., grasses \rightarrow grass)
```

<!-- Page 63 -->

# Dealing with complex morphology is necessary for many languages

e.g., the Turkish word: Uygarlastiramadiklarimizdanmissinizcasina `(behaving) as if you are among those whom we could not civilize' Uygar `civilized' + las `become' + tir `cause' + ama `not able' + dik `past' + lar `plural' + imiz 'p1pl' + dan 'abl' + mis 'past' + siniz '2pl' + casina 'as if'

<!-- Page 64 -->

# Sentence Segmentation

- !, ? mostly unambiguous but period "." is very ambiguous
  - Sentence boundary
  - Abbreviations like Inc. or Dr.
  - Numbers like .02% or 4.3
- Common algorithm: Tokenize first: use rules or ML to classify a period as either (a) part of the word or (b) a sentence-boundary.
  - An abbreviation dictionary can help
- Sentence segmentation can then often be done by rules based on this tokenization.

<!-- Page 65 -->

# Minimum Edit Distance

Definition of Minimum Edit Distance

<!-- Page 66 -->

## How similar are two strings?

- Spell correction
  - The user typed "graffe"

Which is closest?

- graf
- graft
- grail
- giraffe

- Computational Biology
  - Align two sequences of nucleotides

AGGCTATCACCTGACCTCCAGGCCGATGCCC
TAGCTATCACGACCGCGGTCGATTTGCCCGAC

Resulting alignment:

```
-AGGCTATCACCTGACCTCCAGGCCGA--TGCCC---
TAG-CTATCAC--GACCGC--GGTCGATTTGCCCGAC
```

Also for Machine Translation, Information Extraction, Speech Recognition

<!-- Page 67 -->

## **Edit Distance**

- Minimum edit distance between two strings: minimum number of <u>editing</u> <u>operations</u>
  - Insertion
  - Deletion
  - Substitution

needed to transform one into the other

<!-- Page 68 -->

## **Minimum Edit Distance**

Two strings and their alignment:

<!-- Page 69 -->

## **Minimum Edit Distance**

```
INTE * NTION
| | | | | | | | | | | | | | | | | | |
```

- If each operation has a cost of 1
  - Distance between these words is 5
- If substitutions cost 2 (Levenshtein)
  - Distance between them is 8

<!-- Page 70 -->

# Alignment in Computational Biology

Given a sequence of bases

AGGCTATCACCTGACCTCCAGGCCGATGCCC
TAGCTATCACGACCGCGGTCGATTTGCCCGAC

An alignment could be:

```
-AGGCTATCACCTGACCTCCAGGCCGA--TGCCC---
TAG-CTATCAC--GACCGC--GGTCGATTTGCCCGAC
```

Given two sequences, align each letter to a letter or gap

<!-- Page 71 -->

### Other uses of Edit Distance in NLP

Evaluating Machine Translation (comparison to reference translations) and speech recognition (compare the output text to a reference transcription)

```
R Spokesman confirms senior government adviser was shot
H Spokesman said the senior adviser was shot dead
S I D
```

- Named Entity Extraction and Entity Coreference
  - IBM Inc. announced today
  - IBM profits
  - Stanford President John Hennessy announced yesterday
  - for Stanford University President John Hennessy

<!-- Page 72 -->

# How to find the Min Edit Distance?

- Searching for a path (sequence of edits) from the start string to the final string:
  - Initial state: the word we're transforming
  - Operators: insert, delete, substitute
  - Goal state: the word we're trying to get to
  - Path cost: what we want to minimize: the number of edits

<!-- Page 73 -->

## Minimum Edit as Search

- But the space of all edit sequences is huge!
  - We can't afford to navigate naïvely
  - Lots of distinct paths wind up at the same state.
    - We don't have to keep track of all of them
    - Just the shortest path to each of those revisited states.

<!-- Page 74 -->

# **Defining Min Edit Distance**

- For two strings
  - X of length n
  - ◆ Y of length *m*
- We define D(i,j) the edit distance between X[1..i] and Y[1..j] (i.e., the first i characters of X and the first j characters of Y)
- The edit distance between X and Y is thus D(n,m)

<!-- Page 75 -->

# **Dynamic Programming for Minimum Edit Distance**

- Dynamic programming: A tabular computation of D(n,m)
- Solving problems by combining solutions to subproblems.
- Bottom-up
  - We compute D(i,j) for small i,j
  - And compute larger D(i,j) based on previously computed smaller values
  - i.e., compute D(*i,j*) for all *i* (0 < *i* < n) and</li>
     *j* (0 < j < m)</li>

<!-- Page 76 -->

# **Defining Min Edit Distance** (Levenshtein)

#### Initialization

$$D(i,0) = i$$

 $D(0,j) = j$

#### Recurrence Relation:

For each
$$i = 1...M$$

For each  $j = 1...N$

$$D(i,j) = \min \begin{cases} D(i-1,j) + 1 \\ D(i,j-1) + 1 \\ D(i-1,j-1) + \begin{cases} 2; \text{ if } X(i) \neq Y(j) \\ 0; \text{ if } X(i) = Y(j) \end{cases}$$
Termination:

#### Termination:

D(N,M) is the distance

<!-- Page 77 -->

## **The Edit Distance Table**

| N | 9 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 |   |   |   |   |   |   |   |   |   |
| Ι | 7 |   |   |   |   |   |   |   |   |   |
| Т | 6 |   |   |   |   |   |   |   |   |   |
| N | 5 |   |   |   |   |   |   |   |   |   |
| Е | 4 |   |   |   |   |   |   |   |   |   |
| Т | 3 |   |   |   |   |   |   |   |   |   |
| N | 2 |   |   |   |   |   |   |   |   |   |
| I | 1 |   |   |   |   |   |   |   |   |   |
| # | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|   | # | Е | X | Е | С | U | Т | I | 0 | N |

<!-- Page 78 -->

## **The Edit Distance Table**

| N | 9 |   |    |                   |       |                                      |         |              |                      |   |
|---|---|---|----|-------------------|-------|--------------------------------------|---------|--------------|----------------------|---|
| 0 | 8 |   |    |                   |       |                                      |         |              |                      |   |
| I | 7 |   |    |                   | [D(   | -1,j) + 1<br>i,j-1) + 1<br>-1,j-1) + |         |              | ı                    |   |
| Т | 6 |   | D( | <i>i,j</i> ) = mi | n ∤D( | i,j-1) + :                           | 1       |              |                      |   |
| N | 5 |   |    |                   | D(    | -1,j-1) +                            | - ∫2; i | if S₁(i) ≠   | • S <sub>2</sub> (j) |   |
| Е | 4 |   |    |                   | •     |                                      | 0; i    | $f S_1(i) =$ | • S <sub>2</sub> (j) |   |
| Т | 3 |   | /  |                   |       |                                      |         |              |                      |   |
| N | 2 |   |    |                   |       |                                      |         |              |                      |   |
| I | 1 |   |    |                   |       |                                      |         |              |                      |   |
| # | 0 | 1 | 2  | 3                 | 4     | 5                                    | 6       | 7            | 8                    | 9 |
|   | # | Е | X  | Е                 | С     | U                                    | Т       | I            | 0                    | N |

<!-- Page 79 -->

## **The Edit Distance Table**

| N | 9 | 8 | 9 | 10 | 11 | 12 | 11 | 10 | 9  | 8  |
|---|---|---|---|----|----|----|----|----|----|----|
| 0 | 8 | 7 | 8 | 9  | 10 | 11 | 10 | 9  | 8  | 9  |
| Ι | 7 | 6 | 7 | 8  | 9  | 10 | 9  | 8  | 9  | 10 |
| Т | 6 | 5 | 6 | 7  | 8  | 9  | 8  | 9  | 10 | 11 |
| N | 5 | 4 | 5 | 6  | 7  | 8  | 9  | 10 | 11 | 10 |
| Е | 4 | 3 | 4 | 5  | 6  | 7  | 8  | 9  | 10 | 9  |
| Т | 3 | 4 | 5 | 6  | 7  | 8  | 7  | 8  | 9  | 8  |
| N | 2 | 3 | 4 | 5  | 6  | 7  | 8  | 7  | 8  | 7  |
| Ι | 1 | 2 | 3 | 4  | 5  | 6  | 7  | 6  | 7  | 8  |
| # | 0 | 1 | 2 | 3  | 4  | 5  | 6  | 7  | 8  | 9  |
|   | # | Е | X | E  | С  | U  | Т  | I  | 0  | N  |

<!-- Page 80 -->

# MED: Backtrace for Computing Alignments

- Edit distance isn't sufficient
  - We often need to align each character of the two strings to each other
- We do this by keeping a "backtrace"
- Every time we enter a cell, remember where we came from
- When we reach the end,
  - Trace back the path from the upper right corner to read off the alignment

<!-- Page 81 -->

## **MinEdit with Backtrace**

| n | 9 | ↓ 8           | <u>/</u> ←↓9         | <b>/</b> ←↓ 10      | <b>/</b> ←↓11 | <b>∠</b> ←↓ 12 | ↓ 11         | ↓ 10        | ↓9           | /8            |  |
|---|---|---------------|----------------------|---------------------|---------------|----------------|--------------|-------------|--------------|---------------|--|
| 0 | 8 | ↓ 7           | <b>/</b> ←↓8         | <u>/</u> ←↓9        | <u> </u>      | <b>/</b> ←↓11  | ↓ 10         | ↓9          | /8           | ← 9           |  |
| i | 7 | ↓6            | <b>∠</b> ←↓7         | <b>∠</b> ←↓8        | <u>/</u> ←↓9  | <u>/</u> ←↓10  | ↓9           | /8          | ← 9          | ← 10          |  |
| t | 6 | ↓ 5           | <u> </u>             | <b>∠</b> ←↓7        | <b>∠</b> ←↓8  | <b>/</b> ←↓9   | <b>√8</b>    | <i>←</i> 9  | ← 10         | ←↓ 11         |  |
| n | 5 | ↓ 4           | <b>∠</b> ←↓5         | <u>√</u> ←↓6        | <b>∠</b> ←↓7  | <b>/</b> ←↓8   | <u>/</u> ←↓9 | <u>√</u> 10 | <u> </u>     | <b>∠</b> ↓ 10 |  |
| e | 4 | ∠3            | ← 4                  | <b>∠</b> ← <b>5</b> | ← 6           | ← 7            | <i>←</i> ↓ 8 | <u>√</u>    | <u>√</u> 10  | ↓9            |  |
| t | 3 | <b>∠</b> ←↓4  | <b>∠</b> ←↓ <b>5</b> | <u>√</u> ←↓6        | <b>∠</b> ←↓7  | <b>∠</b> ←↓8   | ∠ 7          | ←↓ 8        | <u>√</u> —↓9 | ↓8            |  |
| n | 2 | <b>/</b> ←↓3  | <u> </u>             | <b>∠</b> ←↓5        | <u> </u>      | <b>∠</b> ←↓7   | <u> </u>     | ↓ 7         | <b>∠</b> ←↓8 | ∠7            |  |
| i | 1 | <b>∠</b> ←↓ 2 | <b>∠</b> ←↓3         | <b>∠</b> ←↓4        | ∠<↓ 5         | <u> </u>       | ∠←↓ 7        | <b>∠</b> 6  | ← 7          | ← 8           |  |
| # | 0 | 1             | 2                    | 3                   | 4             | 5              | 6            | 7           | 8            | 9             |  |
|   | # | e             | X                    | e                   | c             | u              | t            | i           | 0            | n             |  |

<!-- Page 82 -->

# **Adding Backtrace to** Minimum Edit Distance

#### **Base conditions:**

#### **Termination:**

$$D(i,0) = i$$

$$D(0,j) = j$$

$$D(i,0) = i$$
  $D(0,j) = j$   $D(N,M)$  is distance

Recurrence Relation:

```
For each i = 1...M
            For each j = 1...N
                    D(i,j) = \min \begin{cases} D(i-1,j) + 1 & \text{deletion} \\ D(i,j-1) + 1 & \text{insertion} \\ D(i-1,j-1) + 2; & \text{if } X(i) \neq Y(j) \\ 0 \cdot (i \neq Y(i) = Y(i)) \end{cases}
                                                                                                                                   substitution
                                                                                   0; \text{ if } X(i) = Y(j)
                    ptr(i,j) =
```

<!-- Page 83 -->

## **Result of Backtrace**

Two strings and their alignment:

<!-- Page 84 -->

## **Worst Case Performance**

• Time: O(n\*m)

Space: O(n\*m)

Backtrace O(n+m)

<!-- Page 85 -->

# Weighted Minimum Edit Distance

- Why would we add weights to the computation?
  - Spell Correction: some letters are more likely to be mistyped than others
  - Biology: certain kinds of deletions or insertions are more likely than others

<!-- Page 86 -->

## **Confusion matrix for spelling errors**

| sub[X, Y] | = Substitutio | n of X | (incorrect) | ) for | ·Y | (correct)             | ) |
|-----------|---------------|--------|-------------|-------|----|-----------------------|---|
|           |               |        | (           | ,     | _  | ( , , - , - , - , - , |   |

| X |     |    |    |              | 31  | TOTA | <b>x</b> , 1 | <u>,</u> | Sub | оши | LLIV |    |    | rrect) |    | <i>C</i> , i | · OI | <b>-</b> ( <b>.</b> | ULI | cci) |    |   |     |   |    |     |
|---|-----|----|----|--------------|-----|------|--------------|----------|-----|-----|------|----|----|--------|----|--------------|------|---------------------|-----|------|----|---|-----|---|----|-----|
|   | a   | b  | c  | $\mathbf{d}$ | e   | f    | g            | h        | i   | j   | k    | 1  | m  | n      | 0  | p            | q    | r                   | S   | t    | u  | v | w   | Х | У  | Z   |
| a | 0   | 0  | 7  | 1            | 342 | 0    | 0            | 2        | 118 | 0   | 1    | 0  | 0  | 3      | 76 | 0            | 0    | 1                   | 35  | 9    | 9  | 0 | 1   | 0 | 5  | 0   |
| b | 0   | 0  | 9  | 9            | 2   | 2    | 3            | 1        | 0   | 0   | 0    | 5  | 11 | 5      | 0  | 10           | 0    | 0                   | 2   | I    | 0  | 0 | 8   | 0 | 0  | 0   |
| С | 6   | 5  | 0  | 16           | 0   | 9    | 5            | 0        | 0   | 0   | 1    | 0  | 7  | 9      | 1  | 10           | 2    | 5                   | 39  | 40   | 1  | 3 | 7   | 1 | 1  | 0   |
| d | 1   | 10 | 13 | 0            | 12  | 0    | 5            | 5        | 0   | 0   | 2    | 3  | 7  | 3      | 0  | 1            | 0    | 43                  | 30  | 22   | 0  | 0 | 4   | 0 | 2  | 0   |
| e | 388 | 0  | 3  | 11           | 0   | 2    | 2            | 0        | 89  | 0   | 0    | 3  | 0  | 5      | 93 | 0            | 0    | 14                  | 12  | 6    | 15 | 0 | 1   | 0 | 18 | 0   |
| f | 0   | 15 | 0  | 3            | 1   | 0    | 5            | 2        | 0   | 0   | 0    | 3  | 4  | 1      | 0  | 0            | 0    | 6                   | 4   | 12   | 0  | 0 | 2   | 0 | 0  | 0   |
| g | 4   | 1  | 11 | 11           | 9   | 2    | 0            | 0        | 0   | 1   | 1    | 3  | 0  | 0      | 2  | 1            | 3    | 5                   | 13  | 21   | 0  | 0 | 1   | 0 | 3  | 0   |
| h | 1   | 8  | 0  | 3            | 0   | 0    | 0            | 0        | 0   | 0   | 2    | 0  | 12 | 14     | 2  | 3            | 0    | 3                   | 1   | 11   | 0  | 0 | 2   | 0 | 0  | 0   |
| i | 103 | 0  | 0  | 0            | 146 | 0    | 1            | 0        | 0   | 0   | 0    | 6  | 0  | 0      | 49 | 0            | 0    | 0                   | 2   | 1    | 47 | 0 | 2   | 1 | 15 | 0   |
| j | 0   | 1  | 1  | 9            | 0   | 0    | 1            | 0        | 0   | 0   | 0    | 2  | 1  | 0      | 0  | 0            | 0    | 0                   | 5   | 0    | 0  | 0 | 0   | 0 | 0  | 0   |
| k | 1   | 2  | 8  | 4            | 1   | 1    | 2            | 5        | 0   | 0   | 0    | 0  | 5  | 0      | 2  | 0            | 0    | 0                   | 6   | 0    | 0  | 0 | . 4 | 0 | 0  | 3   |
| 1 | 2   | 10 | 1  | 4            | 0   | 4    | 5            | 6        | 13  | 0   | 1    | 0  | 0  | 14     | 2  | 5            | 0    | 11                  | 10  | 2    | 0  | 0 | 0   | 0 | 0  | 0   |
| m | 1   | 3  | 7  | 8            | 0   | 2    | 0            | 6        | 0   | 0   | 4    | 4  | 0  | 180    | 0  | 6            | 0    | 0                   | 9   | 15   | 13 | 3 | 2   | 2 | 3  | 0   |
| n | 2   | 7  | 6  | 5            | 3   | 0    | 1            | 19       | 1   | 0   | 4    | 35 | 78 | 0      | 0  | 7            | 0    | 28                  | 5   | 7    | 0  | 0 | 1   | 2 | 0  | 2   |
| 0 | 91  | 1  | 1  |              | 116 | 0    | 0            | 0        | 25  | 0   | 2    | 0  | 0  | 0      | 0  | 14           | 0    | 2                   | 4   | 14   | 39 | 0 | 0   | 0 | 18 | 0   |
| p | 0   | 11 | 1  | 2            | 0   | 6    | 5            | 0        | 2   | 9   | 0    | 2  | 7  | 6      | 15 | 0            | 0    | 1                   | 3   | 6    | 0  | 4 | 1   | 0 | 0  | 0   |
| q | 0   | 0  | 1  | 0            | 0   | 0    | 27           | 0        | 0   | 0   | 0    | 0  | 0  | 0      | 0  | 0            | 0    | 0                   | 0   | 0    | 0  | 0 | 0   | 0 | 0  | 0   |
| r | 0   | 14 | 0  | 30           | 12  | 2    | 2            | 8        | 2   | 0   | 5    | 8  | 4  | 20     | 1  | 14           | 0    | 0                   | 12  | 22   | 4  | 0 | 0   | 1 | 0  | 0   |
| s | 11  | 8  | 27 | 33           | 35  | 4    | 0            | 1        | 0   | 1   | 0    | 27 | 0  | 6      | 1  | 7            | 0    | 14                  | 0   | 15   | 0  | 0 | 5   | 3 | 20 | 1   |
| t | 3   | 4  | 9  | 42           | 7   | 5    | 19           | 5        | 0   | 1   | 0    | 14 | 9  | 5      | 5  | 6            | 0    | 11                  | 37  | 0    | 0  | 2 | 19  | 0 | 7  | 6   |
| u | 20  | 0  | 0  | 0            | 44  | 0    | 0            | 0        | 64  | 0   | 0    | 0  | 0  | 2      | 43 | 0            | 0    | 4                   | 0   | 0    | 0  | 0 | 2   | 0 | 8  | 0   |
| v | 0   | 0  | 7  | 0            | 0   | 3    | 0            | 0        | 0   | 0   | 0    | 1  | 0  | 0      | 1  | 0            | 0    | 0                   | 8   | 3    | 0  | 0 | 0   | 0 | 0  | 0   |
| w | 2   | 2  | ı  | 0            | 1   | 0    | 0            | 2        | 0   | 0   | 1    | 0  | 0  | 0      | 0  | 7            | 0    | 6                   | 3   | 3    | 1  | 0 | 0   | 0 | 0  | 0   |
| х | 0   | 0  | 0  | 2            | 0   | 0    | 0            | 0        | 0   | 0   | 0    | 0  | 0  | 0      | 0  | 0            | 0    | 0                   | 9   | 0    | 0  | 0 | 0   | 0 | 0  | 0   |
| У | 0   | 0  | 2  | 0            | 15  | 0    | I            | 7        | 15  | 0   | 0    | 0  | 2  | 0      | 6  | 1            | 0    | 7                   | 36  | 8    | 5  | 0 | 0   | 1 | 0  | 0   |
| z | 0   | 0  | 0  | 7            | 0   | 0    | 0            | 0        | 0   | 0   | 0    | 7  | 5  | 0      | 0  | 0            | 0    | 2                   | 21  | 3    | 0  | 0 | 0   | 0 | 3  | 086 |

<!-- Page 87 -->

<!-- Page 88 -->

## Weighted Min Edit Distance

#### Initialization:

```
D(0,0) = 0

D(i,0) = D(i-1,0) + del[x(i)]; 1 < I \le N

D(0,j) = D(0,j-1) + ins[y(j)]; 1 < j \le M
```

Recurrence Relation:

$$D(i-1,j) + del[x(i)]$$

$$D(i,j) = min \begin{cases} D(i-1,j) + ins[y(j)] \\ D(i-1,j-1) + sub[x(i),y(j)] \end{cases}$$

#### Termination:

D(N,M) is distance

<!-- Page 89 -->

# Where did the name, dynamic programming, come from?

...The 1950s were not good years for mathematical research. [the] Secretary of Defense ...had a pathological fear and hatred of the word, research...

I decided therefore to use the word, "programming".

I wanted to get across the idea that this was dynamic, this was multistage... I thought, let's ... take a word that has an absolutely precise meaning, namely **dynamic**... it's impossible to use the word, **dynamic**, in a pejorative sense. Try thinking of some combination that will possibly give it a pejorative meaning. It's impossible.

Thus, I thought dynamic programming was a good name. It was something not even a Congressman could object to."

<!-- Page 90 -->

#### **Textbook**

Jurafsky, D. and Martin, J.H. (2024) Speech and Language Processing: An Introduction to Natural Language Processing, Computational Linguistics, and Speech Recognition with Language Models (3rd ed. draft), Prentice Hall.

https://web.stanford.edu/~jurafsky/slp3/ed3bookaug20 2024.pdf

The draft version of the 3<sup>rd</sup> edition will be used; it has been updated to include more recent topics such as Vector Semantics and Embeddings, ANNs and Deep Learning for NLP, Transformers, etc.

This course **slides** are largely based on this textbook and its authors' slides with light customisations whenever seen fit.

#### This chapter:

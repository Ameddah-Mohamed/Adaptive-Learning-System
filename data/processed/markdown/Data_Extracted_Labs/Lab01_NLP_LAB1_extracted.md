---
Lab: 01
Title: Introduction to Natural Language Processing with Python and NLTK
Notebook: 01/NLP_LAB1_V1.ipynb
Source_Type: Lab
Version: with_solutions
Visibility: instructor_only
---

# Lab 01: Introduction to Natural Language Processing with Python and NLTK

# Introduction to Natural Language Processing with Python and NLTK

In this notebook, we will explore the basic capabilities of Python's **Natural Language Toolkit (NLTK)** package for text analysis and processing. This lab serves as both a refresher of Python programming concepts and an introduction to fundamental NLP operations.

Natural Language Processing (NLP) is a field that focuses on the interaction between computers and human language. It combines:
- Computer Science
- Artificial Intelligence
- Linguistics

Contents:
- Setting up NLTK
- Basic Text Processing
- Word Frequency Analysis
- Simple Text Statistics
- Working with the Gutenberg Corpus
- Practice Exercises

What you will learn:
- How to install and use NLTK
- Basic text processing techniques
- Working with text data in Python
- Basic text analysis and statistics

Prerequisites:
- Basic Python programming knowledge
- Familiarity with Python data structures (lists, dictionaries)
- Understanding of basic file operations in Python

Source:
- [NLTK Book](http://www.nltk.org/book/)
- [NLTK Documentation](https://www.nltk.org/)
- [Python Documentation](https://docs.python.org/3/)

## Setting up NLTK

First, we need to install NLTK. If you're running this notebook in Colab, run the following cells:

<!-- cell 2 | code -->
```python
import nltk
```

## Downloading NLTK Packages for This Lab

In this lab, we will utilize various Natural Language Toolkit (NLTK) resources to perform text processing and analysis. To ensure that we have all the necessary components, we need to download the following NLTK packages:

1. **punkt**: This package is used for tokenization, which allows us to break down text into individual words or sentences.
2. **averaged_perceptron_tagger**: This package provides a part-of-speech (POS) tagger, which helps us identify the grammatical roles of words in a sentence.
3. **gutenberg**: This package includes a collection of literary texts from Project Gutenberg, which we will use for our text analysis tasks.
4. **stopwords**: This package contains a list of common words (such as 'and', 'the', 'in') that are often filtered out in text processing because they do not add significant meaning.

To facilitate sentence tokenization specifically, the **punkt** package is crucial, as it includes pre-trained models for segmenting text into sentences.

To download these packages, you can execute the following commands in a code cell:

<!-- cell 4 | code -->
```python
# Download the necessary NLTK packages
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger')
nltk.download('gutenberg')
nltk.download('stopwords')
nltk.download('averaged_perceptron_tagger_eng')
```

## Basic Text Processing

Before starting the lab exercises, it's important to familiarize yourself with some key concepts in Natural Language Processing (NLP) using the Natural Language Toolkit (NLTK). To help solidify your understanding, please answer the following questions.

---

### NLTK Basics
Consider the following sentence:

"Amir and Ahmed visited Tamanrasset last summer; they had so much fun. It was a memorable trip filled with adventure."

#### Word Tokenization

Word tokenization allows us to break down text into individual words, or tokens. This process is essential for text analysis, as it enables us to manipulate and analyze each component of the text separately.

- **Question**: How do we tokenize a text into words using NLTK?

  - **Hint**: Look into the `word_tokenize()` function from the `nltk.tokenize` module. This function is specifically designed to split a string into individual words based on whitespace and punctuation.

  - **Task**: Tokenize the provided sentence.  

#### Sentence Tokenization

Sentence tokenization, or sentence segmentation, is the process of dividing a text into its constituent sentences. This is crucial for understanding the structure of a text, as it allows us to analyze individual thoughts or ideas conveyed by each sentence.

- **Question**: How do we split a text into sentences using NLTK?

  - **Hint**: You can use the `sent_tokenize()` function from the `nltk.tokenize` module, which identifies sentence boundaries and separates the text accordingly.

  - **Task**: Apply sentence tokenization to the following text:  
    "Amir and Ahmed visited Tamanrasset last summer; they had so much fun. It was a memorable trip filled with adventure."

#### Part-of-Speech (POS) Tagging

Part-of-Speech (POS) tagging involves assigning grammatical categories to words in a sentence, such as nouns, verbs, and adjectives. This is essential for understanding the structure and meaning of sentences.

- **Question**: What are Part-of-Speech tags, and how can we tag words in a sentence?

  - **Hint**: NLTK has a function called `pos_tag()` that tags words with their respective POS.

  - **Task**: Identify the nouns, verbs, and adjectives using POS tagging in the provided sentence.

<!-- cell 6 | code -->
```python
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk import pos_tag

# Your text for analysis
text = "Amir and Ahmed visited Tamanrasset last summer; they had so much fun. It was a memorable trip filled with adventure."

print("\n=== Basic Text Processing ===")

# 1. Sentence Tokenization
text_sents = nltk.sent_tokenize(text)
print("Sentences:", text_sents)
# 2. Word Tokenization
text_words = [nltk.word_tokenize(sent) for sent in text_sents]
print("Words:", text_words)
# 3. POS Tagging
text_pos = [nltk.pos_tag(word) for word in text_words]
print("POS Tags:", text_pos)
```

**Output:**
```text
=== Basic Text Processing ===
Sentences: ['Amir and Ahmed visited Tamanrasset last summer; they had so much fun.', 'It was a memorable trip filled with adventure.']
Words: [['Amir', 'and', 'Ahmed', 'visited', 'Tamanrasset', 'last', 'summer', ';', 'they', 'had', 'so', 'much', 'fun', '.'], ['It', 'was', 'a', 'memorable', 'trip', 'filled', 'with', 'adventure', '.']]
POS Tags: [[('Amir', 'NNP'), ('and', 'CC'), ('Ahmed', 'NNP'), ('visited', 'VBD'), ('Tamanrasset', 'NNP'), ('last', 'JJ'), ('summer', 'NN'), (';', ':'), ('they', 'PRP'), ('had', 'VBD'), ('so', 'RB'), ('much', 'JJ'), ('fun', 'NN'), ('.', '.')], [('It', 'PRP'), ('was', 'VBD'), ('a', 'DT'), ('memorable', 'JJ'), ('trip', 'NN'), ('filled', 'VBN'), ('with', 'IN'), ('adventure', 'NN'), ('.', '.')]]
```

## Python and NLTK Exercises

In the following exercises, we will use the story **Alice in Wonderland** from the **Gutenberg** corpus.

## Exercise 1: Book Word Analysis

In this exercise, we will analyze the story to extract insights about word usage. We will focus on identifying frequently occurring words, specifically filtering by word length and grammatical categories.

### Objectives

1. **Identify Frequent Words**: Our first task is to write a program that analyzes the text to find the 10 most frequently occurring words that are longer than 5 characters (don't forget to remove the stop words).
   - **Hint**: You may find NLTK's `defaultdict` and `FreqDist` useful for counting word occurrences efficiently.

2. **Analyze Grammatical Categories**: Next, we will extend our analysis to focus on the grammatical categories of words. Specifically, we will identify the 10 most frequently occurring nouns, verbs, and adjectives in the text.
   - This will help us understand the text's focus based on the types of words used.

3. **Visualization**: Finally, we will visualize the top 10 most frequent nouns, verbs, and adjectives using a plot.
   - Visualizing this data will provide a clear representation of the word distribution and help in interpreting the results.

<!-- cell 8 | code -->
```python
import random
from nltk.tokenize import word_tokenize
from nltk import FreqDist, pos_tag
from collections import defaultdict, Counter
import matplotlib.pyplot as plt
from nltk.corpus import gutenberg, stopwords

# Load the "Alice in Wonderland" text from NLTK's Gutenberg corpus
alice_text = gutenberg.raw('carroll-alice.txt')
stop_words = set(stopwords.words('english'))
print("Total characters:", len(alice_text))
print("\nFirst 500 characters:\n", alice_text[:500])


def analyze_book_words():
    """
    Analyzes word frequency and grammatical categories in Alice in Wonderland
    """
    print("\n=== Exercise 1: Book Word Analysis ===")
    words = nltk.word_tokenize(alice_text)
    # removing stop words
    for stop_word in stop_words:
        while stop_word in words:
            words.remove(stop_word)
    # keeping only length>5 for part 1
    part1_words = words
    for word in part1_words:
        if len(word)<5:
            part1_words.remove(word)
    print("1.a counting word occurences using DefaultDict:")
    counts = defaultdict(int)
    for word in part1_words:
        counts[word]+=1
    counter = Counter(counts)
    print(counter.most_common(10))
    print("1.b using FreqDist:")
    freq_dist = nltk.FreqDist(part1_words)
    print(freq_dist.most_common(10))
    
    
    # part 2 : splitting grammatically
    print("\n === part 2 ===")
    tagged_words = nltk.pos_tag(words)
    verbs = [word for word,tag in tagged_words if tag.startswith("VB")]
    nouns = [word for word,tag in tagged_words if tag.startswith("NN")]
    adjs = [word for word,tag in tagged_words if tag.startswith("JJ")]
    frequent_words =  [nltk.FreqDist(verbs).most_common(10),nltk.FreqDist(nouns).most_common(10),nltk.FreqDist(adjs).most_common(10)]
    print(frequent_words)
    
    
    # part 3 : visualization
    print("\n == part 3==")
    # plot all occurences in one bar plot to compare, separate colors for each category
    words = [word for word, count in frequent_words[0]+frequent_words[1]+frequent_words[2]]
    counts = [count for word, count in frequent_words[0]+frequent_words[1]+frequent_words[2]]
    colors = ['r']*10 + ['g']*10 + ['b']*10
    plt.figure(figsize=(12,6))
    plt.bar(words, counts, color=colors)
    plt.xticks(rotation=45)
    plt.title("Top 10 Verbs, Nouns, and Adjectives in Alice in Wonderland")
    plt.xlabel("Words")
    plt.ylabel("Frequency")
    plt.show()
analyze_book_words()
```

**Output:**
```text
Total characters: 144395

First 500 characters:
 [Alice's Adventures in Wonderland by Lewis Carroll 1865]

CHAPTER I. Down the Rabbit-Hole

Alice was beginning to get very tired of sitting by her sister on the
bank, and of having nothing to do: once or twice she had peeped into the
book her sister was reading, but it had no pictures or conversations in
it, 'and what is the use of a book,' thought Alice 'without pictures or
conversation?'

So she was considering in her own mind (as well as she could, for the
hot day made her feel very sleepy an
… (11 more lines)
[plot/image output omitted]
```

### Exercise 2: Text Statistics

Write a program that tracks how often the following main characters appear together within the same paragraph: Alice, Queen, King, Rabbit, Hatter, Duchess.

Output: Display character pairs and the frequency of their co-occurrence.

<!-- cell 10 | code -->
```python
import nltk
import random
from nltk.tokenize import word_tokenize
from nltk import FreqDist, pos_tag
from collections import defaultdict, Counter
import matplotlib.pyplot as plt
from nltk.corpus import gutenberg, stopwords
import itertools
# Load the "Alice in Wonderland" text from NLTK's Gutenberg corpus
alice_text = gutenberg.raw('carroll-alice.txt')
stop_words = set(stopwords.words('english'))
def analyze_character_cooccurrence():
    """Analyze character co-occurrence using NLTK sentence tokenization"""
    print("\n=== Exercise 2: Character Co-occurrence Analysis ===")
    paragraphs = alice_text.split('\n\n')
    paragraphs = [nltk.word_tokenize(p) for p in paragraphs if p.strip()]
    main_characters = {'Alice', 'Queen', 'King', 'Rabbit', 'Hatter', 'Duchess'}
    co_occurrence_counts = defaultdict(int)
    for para in paragraphs:
        present_chars = set([word for word in para if word in main_characters])
        for pair in itertools.combinations(sorted(present_chars),2):
            co_occurrence_counts[pair]+=1
            
    print("pair co-occcurences")
    for pair,count in sorted(co_occurrence_counts.items(),key=lambda x: -x[1]):
        print (f"{pair}:{count}")


analyze_character_cooccurrence()
```

**Output:**
```text
=== Exercise 2: Character Co-occurrence Analysis ===
pair co-occcurences
('Alice', 'Queen'):21
('Alice', 'Rabbit'):16
('Alice', 'Duchess'):14
('Alice', 'King'):9
('Alice', 'Hatter'):8
('King', 'Queen'):8
('Hatter', 'Queen'):6
('King', 'Rabbit'):6
('Duchess', 'Queen'):4
('Duchess', 'Rabbit'):3
('Queen', 'Rabbit'):3
('Hatter', 'King'):2
… (1 more lines)
```

## Exercise 3: Next Word Prediction and Sentence Generation

1. **Next Word Prediction**:
   - Develop a program that predicts the **next word** in a text given a specific word.
   
   Hint: Track the words that most commonly appear **immediately after** the given word in the text.
   
2. **Randomized Word Selection**:
   - Modify the word prediction process so that, for a given word, the next word is chosen **randomly from the top 5 most frequent** words that typically follow it in the text.

3. **Generate a Sentence**:
   - Starting with a given word, generate a sentence of 10 words by predicting the next word based on the previous word in the sentence. Randomly choose the next word from the top 5 most frequent followers.

4. **Optional Question: Next Word Prediction (N-grams)**:
  - Extend the program to predict the next word in a sequence, conditioning the prediction on the words immediately preceding it:
      - Trigram Prediction (2-word History): Modify the word prediction process to use a history of the two previous words (e.g., 'I was'), predict the next word (e.g., 'going'). The next word should be chosen randomly from the top 5 most frequent words that follow that specific two-word sequence in the text.
    - Four-gram Prediction (3-word History): Further modify the prediction process to use a history of the three previous words (e.g., 'I was going'), predict the next word (e.g., 'home'). The next word should be chosen randomly from the top 5 most frequent words that follow that specific three-word sequence in the text.

### Example Output:
- Given the word **"Alice"**, you might generate sentences like:
  - "Alice was beginning to feel very tired of sitting by the"

<!-- cell 12 | code -->
```python
import nltk
import random
from nltk.tokenize import word_tokenize
from nltk import FreqDist, pos_tag
from collections import defaultdict, Counter
import matplotlib.pyplot as plt
from nltk.corpus import gutenberg, stopwords

# Load the "Alice in Wonderland" text from NLTK's Gutenberg corpus
alice_text = gutenberg.raw('carroll-alice.txt')
# NOTE: The original code used 'text' later, replacing with 'alice_text' for consistency
text = alice_text
stop_words = set(stopwords.words('english'))

# Tokenize the text and keep all words, including stop words
def preprocess_text(text):
    # Tokenize the text
    tokens = word_tokenize(text) # Added word_tokenize to complete the function
    tokens = [t.lower() for t in tokens]
    return tokens

tokens = preprocess_text(text)

# Function to track the words that come immediately after a given word (Unigram/Bigram model)
def analyze_next_word(tokens):
    next_word_dict = defaultdict(list)
    # Loop through tokens and collect the next words
    for i in range(len(tokens)-1):
        next_word_dict[tokens[i]].append(tokens[i+1])
    # Core: Store the word following token[i] using token[i] as the key
    return next_word_dict

# Function to track the words that come immediately after a pair of words (Trigram model)
def analyze_next_word_trigram(tokens):
    next_word_trigram_dict = defaultdict(list)
    for i in range(len(tokens)-2):
        next_word_trigram_dict[(tokens[i],tokens[i+1])].append(tokens[i+2])
    # Loop through tokens and collect the next word using the pair (token[i], token[i+1]) as the key
    return next_word_trigram_dict

# Function to track the words that come immediately after three words (Four-gram model)
def analyze_next_word_fourgram(tokens):
    next_word_fourgram_dict = defaultdict(list)
    # Loop through tokens and collect the next word using the triplet (token[i], token[i+1], token[i+2]) as the key
    for i in range(len(tokens)-3):
        next_word_fourgram_dict[(tokens[i], tokens[i+1], tokens[i+2])].append(tokens[i+3])
    return next_word_fourgram_dict


# Sentence generation using predicted next words (Bigram, based on 1 previous word)
def generate_sentence_bigram(start_word, next_word_dict, sentence_length=15):
    sentence = [start_word]
    current_word = start_word
    for  _ in range(sentence_length-1):
        followers= next_word_dict.get(current_word,[])
        if not followers:
            break
        most_common = Counter(followers).most_common(5)
        choices = [word for word, _ in most_common]
        next_word = random.choice(choices)
        sentence.append(next_word)
        current_word=next_word
    return ' '.join(sentence)

# Sentence generation using Trigram prediction (based on 2 previous words)
def generate_sentence_trigram(start_pair, next_word_trigram_dict, sentence_length=15):
    sentence = list(start_pair) # start_pair is a tuple/list of two words
    current_pair = start_pair
    # Generate the rest of the sentence by predicting the next word based on the *last two* words
    for _ in range(sentence_length-2):
        followers = next_word_trigram_dict.get(current_pair,[])
        if not followers:
            break
        most_common = Counter(followers).most_common(5)
        choices = [word for word, _ in most_common]
        next_word = random.choice(choices)
        sentence.append(next_word)
        current_pair = (current_pair[1], next_word)
    return ' '.join(sentence[:sentence_length])

# Sentence generation using Four-gram prediction (based on 3 previous words)
def generate_sentence_fourgram(start_triplet, next_word_fourgram_dict, sentence_length=15):
    sentence = list(start_triplet) # start_triplet is a tuple/list of three words
    # Generate the rest of the sentence by predicting the next word based on the *last three* words
    current_triplet = start_triplet
    for i in range(1,sentence_length):
        followers = next_word_fourgram_dict.get(current_triplet,[])
        if not followers:
            break
        most_common = Counter(followers).most_common(5)
        choices = [word for word , _ in most_common]
        next_word = random.choice(choices)
        sentence.append(next_word)
        current_triplet = (current_triplet[1], current_triplet[2], next_word)
    return ' '.join(sentence[:sentence_length])

# Example usage
start_word = 'alice'
start_pair = ('alice', 'was')
start_triplet = ('alice', 'was', 'beginning')


# Step 1: Analyze next word (Bigram/1-word context) - Replaced old analyze_next_word
next_word_dict = analyze_next_word(tokens)

# Step 2: Analyze next word (Trigram/2-word context) - New for the question
next_word_trigram_dict = analyze_next_word_trigram(tokens)

# Step 3: Analyze next word (Four-gram/3-word context) - New for the question
next_word_fourgram_dict = analyze_next_word_fourgram(tokens)


# Step 4: Generate a sentence using Bigram prediction (1-word context)
print("Generated Sentence (Bigram/1-word Context):")
print(generate_sentence_bigram(start_word, next_word_dict))

# Step 5: Generate a sentence using Trigram prediction (2-word context)
print("\nGenerated Sentence (Trigram/2-word Context):")
print(generate_sentence_trigram(start_pair, next_word_trigram_dict))

# Step 6: Generate a sentence using Four-gram prediction (3-word context)
print("\nGenerated Sentence (Four-gram/3-word Context):")
print(generate_sentence_fourgram(start_triplet, next_word_fourgram_dict))
```

**Output:**
```text
Generated Sentence (Bigram/1-word Context):
alice was the hatter went on , and was , as well enough ! the

Generated Sentence (Trigram/2-word Context):
alice was not marked 'poison , ' she thought ; 'and even if i only

Generated Sentence (Four-gram/3-word Context):
alice was beginning to get very tired of being such a tiny little thing !
```

## Exercise 4: Chapter Vocabulary Profiler

In this exercise, you will create a program that evaluates the vocabulary complexity of each chapter in the story. This analysis will provide insights into the linguistic richness of the chapters by calculating various metrics.

### Objectives

1. **Average Word Length**:
   - Calculate the average length of words in each chapter. This metric helps determine the complexity of the vocabulary used.

2. **Number of Unique Words**:
   - Count the number of unique words in each chapter. This indicates the diversity of the vocabulary.

3. **Frequency of Complex Words**:
   - Identify and count the frequency of complex words, defined as words with more than 5 or 6 letters. This metric highlights the use of advanced vocabulary.

4. **Merging Metrics**:
   - Merge the three metrics—average word length, number of unique words, and frequency of complex words—into a single vocabulary score using the following formula:

   Vocabulary Score = (0.4 * Average Word Length) + (0.4 * Number of Unique Words) + (0.2 * Number of Complex Words)

   Apply this formula to generate a combined score for each chapter, allowing for easier comparison between them.


   Apply this formula to generate a combined score for each chapter, allowing for easier comparison between them.

<!-- cell 14 | code -->
```python
import nltk
from nltk.tokenize import word_tokenize
import matplotlib.pyplot as plt
import re
import string
# Load the "Alice in Wonderland" text from NLTK's Gutenberg corpus
from nltk.corpus import gutenberg
alice_text = gutenberg.raw('carroll-alice.txt')

def average_word_length(tokens):
    lengths = []
    for word in tokens:
        lengths.append(len(word))
    # rounded average length
    avg_length = (sum(lengths)/len(lengths)).__round__()
    return avg_length

def unique_word_count(tokens):
    unique_words = set()
    lower_case_tokens = [t.lower() for t in tokens]
    for word  in lower_case_tokens:
        unique_words.add(word)
    return len(unique_words)

def complex_words_count(tokens):
    long_words_count = 0
    for word in tokens:
        if len(word)>5:
            long_words_count+=1
    return long_words_count

def complexity_score(tokens):
    score = (0.4 * average_word_length(tokens)) + (0.4 * unique_word_count(tokens)) + (0.2 * complex_words_count(tokens))
    return score
def analyze_chapter_vocabulary():
    """Analyze vocabulary complexity of each chapter and sort them by complexity"""
    print("\n=== Exercise 4: Chapter Vocabulary Analysis ===")
    
    # average word length
    
    
    cleaned_text = re.sub(r'\s+',' ',text)
    tokens = word_tokenize(cleaned_text)
    tokens = [re.sub(f"[{re.escape(string.punctuation)}]","",word) for word in tokens]
    tokens = [word for word in tokens if word]
    
    print("Average Word Length" + f" : {average_word_length(tokens)}")
    
    # number of unique words

    print(f"Number of unique words: {unique_word_count(tokens)}")

    # frequency of long words
    
    print(f"complex words frequency: {complex_words_count(tokens)}")
    
    # merged metric for language complexity
   
    print(f"Language Complexity Score: {complexity_score(tokens)}")
    
    # splitting and comparing by chapters
    
    print("=== SPLITTING AND COMPARING CHAPTERS===")
    chapters = cleaned_text.split("CHAPTER")
    chapters.pop(0)
    chapter_tokens = []
    for chapter in chapters:
        chapter_tokens.append(word_tokenize(chapter))
    for tokens in chapter_tokens:
        tokens=[re.sub(f"[{re.escape(string.punctuation)}]","",word) for word in tokens]
        tokens = [word for word in tokens if word]
        print(f"Language Complexity Score: {complexity_score(tokens)}")
        
        
# Call the function
analyze_chapter_vocabulary()
```

**Output:**
```text
=== Exercise 4: Chapter Vocabulary Analysis ===
Average Word Length : 4
Number of unique words: 2590
complex words frequency: 5058
Language Complexity Score: 2049.2
=== SPLITTING AND COMPARING CHAPTERS===
Language Complexity Score: 323.6
Language Complexity Score: 309.8
Language Complexity Score: 284.6
Language Complexity Score: 367.8
Language Complexity Score: 324.8
Language Complexity Score: 361.00000000000006
Language Complexity Score: 322.8
Language Complexity Score: 346.8
… (4 more lines)
```

## Exercise 5: Character Action Tracker

In this exercise, you will develop a program to identify and track the actions (verbs) most commonly associated with the main characters in the story. This analysis will help you understand the behaviors and activities of the characters throughout the narrative.

### Main Characters

For this analysis, we will focus on the following main characters: **Alice, Queen, King, Rabbit, Hatter, Duchess**.

### Objectives

1. **Identify Actions**:
   - Analyze the text to extract **verbs** associated with each main character. This involves tracking the occurrences of verbs that appear within a short context around the character's name.
   - **Hint**: Focus on identifying verbs that occur **within the next 4 words** after the character's name appears in a sentence.

2. **Count and Rank**:
   - Count how many times each verb is associated with each character and rank them to find the most frequent actions.

3. **Output Results**:
   - For each main character, print a list of the top verbs associated with them, along with their frequencies.

<!-- cell 16 | code -->
```python
import nltk
import random
from nltk.tokenize import word_tokenize
from nltk import FreqDist, pos_tag
from collections import defaultdict, Counter
import matplotlib.pyplot as plt
from nltk.corpus import gutenberg, stopwords
# Load the "Alice in Wonderland" text from NLTK's Gutenberg corpus
alice_text = gutenberg.raw('carroll-alice.txt')
stop_words = set(stopwords.words('english'))

def track_character_actions():
    """Track character actions using POS tagging"""
    tokens = word_tokenize(alice_text)
    tagged_tokens = pos_tag(tokens)
    
    main_characters = {'Alice', 'Queen', 'King', 'Rabbit', 'Hatter', 'Duchess'}
    character_actions = defaultdict(list)
    
    for i, (word, tag) in enumerate(tagged_tokens):
        for character in main_characters:
            if word == character:
                for j in range(i+1, min(i+5, len(tagged_tokens))):
                    if tagged_tokens[j][1].startswith("VB"):
                        character_actions[character].append(tagged_tokens[j][0])
    
    for character in sorted(main_characters):
        if character_actions[character]:
            counts = Counter(character_actions[character])
            print(f"\n{character}:")
            for verb, count in counts.most_common(5):
                print(f"  {verb}: {count}")

track_character_actions()
```

**Output:**
```text
Alice:
  was: 33
  had: 18
  said: 14
  thought: 13
  replied: 13

Duchess:
  said: 4
  's: 3
  was: 2
  'and: 2
  took: 2

… (27 more lines)
```

## Exercise 6: Sentence Type Classification

In this exercise, we will categorize sentences in the text based on their type, focusing on **Questions**, **Exclamations**, **Statements**, and **Imperatives**. By analyzing the structure of each sentence, we can gain a better understanding of how characters express themselves and how the narrative develops.

### Tasks

1. **Questions**:
   - Identify sentences that ask for information or clarification.
   - Specifically, we will focus on questions that start with one of the following words:
     - "Who"
     - "What"
     - "Why"
     - "Where"
   - Ensure that these sentences end with a question mark (`?`).

2. **Exclamations**:
   - Identify sentences that express strong emotions or surprise.
   - These sentences typically end with an exclamation mark (`!`).

3. **Statements**:
   - Identify sentences that declare facts or provide information.
   - These sentences usually start with a **noun** or **pronoun** (e.g., "Alice," "She," "The cat").
   - They end with a period (`.`).

4. **Imperatives**:
   - Identify sentences that give commands, requests, or instructions.
   - These sentences usually start with a **verb in its base form** (e.g., "Go," "Run," "Take").
   - They can end with a period (`.`) or an exclamation mark (`!`).


### Tasks to Complete:
- Extract and classify sentences from the text into the four categories mentioned above.
- Print the top 5 sentences from each category to understand the different sentence structures and their usage in the story.

<!-- cell 18 | code -->
```python
import nltk
import matplotlib.pyplot as plt
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk import pos_tag

# Load the "Alice in Wonderland" text from NLTK's Gutenberg corpus
from nltk.corpus import gutenberg
alice_text = gutenberg.raw('carroll-alice.txt')

# Function to check if a word is a noun or pronoun
def is_noun_or_pronoun(word):
    """Check if a word is a noun or pronoun based on its part of speech tag."""
    tokens = word_tokenize(word)
    tagged = pos_tag(tokens)
    tag = tagged[0][1]
    return tag in ['NN', 'NNP', 'NNPS', 'NNS', 'PRP', 'PRP$']


# Function to extract and categorize sentences
def categorize_sentences(text):
    """Categorize sentences into Questions, Exclamations, Statements, and Imperatives."""
    sentences = sent_tokenize(text)

    # Initialize categories
    categories = {'Questions': [], 'Exclamations': [], 'Statements': [], 'Imperatives': []}

    question_words = {'Who', 'What', 'Why', 'Where'}
    
    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
        
        first_word = sentence.split()[0] if sentence.split() else ""
        tokens = word_tokenize(first_word)
        
        if sentence.endswith('?'):
            if first_word in question_words:
                categories['Questions'].append(sentence)
        elif sentence.endswith('!'):
            categories['Exclamations'].append(sentence)
        elif is_noun_or_pronoun(first_word) and sentence.endswith('.'):
            categories['Statements'].append(sentence)
        elif sentence.endswith('.'):
            tagged = pos_tag([first_word])
            if tagged[0][1].startswith('VB'):
                categories['Imperatives'].append(sentence)
    
    return categories

# Categorize the sentences in the text
categories = categorize_sentences(alice_text)

# Function to plot the frequencies of the categories
def plot_category_frequencies(categories):
    """Plot the frequencies of different sentence categories."""
    cat_names = list(categories.keys())
    frequencies = [len(categories[cat]) for cat in cat_names]
    
    plt.figure(figsize=(10, 6))
    plt.bar(cat_names, frequencies, color=['blue', 'red', 'green', 'orange'])
    plt.xlabel('Sentence Category')
    plt.ylabel('Frequency')
    plt.title('Sentence Types in Text')
    plt.show()

# Print top 5 sentences from each category
for category, sentences in categories.items():
    print(f"{category} ({len(sentences)} total):")
    for i, sentence in enumerate(sentences[:5], 1):
        print(f"  {i}. {sentence[:80]}...")
    print()

# Plot the frequencies
plot_category_frequencies(categories)
```

**Output:**
```text
Questions (6 total):
  1. Who ever saw one that size?...
  2. What happened to you?...
  3. Who for such dainties would not stoop?...
  4. Who cares for fish,
   Game, or any other dish?...
  5. Who would not give all else for two
   Pennyworth only of beautiful Soup?...

Exclamations (155 total):
  1. There was nothing so VERY remarkable in that; nor did Alice think it so
VERY muc...
  2. Oh dear!...
  3. thought Alice to herself, 'after such a fall as this, I shall
think nothing of t...
… (24 more lines)
[plot/image output omitted]
```

### Exercise 7: Analysis of Violent Actions and Death Mentions

In this exercise, you will develop a program to identify and analyze sentences in the story that contain mentions of violent actions or death. This analysis aims to explore the themes of violence and mortality within the narrative.

### Tasks

1. **Identify Relevant Sentences**:
   - Write a program that scans the text for sentences containing specific keywords related to violent actions or death. Use the following keywords as indicators:
     - **Death-Related Words**:
       - "kill"
       - "murder"
       - "die"
       - "death"
     - **Violent Action Words**:
       - "attack"
       - "stab"
       - "shoot"
       - "injure"
       - "hurt"
       - "blood"
       - "assault"

2. **Categorize Instances**:
   - After identifying sentences containing the relevant keywords, categorize them into two distinct groups:
     - **Death Indicators**: Sentences containing any of the death-related words.
     - **Violent Actions**: Sentences containing any of the violent action words.

3. **Display Results**:
   - For each category, print the top 10 sentences that correspond to each keyword. This will provide insights into how often these themes appear in the text and in what context.

<!-- cell 20 | code -->
```python
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import gutenberg
from collections import defaultdict

# Load Alice in Wonderland text from the NLTK Gutenberg corpus
alice_text = gutenberg.raw('carroll-alice.txt')

# Keywords related to death and violence
death_related_words = {"kill", "murder", "die", "death"}
violent_action_words = {"attack", "stab", "shoot", "injure", "hurt", "blood", "assault"}


def analyze_violence_and_death(text):
    """Identify and categorize sentences with violent actions or death mentions."""
    sentences = sent_tokenize(text)
    
    death_indicators = defaultdict(list)
    violent_actions = defaultdict(list)
    
    for sentence in sentences:
        sentence_lower = sentence.lower()
        tokens = word_tokenize(sentence_lower)
        
        # Check for death-related words
        for word in death_related_words:
            if word in tokens:
                death_indicators[word].append(sentence)
        
        # Check for violent action words
        for word in violent_action_words:
            if word in tokens:
                violent_actions[word].append(sentence)
    
    return death_indicators, violent_actions


# Analyze the text
death_indicators, violent_actions = analyze_violence_and_death(alice_text)


print("DEATH INDICATORS:")
for word in death_related_words:
    if death_indicators[word]:
        print(f"\n'{word}' ({len(death_indicators[word])} occurrences):")
        for i, sentence in enumerate(death_indicators[word][:10], 1):
            print(f"  {i}. {sentence[:80]}...")

print("VIOLENT ACTIONS:")
for word in violent_action_words:
    if violent_actions[word]:
        print(f"\n'{word}' ({len(violent_actions[word])} occurrences):")
        for i, sentence in enumerate(violent_actions[word][:10], 1):
            print(f"  {i}. {sentence}...")
```

**Output:**
```text
DEATH INDICATORS:

'die' (1 occurrences):
  1. she exclaimed in a tone of great dismay, and
began picking them up again as quic...

'murder' (1 occurrences):
  1. 'IF I don't take this child away with me,'
thought Alice, 'they're sure to kill ...

'death' (1 occurrences):
  1. "I'll be
        judge, I'll
         be jury,"
            Said
… (22 more lines)
```
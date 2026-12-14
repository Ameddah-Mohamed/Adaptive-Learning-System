---
Lab: 01
Title: Introduction to Natural Language Processing with Python and NLTK
Notebook: 01/NLP_LAB1_V1.ipynb
Source_Type: Lab
Version: student
Visibility: student_safe
Student_Source: 01/NLP_LAB1_V1.ipynb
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
# ... your code here

# 1. Sentence Tokenization
# ... your code here
# 2. Word Tokenization
# ... your code here
# 3. POS Tagging
# ... your code here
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
# ... your code here


def analyze_book_words():
    """
    Analyzes word frequency and grammatical categories in Alice in Wonderland
    """
    # ... your code here
    # removing stop words
    # ... your code here
    # keeping only length>5 for part 1
    # ... your code here
    
    
    # part 2 : splitting grammatically
    # ... your code here
    
    
    # part 3 : visualization
    # ... your code here
    # plot all occurences in one bar plot to compare, separate colors for each category
    # ... your code here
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
# ... your code here
def analyze_character_cooccurrence():
    """Analyze character co-occurrence using NLTK sentence tokenization"""
    # ... your code here


# ... your code here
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
# ... your code here
# NOTE: The original code used 'text' later, replacing with 'alice_text' for consistency
# ... your code here

# Tokenize the text and keep all words, including stop words
def preprocess_text(text):
    # Tokenize the text
    # ... your code here

# ... your code here

# Function to track the words that come immediately after a given word (Unigram/Bigram model)
def analyze_next_word(tokens):
    # ... your code here
    # Loop through tokens and collect the next words
    # ... your code here
    # Core: Store the word following token[i] using token[i] as the key
    # ... your code here

# Function to track the words that come immediately after a pair of words (Trigram model)
def analyze_next_word_trigram(tokens):
    # ... your code here
    # Loop through tokens and collect the next word using the pair (token[i], token[i+1]) as the key
    # ... your code here

# Function to track the words that come immediately after three words (Four-gram model)
def analyze_next_word_fourgram(tokens):
    # ... your code here
    # Loop through tokens and collect the next word using the triplet (token[i], token[i+1], token[i+2]) as the key
    # ... your code here


# Sentence generation using predicted next words (Bigram, based on 1 previous word)
def generate_sentence_bigram(start_word, next_word_dict, sentence_length=15):
    # ... your code here

# Sentence generation using Trigram prediction (based on 2 previous words)
def generate_sentence_trigram(start_pair, next_word_trigram_dict, sentence_length=15):
    # ... your code here
    # Generate the rest of the sentence by predicting the next word based on the *last two* words
    # ... your code here

# Sentence generation using Four-gram prediction (based on 3 previous words)
def generate_sentence_fourgram(start_triplet, next_word_fourgram_dict, sentence_length=15):
    # ... your code here
    # Generate the rest of the sentence by predicting the next word based on the *last three* words
    # ... your code here

# Example usage
# ... your code here


# Step 1: Analyze next word (Bigram/1-word context) - Replaced old analyze_next_word
# ... your code here

# Step 2: Analyze next word (Trigram/2-word context) - New for the question
# ... your code here

# Step 3: Analyze next word (Four-gram/3-word context) - New for the question
# ... your code here


# Step 4: Generate a sentence using Bigram prediction (1-word context)
# ... your code here

# Step 5: Generate a sentence using Trigram prediction (2-word context)
# ... your code here

# Step 6: Generate a sentence using Four-gram prediction (3-word context)
# ... your code here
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
# ... your code here

def average_word_length(tokens):
    # ... your code here
    # rounded average length
    # ... your code here

def unique_word_count(tokens):
    # ... your code here

def complex_words_count(tokens):
    # ... your code here

def complexity_score(tokens):
    # ... your code here
def analyze_chapter_vocabulary():
    """Analyze vocabulary complexity of each chapter and sort them by complexity"""
    # ... your code here
    
    # average word length
    
    
    # ... your code here
    
    # number of unique words

    # ... your code here

    # frequency of long words
    
    # ... your code here
    
    # merged metric for language complexity
   
    # ... your code here
    
    # splitting and comparing by chapters
    
    # ... your code here
        
        
# Call the function
# ... your code here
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
# ... your code here

def track_character_actions():
    """Track character actions using POS tagging"""
    # ... your code here

# ... your code here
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
# ... your code here

# Function to check if a word is a noun or pronoun
def is_noun_or_pronoun(word):
    """Check if a word is a noun or pronoun based on its part of speech tag."""
    # ... your code here


# Function to extract and categorize sentences
def categorize_sentences(text):
    """Categorize sentences into Questions, Exclamations, Statements, and Imperatives."""
    # ... your code here

    # Initialize categories
    # ... your code here
        
        # ... your code here
    
    # ... your code here

# Categorize the sentences in the text
# ... your code here

# Function to plot the frequencies of the categories
def plot_category_frequencies(categories):
    """Plot the frequencies of different sentence categories."""
    # ... your code here

# Print top 5 sentences from each category
# ... your code here

# Plot the frequencies
# ... your code here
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
# ... your code here

# Keywords related to death and violence
# ... your code here


def analyze_violence_and_death(text):
    """Identify and categorize sentences with violent actions or death mentions."""
    # ... your code here
        
        # Check for death-related words
        # ... your code here
        
        # Check for violent action words
        # ... your code here
    
    # ... your code here


# Analyze the text
# ... your code here
```
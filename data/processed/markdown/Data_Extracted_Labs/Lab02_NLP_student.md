---
Lab: 02
Title: Lab 2: Regular Expressions, Edit Distance, and Subword Unit Tokenization
Notebook: 02/Lab2_NLP.ipynb
Source_Type: Lab
Version: student
Visibility: student_safe
Student_Source: 02/Lab2_NLP.ipynb
---

# Lab 2: Regular Expressions, Edit Distance, and Subword Unit Tokenization

# Lab 2: Regular Expressions, Edit Distance, and Subword Unit Tokenization

In this lab, we will cover key topics, including regular expressions, edit distance, and subword unit tokenization using Byte Pair Encoding (BPE). This notebook contains exercises that students will need to complete in the code sections. The necessary files will also be provided with this notebook.

## Exercise 1: Basic Regular Expressions

Write regular expressions for the following languages:
1. The set of all alphabetic strings
2. The set of all lower-case alphabetic strings ending in the letter b
3. The set of all strings from the alphabet a,b such that each letter a is immediately preceded by and immediately followed by the letter b

<!-- cell 2 | code -->
```python
import re

# 1. The set of all alphabetic strings
# ... your code here

# 2. The set of all lower-case alphabetic strings ending in the letter b
# ... your code here

# 3. The set of all strings from the alphabet a,b 
# such that each letter a is immediately preceded by and immediately followed by the letter b
# ... your code here
# need to add the ^ symbol for the start of the string 
# Test the regular expressions
# ... your code here
        
# re.match and re.search gives only first result, re.findall returns all matches
```

## Exercise 2: Advanced Regular Expressions

Write regular expressions for the following languages. By "word", we mean an alphabetic string separated from other words by whitespace, any relevant punctuation, line breaks, and so forth.

1. The set of all strings with two consecutive repeated words (e.g., "Humbert Humbert" and "the the" but not "the bug" or "the big bug").
2. All strings that start at the beginning of the line with an integer and that end at the end of the line with a word.
3. All strings that have both the word grotto and the word raven in them (but not, e.g., words like grottos that merely contain the word grotto).
4. Write a pattern that captures the first word of an English sentence along with any ending punctuation if it is concatenated to it.

<!-- cell 4 | code -->
```python
import re
# use a.*a to get from first a to very last a (greedy), use a.*?a to get from first a to second a (lazy)
# we can use (\b\w+\b) 
# 1. Two consecutive repeated words
# ... your code here

# 2. Starts with integer, ends with word
# ... your code here

# 3. Contains both 'grotto' and 'raven' as whole words
# ... your code here

# 4. First word of an English sentence
# ... your code here

# Test the regular expressions
# ... your code here
```

## Exercise 3: Regular Expression for Employee Data Extraction

Using the provided HTML file containing employee information, write regular expressions to extract the following data: Full Name, Email Address, Phone Number, Personal Identification Code, Date of Birth, Website URL, City, Country, Job Title, Department.

Create a regex for each data point and save the extracted employee data in a JSON file.

<!-- cell 6 | code -->
```python
import re
import json

# Read the HTML content from the file
# ... your code here

    # ... your code here

# ... your code here
```

## Exercise 4: Create a Chatbot Inspired by ELIZA

Design a simple chatbot that mimics the style of ELIZA, an early AI program created in 1966 by Joseph Weizenbaum. ELIZA simulated a conversation with a psychotherapist by using pattern matching and simple responses.

<!-- cell 8 | code -->
```python
import re

# Enhanced ELIZA-like chatbot
class ElizaChatbot:
    def __init__(self):
        # ... your code here

    def eliza_response(self, user_input):
        # ... your code here

# Example usage
# ... your code here

    # ... your code here
```

## Exercise 5: Edit Distance

1. Compute the edit distance (using insertion cost 1, deletion cost 1, substitution cost 1) of "leda" to "deal". Show your work (using the edit distance grid).

2. Implement a minimum edit distance algorithm and use your hand-computed results to check your code.

<!-- cell 10 | code -->
```python
# Function to calculate the minimum edit distance between two strings
def edit_distance(s1, s2):
    # ... your code here

    # Create a 2D array to store distances
    # ... your code here

    #your code here

    # Return the minimum edit distance
    # ... your code here

# Function to print the edit distance grid
def print_edit_distance_grid(s1, s2, dp):
    # ... your code here
    #your code here

# Compute and display the edit distance for "leda" to "deal"
# ... your code here

#your code here
```

# Exercise 6: Spell Correction using NLTK

In this exercise, we'll implement spell correction functions using NLTK and the concepts of edit distance.

## Question 1:
Write a function that takes a misspelled word and returns the closest valid word from a given textual corpus using edit distance.

**Hint:** You can use the top 5000 most frequent words from an NLTK Gutenberg text such as 'austen-emma.txt'.

## Question 2:
Use the function you created in Question 1 to correct spelling errors in full sentences.

**Hint:** You can randomly introduce spelling errors into existing sentences from the Gutenberg Corpus available in NLTK by altering long words (those with more than 5 characters) through the insertion of a random character.


## Question 3:
Implement the following steps to evaluate the effectiveness of your spell correction:

1. **Select Sentences**: Choose a set of sentences from the Gutenberg Corpus available in NLTK.
2. **Introduce Spelling Errors**: Randomly alter some long words in each sentence to create spelling errors (through the insertion of a random character). Ensure that only words longer than 5 characters as before.
3. **Correct the Sentences**: Use the function from Question 1 to correct the misspelled words in each altered sentence.
4. **Print Results**: For each original sentence, print the altered sentence and the suggested corrections for the misspelled words.
5. **Calculate Precision**: Evaluate the accuracy of the corrections by calculating the precision of the spell correction method on the provided test set in the code section below.

<!-- cell 12 | code -->
```python
import nltk
from nltk.corpus import gutenberg
from nltk import FreqDist
from nltk.tokenize import word_tokenize
import random
from sklearn.metrics import precision_score
import string

# Step 1: Download necessary NLTK data
# ... your code here

# Define the vocab size
# ... your code here

# Step 2: Load text and tokenize, filtering punctuation and converting to lowercase
# ... your code here

#your own code here ....

# Test on a set of sentences from 'austen-emma.txt'
# ... your code here

#your own code here ....
```

# Exercise 7: Implementing Byte Pair Encoding (BPE) Tokenization

In this exercise, you will implement the Byte Pair Encoding (BPE) tokenization method step by step. Follow the instructions below to build your BPE tokenizer.

### Step 1: Get Vocabulary

Implement the function `get_vocab(sentences)` that takes a list of sentences and returns a dictionary with the counts of each token in the vocabulary.

### Step 2: Get Stats

Implement the function `get_stats(vocab)` that takes the vocabulary dictionary and returns a dictionary of pairs of tokens and their frequencies.

### Step 3: Merge Vocabulary

Implement the function `merge_vocab(vocab, pair)` that takes the vocabulary and a pair of tokens to merge. It should return the updated vocabulary.

### Step 4: BPE

Implement the function `bpe(sentences, num_merges)` that uses the previously defined functions to perform BPE tokenization on the provided sentences.

### Step 5: Apply BPE

Implement the function `apply_bpe(sentence, vocab)` that takes a sentence and the vocabulary and returns the tokenized version of the sentence using BPE.

Once you have completed all steps, test your implementation with sample sentences to observe how the BPE tokenization works. You can adjust the number of merges to see how it affects the tokenization.

<!-- cell 14 | code -->
```python
from collections import defaultdict
import nltk
# ... your code here

# Step 1: Get Vocabulary
def get_vocab(sentences):
    """
    Functionality:
    - This function processes a list of sentences and generates a vocabulary where each word
        is split into individual characters (with an end-of-word marker '</w>'). The vocabulary
        is represented as a dictionary where keys are the tokenized words and values are their
        frequencies.
    - '</w>' is added at the end of each word. This is an "end-of-word" marker, which helps the
         algorithm distinguish between the end of a word and the beginning of the next one.
         It's crucial for maintaining word boundaries during the merging process.
    -  Example:
    sentences = ["low", "lowest"]
    Output vocab: { "l o w </w>": 1, "l o w e s t </w>": 1 }

    Input:
    - sentences: A list of strings (sentences or words) to be processed into the vocabulary.

    Output:
    - vocab: A dictionary where the keys are tokenized versions of words (character-level BPE tokens),
             and the values are the frequency of each word in the input sentences.
    """
    # ... your code here
        # Tokenize the sentence into words
        # ... your code here
            # Split word into characters and add end-of-word marker
            # ... your code here

    # ... your code here

# Step 2: Get Stats
def get_stats(vocab):
    """
    Functionality:
    - This function computes the frequency of each adjacent pair of tokens (bigrams) from the vocabulary.
    - It identifies which pairs of tokens (characters) appear together most frequently.
    - The '</w>' token is treated like any other character in this process.
    Example:
    input vocab = { "l o w </w>": 1, "l o w e s t </w>": 1 }
    output pairs ==> pairs = { ('l', 'o'): 2, ('o', 'w'): 2, ('w', '</w>'): 1, ('w', 'e'): 1, ('e', 's'): 1, ('s', 't'): 1, ('t', '</w>'): 1 }
    Input:
    - vocab: A dictionary where keys are tokenized words (character sequences) and values are frequencies of the words.

    Output:
    - pairs: A dictionary where the keys are pairs of consecutive tokens, and the values are the sum of their
             frequencies across all the words in the vocabulary.
    """
    # ... your code here
        # Get all adjacent pairs in the word
        # ... your code here

    # ... your code here
# Step 3: Merge Vocabulary
def merge_vocab(vocab, pair):
    """
    Functionality:
    This function merges the most frequent pair of tokens in the vocabulary by replacing the pair
    with a single combined token. It updates the vocabulary to reflect this merge.
    Example:
        old vocab = { "l o w </w>": 1, "l o w e s t </w>": 1}
        freq pair = ('o', 'w')
        ==> new vocab = { "l ow </w>": 1, "l ow e s t </w>": 1 }

    Input:
    - vocab: A dictionary where keys are tokenized words (character sequences) and values are frequencies of the words.
    - pair: A tuple containing two tokens (characters) that should be merged.

    Output:
    - new_vocab: A new dictionary where the specified token pair is merged in each word in the vocabulary.
    """
    # ... your code here
    
    # Create the pattern to search for and its replacement
    # ... your code here
        # Replace the pair with merged token
        # ... your code here

    # ... your code here


# Step 4: BPE (Byte Pair Encoding)
def bpe(sentences, num_merges):
    """
    Functionality:
    This function performs the BPE algorithm on a set of sentences, iteratively merging the most
    frequent pairs of tokens until the specified number of merges is reached.

    Input:
    - sentences: A list of strings (sentences or words) to be processed into BPE tokens.
    - num_merges: The number of merges to perform (i.e., how many token pairs to combine).

    Output:
    - vocab: The updated vocabulary after performing the BPE merges.
    - merges: A list of the token pairs that were merged during the BPE process.
    """
    # ... your code here
        
        # ... your code here
        
    # ... your code here

# Step 5: Apply BPE
def apply_bpe(sentence, merges):
    """
    Functionality:
    This function tokenizes a new sentence using the learned BPE merges. It progressively applies
    each merge to the sentence in the order they were learned.

    Input:
    - sentence: A string (word or sentence) to be tokenized using the BPE merges.
    - merges: A list of tuples representing the token pairs that were merged during BPE training.

    Output:
    - A list of tokens representing the sentence after applying BPE tokenization.
    """
    # Tokenize sentence into words
    # ... your code here
        # Start with character-level tokenization
        # ... your code here
        
        # Apply each merge in order
        # ... your code here
                    # Merge the pair
                    # ... your code here
        
        # ... your code here
    
    # ... your code here

# Example Usage
# ... your code here
    # Sample sentences for BPE training
    # ... your code here
    # Perform BPE with a specified number of merges (e.g., 10)
    # ... your code here

    # Apply BPE to a new sentence that wasn't part of the original sentences
    # ... your code here
```

# Exercise 8: Using SentencePiece for Byte Pair Encoding (BPE) Tokenization

In this exercise, you will learn how to use the SentencePiece library to implement Byte Pair Encoding (BPE) for tokenization. Follow the steps below to tokenize text using BPE.

### Step 1: Install SentencePiece

Ensure that you have the SentencePiece library installed in your Python environment. You can install it using pip:

```python
!pip install sentencepiece
```

### Step 2: Prepare Your Text
Load and merge all texts from the Gutenberg corpus available in NLTK. You can use the following code snippet to achieve this:

### Step 3: Train the BPE Model
Utilize SentencePiece to train a BPE model on the merged text. Specify the vocabulary size you want to achieve during the training process. For example:
```python
import sentencepiece as spm

# Train the SentencePiece model
spm.SentencePieceTrainer.Train('--input=merged_gutenberg.txt --model_prefix=m --vocab_size=5000')
```


### Step 4: Tokenize the Text
Once the model is trained, use it to tokenize your text into subword units. You can test the tokenizer with the following sample sentences:

```python
# Load the trained model
sp = spm.SentencePieceProcessor(model_file='m.model')

# Tokenize a sentence
tokens = sp.encode(sentence, out_type=str)
```

### Step 5: What about Arabic Texts !
Try to do the same thing but this time using an Arabic text corpus.

<!-- cell 16 | code -->
```python
# Step 1: Install SentencePiece
# ... your code here

# Step 2: Prepare Your Text
import nltk
from nltk.corpus import gutenberg

# Download the Gutenberg corpus if not already downloaded
# ... your code here

# Get the list of file IDs from the Gutenberg corpus
# ... your code here

# Merge all texts into a single string
# ... your code here

# Write the merged text to a temporary file
# ... your code here
```

## Main differences between our simple BPE implementation and SentencePiece BPE:

### 1. End-of-word marker:
- **Simple BPE:** Uses `</w>` at the end of each word.
- **SentencePiece:** Uses `_` (underscore) at the beginning of each word.

**Example:**
- Simple BPE: `"low</w> est</w>"`
- SentencePiece: `"_low _est"`

---

### 2. Tokenization approach:
- **Simple BPE:** Tokenizes words first, then applies BPE.
- **SentencePiece:** Treats the entire input as a sequence of characters, including spaces.

**Example:**
- Simple BPE: `["low</w>", "est</w>"]`
- SentencePiece: `["", "l", "o", "w", "", "e", "s", "t"]`

---

### 3. Handling of whitespace:
- **Simple BPE:** Whitespace is removed during tokenization.
- **SentencePiece:** Preserves whitespace as part of the tokenization process.

**Example:**
- Simple BPE: `"hello world"` -> `["hello</w>", "world</w>"]`
- SentencePiece: `"hello world"` -> `["_hello", "_world"]`

---

### 4. Subword regularization:
- **Simple BPE:** No built-in regularization.
- **SentencePiece:** Supports subword regularization techniques like BPE-dropout.

---

### 5. Unicode handling:
- **Simple BPE:** Limited Unicode support (depends on NLTK tokenization).
- **SentencePiece:** Full Unicode support, treating each Unicode character as a basic unit.

---

### 6. Vocabulary size control:
- **Simple BPE:** Controlled by number of merge operations.
- **SentencePiece:** Directly specify desired vocabulary size.

---

### 7. Out-of-vocabulary (OOV) handling:
- **Simple BPE:** No specific OOV handling.
- **SentencePiece:** Has built-in OOV handling, often using a special `<unk>` token.

---

### 8. Reversibility:
- **Simple BPE:** Not easily reversible due to `</w>` placement.
- **SentencePiece:** Easily reversible due to `_` placement at word beginnings.

**Example:**
- SentencePiece: `"_app le"` -> `"apple"` (easily reversible)
- Simple BPE: `"app le</w>"` -> `"apple"` (requires special handling of `</w>`)

---

### 9. Efficiency and speed:
- **Simple BPE:** Generally very slow, especially for large datasets.
- **SentencePiece:** Highly optimized for speed and efficiency.
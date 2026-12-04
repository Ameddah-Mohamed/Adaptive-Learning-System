---
Lab: 02
Title: Lab 2: Regular Expressions, Edit Distance, and Subword Unit Tokenization
Notebook: 02/Lab2_NLP.ipynb
Source_Type: Lab
Version: with_solutions
Visibility: instructor_only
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
regex_1 = r'[a-zA-Z]*$'

# 2. The set of all lower-case alphabetic strings ending in the letter b
regex_2 = r'[a-z]*b$'

# 3. The set of all strings from the alphabet a,b 
# such that each letter a is immediately preceded by and immediately followed by the letter b
regex_3 = r'(b(ab|b)*)*$'
# need to add the ^ symbol for the start of the string 
# Test the regular expressions
test_strings = ["",'Hello', 'world', 'abc', 'bab', 'abab','baba', 'babbabbab', 'bababab', 'abba']

for i, (regex,question) in enumerate([(regex_1,"all alphabetic strings"), (regex_2,"all lower-case alphabetic strings ending in a b"), (regex_3,"all strings from the alphabet a,b such that each a is immediately preceded by and immediately followed by a b")], 1):
    print(f"\nTesting regex {regex} which searches for {question}:")
    for test_str in test_strings:
        print(f"\"{test_str}\" matches: {bool(re.match(regex, test_str))}")
        
# re.match and re.search gives only first result, re.findall returns all matches
```

**Output:**
```text
Testing regex [a-zA-Z]*$ which searches for all alphabetic strings:
"" matches: True
"Hello" matches: True
"world" matches: True
"abc" matches: True
"bab" matches: True
"abab" matches: True
"baba" matches: True
"babbabbab" matches: True
"bababab" matches: True
"abba" matches: True

Testing regex [a-z]*b$ which searches for all lower-case alphabetic strings ending in a b:
"" matches: False
… (21 more lines)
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
regex_1 = r'([a-zA-Z]+)\W\1' 

# 2. Starts with integer, ends with word
regex_2 = r'^\d.*[a-zA-Z]+$'

# 3. Contains both 'grotto' and 'raven' as whole words
regex_3 = r'(grotto.*raven)|(raven.*grotto)'

# 4. First word of an English sentence
regex_4 = r'[a-zA-Z]+\b'

# Test the regular expressions
test_strings = [
    "Humbert Humbert is a character character",
    "The big bug",
    "42 is the answer to everything",
    "The raven visited the grotto",
    "Hello, world! How are you?"
]

for i, regex in enumerate([regex_1, regex_2, regex_3, regex_4], 1):
    print(f"\nTesting regex {i}:")
    for test_str in test_strings:
        match = re.search(regex, test_str)
        if match:
            print(f"\"{test_str}\" matches: {match.group()}")
        else:
            print(f"\"{test_str}\" does not match")
```

**Output:**
```text
Testing regex 1:
"Humbert Humbert is a character character" matches: Humbert Humbert
"The big bug" does not match
"42 is the answer to everything" does not match
"The raven visited the grotto" does not match
"Hello, world! How are you?" does not match

Testing regex 2:
"Humbert Humbert is a character character" does not match
"The big bug" does not match
"42 is the answer to everything" matches: 42 is the answer to everything
"The raven visited the grotto" does not match
"Hello, world! How are you?" does not match

… (13 more lines)
```

## Exercise 3: Regular Expression for Employee Data Extraction

Using the provided HTML file containing employee information, write regular expressions to extract the following data: Full Name, Email Address, Phone Number, Personal Identification Code, Date of Birth, Website URL, City, Country, Job Title, Department.

Create a regex for each data point and save the extracted employee data in a JSON file.

<!-- cell 6 | code -->
```python
import re
import json

# Read the HTML content from the file
with open("employee-data-html.html", "r", encoding='utf-8') as f:
    html_content = f.read()

department_pattern = r'<h2>(?:Département|Ressources Humaines)\s+([^<]+)</h2>'

employees_data = re.findall(r'<div class="employee-card">(.*?)</div>', html_content, re.DOTALL)

employees = []

for block in employees_data:
    job_title = re.search(r'<h3>(.*?)</h3>', block)
    name_match = re.search(r'<span class="firstname">([^<]+)</span>\s*<span class="lastname">([^<]+)</span>', block)
    email = re.search(r'Email:\s*([^<\s]+)', block)
    phone = re.search(r'Téléphone:\s*([\+\d\s\(\)]+)', block)
    id_code = re.search(r'Code d\'identification:\s*([A-Za-z0-9#@!*]+)', block)
    birth = re.search(r'Date de naissance:\s*([\d-]+)', block)
    website = re.search(r'Site Web:\s*(https?://[^\s<]+|www\.[^\s<]+)', block)
    city_country = re.search(r'Ville:\s*([^,<]+),\s*([^<]+)', block)
    before = html_content[:html_content.find(block)]
    dept_match = re.findall(department_pattern, before)
    department = dept_match[-1].strip() if dept_match else None

    employees.append({
        "Full Name": f"{name_match.group(1)} {name_match.group(2)}" if name_match else None,
        "Email": email.group(1) if email else None,
        "Phone": phone.group(1).strip() if phone else None,
        "ID Code": id_code.group(1) if id_code else None,
        "Date of Birth": birth.group(1) if birth else None,
        "Website": website.group(1) if website else None,
        "City": city_country.group(1).strip() if city_country else None,
        "Country": city_country.group(2).strip() if city_country else None,
        "Job Title": job_title.group(1) if job_title else None,
        "Department": department
    })

with open("employees.json", "w", encoding="utf-8") as f:
    json.dump(employees, f, indent=4, ensure_ascii=False)

print(f" Finished extracting {len(employees)} employees , file saved to employees.json")
```

**Output:**
```text
Finished extracting 14 employees , file saved to employees.json
```

## Exercise 4: Create a Chatbot Inspired by ELIZA

Design a simple chatbot that mimics the style of ELIZA, an early AI program created in 1966 by Joseph Weizenbaum. ELIZA simulated a conversation with a psychotherapist by using pattern matching and simple responses.

<!-- cell 8 | code -->
```python
import re

# Enhanced ELIZA-like chatbot
class ElizaChatbot:
    def __init__(self):
        self.response_rules = [
            (r'Quit', r'Goodbye! It was nice talking to you.'),
        ]

    def eliza_response(self, user_input):
        for pattern, response in self.response_rules:
            if re.search(pattern, user_input, re.IGNORECASE):
                return response
        return "I didn't quite understand that. Can you elaborate?"

# Example usage
if __name__ == "__main__":
    eliza = ElizaChatbot()
    print("ELIZA: Hello! I'm your virtual assistant. Type 'Quit' to exit.")

    while True:
        user_input = input("You: ")
        print(f"You: {user_input}")  # ✅ echo user input back to output
        if user_input.lower() == 'quit':
            print("ELIZA: Goodbye! It was nice talking to you.")
            break
        print("ELIZA:", eliza.eliza_response(user_input))
```

**Output:**
```text
ELIZA: Hello! I'm your virtual assistant. Type 'Quit' to exit.
You: quit
ELIZA: Goodbye! It was nice talking to you.
```

## Exercise 5: Edit Distance

1. Compute the edit distance (using insertion cost 1, deletion cost 1, substitution cost 1) of "leda" to "deal". Show your work (using the edit distance grid).

2. Implement a minimum edit distance algorithm and use your hand-computed results to check your code.

<!-- cell 10 | code -->
```python
# Function to calculate the minimum edit distance between two strings
def edit_distance(s1, s2):
    m, n = len(s1), len(s2)

    # Create a 2D array to store distances
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    #your code here

    # Return the minimum edit distance
    return dp[m][n]

# Function to print the edit distance grid
def print_edit_distance_grid(s1, s2, dp):
    print(f"Edit distance grid for '{s1}' to '{s2}':")
    #your code here

# Compute and display the edit distance for "leda" to "deal"
source, target = "leda", "deal"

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
nltk.download('punkt')
nltk.download('gutenberg')
nltk.download('words')

# Define the vocab size
Vocab_size = 5000

# Step 2: Load text and tokenize, filtering punctuation and converting to lowercase
tokens = [word.lower() for word in word_tokenize(gutenberg.raw('austen-emma.txt')) if word.isalpha()]

#your own code here ....

# Test on a set of sentences from 'austen-emma.txt'
test_sentences = [
    "She was pleased to have such a friend.",
    "He thought it was a great opportunity.",
    "The sun was shining brightly in the sky.",
    "They were walking towards the market together.",
    "I hope you will come to the party."
]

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
nltk.download('punkt')  # Ensure the Punkt tokenizer is downloaded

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
    vocab = defaultdict(int)
    
    for sentence in sentences:
        # Tokenize the sentence into words
        words = nltk.word_tokenize(sentence.lower())
        for word in words:
            # Split word into characters and add end-of-word marker
            tokenized_word = ' '.join(list(word)) + ' </w>'
            vocab[tokenized_word] += 1

    return vocab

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
    pairs = defaultdict(int)
    
    for word, freq in vocab.items():
        symbols = word.split()
        # Get all adjacent pairs in the word
        for i in range(len(symbols) - 1):
            pair = (symbols[i], symbols[i + 1])
            pairs[pair] += freq

    return pairs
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
    new_vocab = {}
    
    # Create the pattern to search for and its replacement
    bigram = ' '.join(pair)
    replacement = ''.join(pair)
    
    for word, freq in vocab.items():
        # Replace the pair with merged token
        new_word = word.replace(bigram, replacement)
        new_vocab[new_word] = freq

    return new_vocab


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
    vocab = get_vocab(sentences)  
    merges = []  
    for i in range(num_merges):
        pairs = get_stats(vocab)
        
        if not pairs:
            break
        
        best_pair = max(pairs, key=pairs.get)
        
        vocab = merge_vocab(vocab, best_pair)
        
        merges.append(best_pair)
        
    return vocab, merges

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
    words = nltk.word_tokenize(sentence.lower())
    
    result = []
    for word in words:
        # Start with character-level tokenization
        tokens = list(word) + ['</w>']
        
        # Apply each merge in order
        for pair in merges:
            i = 0
            while i < len(tokens) - 1:
                if (tokens[i], tokens[i + 1]) == pair:
                    # Merge the pair
                    tokens = tokens[:i] + [''.join(pair)] + tokens[i + 2:]
                else:
                    i += 1
        
        result.extend(tokens)
    
    return result  # Return the final tokenized sentence as a list of tokens

# Example Usage
if __name__ == "__main__":
    # Sample sentences for BPE training
    sentences = [
        "Low",
        "lowest",
        "the",
        "this",
        "fastest"
    ]
    # Perform BPE with a specified number of merges (e.g., 10)
    num_merges = 10
    vocab, merges = bpe(sentences, num_merges)

    print("Vocabulary after BPE:", vocab)  # Vocabulary after applying the BPE merges
    print("Learned merges:", merges)  # List of merges learned during BPE training

    # Apply BPE to a new sentence that wasn't part of the original sentences
    sentence = "lowder in the"
    tokenized_sentence = apply_bpe(sentence, merges)

    print("Tokenized sentence:", tokenized_sentence)  # Final tokenized version of the input sentence
```

**Output:**
```text
Vocabulary after BPE: defaultdict(<class 'int'>, {})
Learned merges: []
Tokenized sentence: []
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
!pip install sentencepiece

# Step 2: Prepare Your Text
import nltk
from nltk.corpus import gutenberg

# Download the Gutenberg corpus if not already downloaded
nltk.download('gutenberg')

# Get the list of file IDs from the Gutenberg corpus
file_ids = gutenberg.fileids()

# Merge all texts into a single string
merged_text = ""
for file_id in file_ids:
    merged_text += gutenberg.raw(file_id) + "\n"

# Write the merged text to a temporary file
with open('merged_gutenberg.txt', 'w', encoding='utf-8') as f:
    f.write(merged_text)
```

**Output:**
```text
Requirement already satisfied: sentencepiece in /usr/local/lib/python3.10/dist-packages (0.2.0)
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
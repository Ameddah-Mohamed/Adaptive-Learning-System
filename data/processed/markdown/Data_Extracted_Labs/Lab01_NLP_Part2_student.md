---
Lab: 01
Title: ✍️ Exercise 9: Extractive Summarization of Arabic Texts
Notebook: 01/LAB1_NLP_Part2.ipynb
Source_Type: Lab
Version: student
Visibility: student_safe
Student_Source: 01/LAB1_NLP_Part2.ipynb
---

# Lab 01: ✍️ Exercise 9: Extractive Summarization of Arabic Texts

## 🧩 Exercise 8: Comparative Analysis of Arabic and English Corpora

### **Objective**  
In this exercise, you will explore and compare the structural, lexical, and morphological characteristics of Arabic and English texts using **NLTK** and **Camel Tools**.

---

### **Step 1: Load Arabic and English Corpora**

1. Load the Arabic and the English sentences from the toy corpora provided in the notebook.   
2. What initial differences do you notice between Arabic and English sentences in terms of length, punctuation, and readability?

<!-- cell 1 | code -->
```python
!pip install camel-tools nltk datasets pandas tqdm pyarabic -q
!camel_data -i light #all defaults light
```

**Output:**
```text
No new packages will be installed.
```

<!-- cell 2 | code -->
```python
import nltk
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')
```

<!-- cell 3 | code -->
```python
# --- STEP 0: Install Dependencies ---
import os
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk import FreqDist, pos_tag
from tqdm import tqdm
import numpy as np
import collections
import string
from camel_tools.utils.charsets import UNICODE_PUNCT_CHARSET

# --- Import Camel Tools Components ---
from camel_tools.tokenizers.word import simple_word_tokenize
from camel_tools.utils.dediac import dediac_ar
from camel_tools.disambig.mle import MLEDisambiguator
from camel_tools.tagger.default import DefaultTagger


# Initialize the Camel Tools POS Tagger once for efficiency
# ... your code here
```

### **Step 2: Sentence Segmentation and Tokenization**

1. Segment the **Arabic text** into sentences using:
   - `nltk.sent_tokenize()`
2. Print the number of sentences produced by the tokenizer.
3. Then, tokenize the sentences into **words** using both nltk and camel_tools tokenizers using their word-level tools.
   - Compute the **number of tokens** per sentence for both tokenizers.
4. **Question:**  
   What differences do you notice between the two tokenization methods?  
   Which one seems more accurate for Arabic?

<!-- cell 5 | code -->
```python
# ... your code here
```

### **Step 3: Lexical Statistics**

For both the Arabic and English corpora:

1. Count:
   - Total number of **words (tokens)**
   - Number of **unique words**
   - Average number of **words per sentence**
2. Compare the results between Arabic and English.
3. **Question:**  
   Which language shows a higher token variety (unique words)?  
   How might morphology explain this difference?

<!-- cell 7 | code -->
```python
# ... your code here
```

### **Step 4: Effect of Diacritics**

1. Remove **Arabic diacritics** from the Arabic corpus (using camel_tools).  
2. Recompute:
   - Total words
   - Unique words
   - Average words per sentence  
3. Compare the statistics before and after removing diacritics.
4. **Question:**  
   How does removing diacritics affect token counts and vocabulary diversity?

<!-- cell 9 | code -->
```python
# ... your code here
```

### **Step 5: Sentence and Word Length Analysis**

For both Arabic and English corpora:

1. Compute:
   - Average **sentence length** (in characters and in tokens)
   - Average **word length** (in characters)
2. Compare the two languages statistics.
3. **Question:**  
   What do these differences tell you about the structure of Arabic vs. English writing?

4. **POS Tagging (Arabic Only):**  
   - Use `camel_tools` tagger to perform POS tagging on the Arabic sentences.  
   - Examine whether the predicted tags are accurate and meaningful.

<!-- cell 11 | code -->
```python
# ... your code here

# make tags meaningful by grouping them with the words associated
# ... your code here
```

### **Step 6: Part-of-Speech Frequency Comparison**

For both corpora:

1. Identify and count the frequency of:
   - **Nouns**
   - **Verbs**
   - **Adjectives**
2. Print the **top 10 most frequent** ones in each category.
3. Compare Arabic vs. English results.

**Questions:**
- Which language shows a higher proportion of nouns vs. verbs (A higher ratio indicates a prevalence of nouns, while a lower ratio suggests a greater proportion of verbs)?
- Do adjectives appear more frequently in English than Arabic?

<!-- cell 13 | code -->
```python
# ... your code here
```

### **Reflection**

- How do tokenization and diacritics influence Arabic text analysis?
- How might these findings guide NLP preprocessing decisions for multilingual systems?

# ✍️ Exercise 9: Extractive Summarization of Arabic Texts

## 🎯 Objective
In this exercise, you will build a **basic extractive summarizer** for **Arabic scientific texts**.  
Sentences will be scored according to the frequency of important words — specifically **nouns** and **verbs** — and the highest-scoring sentences will form the summary.  
The exercise relies on **NLTK** for sentence segmentation and **Camel Tools** for morphological analysis.

---

## 📚 Corpus: Computer Science Topics
A small Arabic corpus of **six paragraphs** about various computer-science topics is provided.  
Treat **each paragraph as a separate document** to be summarized.

<!-- cell 16 | code -->
```python
import nltk
import math
from camel_tools.utils.dediac import dediac_ar
from camel_tools.tokenizers.word import simple_word_tokenize
from camel_tools.disambig.mle import MLEDisambiguator
from camel_tools.tagger.default import DefaultTagger


# ... your code here

# --- Provided Corpus ---
# ... your code here
```

## 🧩 Step 1: Load and Segment Documents
1. Load the Arabic corpus.  
2. Split it into **six documents** (one per paragraph).  
3. For each document, use sentence segmentation to divide the text into sentences.  
4. **Print the number of sentences** found in the **first document**.

<!-- cell 18 | code -->
```python
# ... your code here
```

---

## ⚙️ Step 2: Preprocessing and Feature Extraction
For every document:

1. **Remove diacritics** from the full text.  
2. **Tokenize** the dediacritized text into words.  
3. Apply **part-of-speech tagging** using Camel Tools.  
4. Identify all unique **nouns** (`noun`, `noun_prop`) and **verbs** (`verb`).  
5. Combine these into a single **set** representing the document’s important words.

**Question:**  
How many unique nouns and verbs are found in the **first document** (on Artificial Intelligence)?

<!-- cell 20 | code -->
```python
# remove diacs, tokenize
# ... your code here

# POS Tagging
# ... your code here

# find unique nouns and verbs
def get_unique_nouns_and_verbs(paragraph):
  # ... your code here

# ... your code here
```

## 🧮 Step 3: Sentence Scoring
For each sentence in a document:

1. Preprocess the sentence (remove diacritics and tokenize).  
2. Count how many of the document’s important nouns and verbs occur in the sentence.  
3. Assign a **score** equal to that count.  
   - A higher score → the sentence is more central to the document’s theme.

**Question:**  
For the **first document**, list each sentence alongside its computed score.

<!-- cell 22 | code -->
```python
# ... your code here
    #only print first doc
    # ... your code here
```

---

## 📝 Step 4: Summary Generation
1. Choose a **summary percentage** (e.g., 40%).  
2. For each document:  
   - Compute the number of sentences to include:  
     ⌈ *number of sentences × summary percentage* ⌉  
     Example: 8 sentences × 0.40 = 3.2 → keep 4 sentences.  
   - Rank all sentences by score (highest → lowest).  
   - Select the top-ranked sentences.  
   - **Preserve their original order** when forming the summary.  
3. For the **first two documents**, display both the **original text** and the **generated summary** for comparison.

---

<!-- cell 24 | code -->
```python
# ... your code here
    # Sort selected sentences by their original order
    # ... your code here
    # Extract just the sentence text
    # ... your code here
    # Join into summary
    # ... your code here

# ... your code here
```

## 💭 Reflection
- What are the **main limitations** of this frequency-based approach to summarization?  
- How might you **improve** the sentence-scoring method to achieve higher-quality summaries?
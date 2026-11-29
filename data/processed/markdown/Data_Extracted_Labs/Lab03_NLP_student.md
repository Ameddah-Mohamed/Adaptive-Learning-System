---
Lab: 03
Title: Lab: N-gram Language Models
Notebook: 03/Lab3_NLP.ipynb
Source_Type: Lab
Version: student
Visibility: student_safe
Student_Source: 03/Lab3_NLP.ipynb
---

# Lab 03: Lab: N-gram Language Models

# Lab: N-gram Language Models

## Objectives
In this lab, you will learn about:
- N-gram language models and probability calculations
- Various smoothing techniques
- Sentence generation using n-gram models
- Model evaluation using perplexity
- Working with Arabic texts.

# Exercise 1: Exploring N-gram Language Models

In this exercise, we will delve into the fundamentals of n-gram language models, a crucial component in natural language processing. N-grams are sequences of words (or tokens) that provide insight into the structure and patterns of language. By analyzing n-grams, we can gain valuable statistics about word occurrences and relationships, which are essential for various applications, including text generation, sentiment analysis, and machine translation.

## Understanding N-grams and Context

An **n-gram** is defined as a contiguous sequence of \( n \) items (typically words) from a given text.

**Context** refers to the preceding words that provide information about the likelihood of a given word occurring after them.

For example, in a bigram $ (w_{i-1}, w_i) $, the context is $ w_{i-1} $. The probability of $ w_i $ given the context $ w_{i-1} $ can be expressed as:

$$
P(w_i \mid w_{i-1}) = \frac{C(w_{i-1}, w_i)}{C(w_{i-1})}
$$

where:
- $ C(w_{i-1}, w_i) $ is the count of the bigram $ (w_{i-1}, w_i) $.
- $ C(w_{i-1}) $ is the count of the context word $ w_{i-1} $.


For trigrams $ (w_{i-2}, w_{i-1}, w_i) $, the context is $ (w_{i-2}, w_{i-1}) $, and the probability can be expressed as:

$$
P(w_i \mid w_{i-2}, w_{i-1}) = \frac{C(w_{i-2}, w_{i-1}, w_i)}{C(w_{i-2}, w_{i-1})}
$$

where:
- $ C(w_{i-2}, w_{i-1}, w_i) $ is the count of the trigram $ (w_{i-2}, w_{i-1}, w_i) $.
- $ C(w_{i-2}, w_{i-1}) $ is the count of the context bigram $ (w_{i-2}, w_{i-1}) $.



This formula provides a way to calculate the conditional probability of a word occurring based on its preceding context, which is critical for modeling language.

## Questions

### Question 1
Write a Python function that takes a set of sentences as input and calculates the statistics of the n-grams (both bigrams and trigrams) along with their respective context counts.

### Question 2
Using the function you wrote in Question 1, compare the probabilities of the following sentences using both bigram and trigram models:
1. "I enjoy Chocolate cake"
2. "I hate Chocolate cake"
3. "He told me about it"

Calculate the probabilities for both sentences using the respective models. What observations can you make about the resulting probabilities? Is there any problems?

### Question 3
For unseen n-grams, assign a small probability of **0.0001** and repeat your calculations. What observations can you make about the resulting probabilities?

### Question 4
Instead of calculating the probabilities directly, use the log probabilities, applying the relation:

$$
\log(P1 \times P2 \times P3) = \log(P1) + \log(P2) + \log(P3)
$$

Recalculate the log probabilities of sentences. What do you notice?

<!-- cell 2 | code -->
```python
import nltk
from nltk import bigrams, trigrams
from collections import Counter
from nltk.tokenize import word_tokenize
import math

# Download required NLTK data
# ... your code here

# Define the corpus (a collection of sentences)
# ... your code here

# ---- Question 1: Calculate n-gram statistics ----

def prepare_sentences(sentences, n):
    """
    Prepare sentences by adding start and end tokens <s> and <\s>.

    Input:
    - sentences: A list of sentences (strings).
    - n: The n-gram size (2 for bigrams, 3 for trigrams).

    Output:
    - A list of tokenized sentences with added start and end tokens.
    """
    # ... your code here

def calculate_ngram_probabilities(sentences, n):
    """
    Calculate n-gram probabilities from sentences.

    Input:
    - sentences: A list of sentences (strings).
    - n: The n-gram size (2 for bigrams, 3 for trigrams).

    Output:
      1. n-gram counts (Counter object).
      2. (n-1)-gram context counts (Counter object).
    """
    # ... your code here

    # Count n-grams and (n-1)-grams
    # ... your code here

        # ... your code here

    # ... your code here


# ---- Question 2 & 3 & 4: Calculate sentence probability ----
def calculate_sentence_probability(sentence, ngram_counts, context_counts, n, unseen_prob=0.0001):
    # ... your code here

        # ... your code here

    # ... your code here


def calculate_log_sentence_probability(sentence, ngram_counts, context_counts, n, unseen_prob=0.0001):
    # ... your code here
        
        # ... your code here
    
    # ... your code here
# Example usage
# ... your code here

# Example sentences
# ... your code here
    # Calculate normal probabilities using bigram and trigram models
    # ... your code here
    # Log probabilities using bigram and trigram models
    # ... your code here
    # Output for bigram model
    # ... your code here
```

# Exercise 2: Smoothing Techniques

In this exercise, we will explore various smoothing techniques used in language models to enhance the accuracy of probability estimates. Smoothing is essential in natural language processing, particularly when dealing with sparse data, where certain n-grams may not appear in the training set, leading to zero probabilities. By applying smoothing methods, we can adjust these probabilities to account for unseen data.

## Purpose of Smoothing in Language Models

Smoothing techniques aim to prevent zero probabilities for n-grams that do not occur in the training corpus. This is particularly important for language models, as a zero probability would imply that a particular sequence of words is impossible, which is not realistic in natural language. Smoothing helps create a more robust model that can generalize better to new, unseen text.

## Smoothing Methods

### 1. Add-One Smoothing
Also known as Laplace smoothing, this method adds one to the count of each n-gram and the vocabulary size to the denominator. The formula for calculating the probability in the case of trigrams is:

$$
P(w_i | w_{i-2}, w_{i-1}) = \frac{C(w_{i-2}, w_{i-1}, w_i) + 1}{C(w_{i-2}, w_{i-1}) + V}
$$

where:
- $ C(w_{i-2}, w_{i-1}, w_i) $ is the count of the trigram $ (w_{i-2}, w_{i-1}, w_i) $.
- $ C(w_{i-2}, w_{i-1}) $ is the count of the context bigram $ (w_{i-2}, w_{i-1}) $.
- $ V $ is the vocabulary size.

### 2. Add-k Smoothing
A generalization of add-one smoothing, this method adds a constant \( k \) (where \( k > 0 \)) to the counts of all n-grams. The probability in the case of trigrams is computed as follows:

$$
P(w_i | w_{i-2}, w_{i-1}) = \frac{C(w_{i-2}, w_{i-1}, w_i) + k}{C(w_{i-2}, w_{i-1}) + k \cdot V}
$$

where \( k \) is a small constant (e.g., \( k=0.5 \)).

### 3. Interpolation
This method combines probabilities from different n-gram models (e.g., unigrams, bigrams, trigrams) using weighted averages. The interpolated probability in case of trigrams can be expressed as:

$$
P_{\text{interp}}(w_i | w_{i-1}) = \lambda_1 P_{1}(w_i) + \lambda_2 P_{2}(w_{i-1}, w_i) + \lambda_3 P_{3}(w_{i-2}, w_{i-1}, w_i)
$$

where $ \lambda_1, \lambda_2, \lambda_3 $ are weights that sum to 1, and $ P_{1}, P_{2}, P_{3} $ are the probabilities from the unigram, bigram, and trigram models, respectively.

### 4. Stupid Backoff
Stupid backoff uses a simple heuristic to handle zero probabilities. If a trigram has a zero probability, it backs off to the lower-order n-grams with discounted probabilities. The probability for trigrams can be expressed as:

$$
P_{\text{backoff}}(w_i | w_{i-2}, w_{i-1}) =
\begin{cases}
\frac{C(w_{i-2}, w_{i-1}, w_i)}{C(w_{i-2}, w_{i-1})} & \text{if } C(w_{i-2}, w_{i-1}, w_i) > 0 \\
\alpha \cdot P_{\text{backoff}}(w_i | w_{i-1}) & \text{otherwise}
\end{cases}
$$

If the bigram probability $ P_{\text{backoff}}(w_i | w_{i-1}) $ is also zero, the model will further back off to the unigram probability:

$$
P_{\text{backoff}}(w_i | w_{i-1}) =
\begin{cases}
\frac{C(w_{i-1}, w_i)}{C(w_{i-1})} & \text{if } C(w_{i-1}, w_i) > 0 \\
\alpha \cdot P_{\text{backoff}}(w_i) & \text{otherwise}
\end{cases}
$$

where $ \alpha $ is a discount factor (typically set to $ 0.4 $ or similar), and $ P_{\text{backoff}}(w_i) $ is the probability of the unigram.


## Questions:
1. Implement the four aforementioned smoothing methods for both bigram and trigram models.

  **Note:** Returns log probability to avoid numerical underflow with long sequences.

2. Using the smoothing methods described above, apply each technique to recalculate the probabilities of the sentences from Exercise 1:

  *   "I enjoy chocolate cake"
  *   "I hate chocolate cake"
  *    "He told me about it"

3. Which smoothing method seems to work best for the test sentences used in exercise 1, and why? Discuss the strengths and weaknesses of each method in the context of the sentences analyzed.

<!-- cell 4 | code -->
```python
import nltk
from nltk import bigrams, trigrams
from collections import Counter
from nltk.tokenize import word_tokenize
import math

def get_vocabulary_size(sentences):
    """
    Helper function to compute the vocabulary size from a list of sentences.

    Parameters:
    - sentences (list): List of strings, each string being a sentence

    Returns:
    - int: Number of unique words in the vocabulary
    """
    # ... your code here


def add_one_smoothing(sentence, ngram_counts, context_counts, vocab_size, n):
    """
    Implements Add-One (Laplace) smoothing for n-gram language models.

    Mathematical equation:
    P(w_i|w_{i-n+1}^{i-1}) = [C(w_{i-n+1}^i) + 1] / [C(w_{i-n+1}^{i-1}) + |V|]

    Parameters:
    - sentence (str): Input sentence to calculate probability for
    - ngram_counts (Counter): Dictionary of n-gram counts from training data
    - context_counts (Counter): Dictionary of (n-1)-gram counts from training data
    - vocab_size (int): Size of vocabulary in training data
    - n (int): Order of n-gram model (2 for bigram, 3 for trigram)

    Returns:
    - float: Log probability of the sentence under the smoothed model
    """
    # ... your code here
        
        # Add-one smoothing formula
        # ... your code here
    

    # ... your code here

def add_k_smoothing(sentence, ngram_counts, context_counts, vocab_size, n, k=0.5):
    """
    Implements Add-k smoothing (also known as Lidstone smoothing) for n-gram language models.

    Mathematical equation:
    P(w_i|w_{i-n+1}^{i-1}) = [C(w_{i-n+1}^i) + k] / [C(w_{i-n+1}^{i-1}) + k|V|]
    where:
    - k is the smoothing parameter (typically 0 < k < 1)
    - C(w_{i-n+1}^i) is the count of the n-gram
    - C(w_{i-n+1}^{i-1}) is the count of the context
    - |V| is the vocabulary size

    Parameters:
    - sentence (str): Input sentence to calculate probability for
    - ngram_counts (Counter): Dictionary of n-gram counts from training data
    - context_counts (Counter): Dictionary of (n-1)-gram counts from training data
    - vocab_size (int): Size of vocabulary in training data
    - n (int): Order of n-gram model (2 for bigram, 3 for trigram)
    - k (float): Smoothing parameter, defaults to 0.5

    Returns:
    - float: Log probability of the sentence under the smoothed model
    """
    # ... your code here

        # Add-k smoothing formula
        # ... your code here
    # your code here

    # ... your code here

def interpolation_smoothing(sentence, unigram_counts, ngram_counts, context_counts,
                          # ... your code here
    """
    Implements linear interpolation smoothing for n-gram models (n=2 or n=3).

    Mathematical equation for bigrams (n=2):
    P(w_i|w_{i-1}) = λ₁P(w_i) + λ₂P(w_i|w_{i-1})

    For trigrams (n=3):
    P(w_i|w_{i-2}w_{i-1}) = λ₁P(w_i) + λ₂P(w_i|w_{i-1}) + λ₃P(w_i|w_{i-2}w_{i-1})

    # We handle the zero probability case (interpolated proba) by using a very small value of 0.0001

    Parameters:
    - sentence (str): Input sentence
    - unigram_counts (Counter): Dictionary of unigram counts
    - ngram_counts (Counter): Dictionary of n-gram counts
    - context_counts (dict): Dictionary of context counts for different n-gram orders
    - total_words (int): Total word count in training data
    - n (int): Order of n-gram model (2 or 3)
    - lambdas (list): Interpolation weights. For bigrams: [λ₁, λ₂], for trigrams: [λ₁, λ₂, λ₃]

    Returns:
    - float: Log probability of the sentence under the interpolated model
    """
    # ... your code here

    # Set default lambdas if not provided
    # ... your code here

    # Add appropriate start/end tokens
    # ... your code here
    # Inside interpolation_smoothing function, after the comment "# your code here":

    # ... your code here
        
        # Unigram probability
        # ... your code here
            # Bigram interpolation
            # ... your code here
        
        # ... your code here
            # Trigram interpolation
            # ... your code here
        
        # Handle zero probability
        # ... your code here

    # ... your code here

def stupid_backoff(sentence, unigram_counts, ngram_counts, total_words,
                  # ... your code here
    """
    Implements Stupid Backoff smoothing for n-gram models (n=2 or n=3).

    Mathematical equation for bigrams (n=2):
    S(w_i|w_{i-1}) =
        count(w_{i-1},w_i) / count(w_{i-1})     if count(w_{i-1},w_i) > 0
        α * count(w_i) / N                       otherwise

    For trigrams (n=3):
    S(w_i|w_{i-2},w_{i-1}) =
        count(w_{i-2},w_{i-1},w_i) / count(w_{i-2},w_{i-1})   if trigram exists
        α * S(w_i|w_{i-1})                                     otherwise

    # We handle the zero probability case (when unigram count is zero) by using a very small value of 0.0001

    Parameters:
    - sentence (str): Input sentence
    - unigram_counts (Counter): Dictionary of unigram counts
    - ngram_counts (dict): Dictionary of n-gram counts for different orders
    - total_words (int): Total word count in training data
    - context_counts (dict): Dictionary of context counts for different n-gram orders
    - n (int): Order of n-gram model (2 or 3)
    - alpha (float): Backoff penalty parameter

    Returns:
    - float: Log score of the sentence
    """
    # ... your code here
        
        # ... your code here
            # Bigram backoff
            # ... your code here
                # Backoff to unigram
                # ... your code here
        
        # ... your code here
            # Trigram backoff
            # ... your code here
                # Backoff to bigram
                # ... your code here
                    # Backoff to unigram
                    # ... your code here
        
        # ... your code here

    # ... your code here



"""
Main function demonstrating the usage of different smoothing methods with both
bigram and trigram models, as well as calculating and printing perplexities.
"""
# ... your code here

# Initialize counts
# ... your code here

# Create separate counters for different n-gram orders
# ... your code here

# Process corpus
# ... your code here

    # Add appropriate padding for different n-grams
    # ... your code here

    # Update counts
    # ... your code here

# ... your code here

# Test sentences
# ... your code here

# Test each smoothing method with both bigrams and trigrams
# ... your code here

    # ... your code here
```

# Exercise 3: Perplexity Evaluation

In this exercise, we will evaluate the performance of your n-gram language model using perplexity. This metric is widely used to assess how well a probability distribution predicts a sample.

## Understanding Perplexity

**Perplexity** is defined as the exponentiation of the average negative log-likelihood of a sequence. It provides insight into how effectively a language model can predict a given sequence of words. A lower perplexity score indicates that the model is more confident in its predictions, while a higher score suggests greater uncertainty.

The formula for calculating perplexity for a test set is:

$$
\text{Perplexity} = e^{-\frac{1}{N} \sum_{i=1}^{N} \log P(w_i | w_{i-1})}
$$

where:
- $N$ is the total number of words in the test set.
- $P(w_i | w_{i-1})$ is the probability of the word $w_i$ given its preceding word $w_{i-1}$ as predicted by your n-gram model.

### Significance of Perplexity

Perplexity is useful for comparing different language models; a model with lower perplexity generally performs better. It effectively captures how well the model generalizes to unseen data.

## Implementation
- Use the testing part to evaluate the two language models built previously using perplexity and using the diffrent smoothing methods.

<!-- cell 6 | code -->
```python
def calculate_perplexity(log_probability, sentence_length):
    """
    Calculate the perplexity of a sentence.

    Parameters:
    - log_probability (float): Total log probability of the sentence
    - sentence_length (int): Length of the sentence in words

    Returns:
    - float: Perplexity of the sentence
    """
    # ... your code here
```

# Exercise 4: Sentence Generation

In this exercise, we will focus on generating sentences using a trained n-gram language model. We will implement a random generation method that selects the next word from the top five most probable words based on a specific context. This will help us understand how context influences word choice in language generation.

## Task: Generate Sentences Using N-gram Models

You will implement a function to generate sentences based on bigram, trigram, and four-gram models. Additionally, you will utilize the Add-One smoothing method to calculate and print the probabilities of the generated sentences.

### Text Corpus

For this exercise, you will use the **Gutenberg corpus** from the NLTK library. You can access this corpus by importing the required module and selecting a suitable text, such as "Alice's Adventures in Wonderland" or any other available text.

### Steps to Complete:

1. **Sampling Sentences**:
   - Implement a function that generates sentences by:
     - Starting with a seed word or phrase.
     - Using the bigram model to select the next word based on the current context.
     - Repeating the process using the trigram model and then the four-gram model.
     - For each generated word, select from the top five most probable candidates.

2. **Calculate Probabilities**:
   - Use different smoothing methods to compute and print the probability of each generated sentence.
   - Analyze which smoothing method yields the best results.

<!-- cell 8 | code -->
```python
import nltk
from nltk.corpus import gutenberg
from collections import Counter, defaultdict
import random

# Download Gutenberg corpus
# ... your code here

# Load a text from Gutenberg corpus
# ... your code here

# Create sentences from the text (group words into sentences)
# ... your code here

# Build n-gram models
def build_ngram_model(sentences, n):
    """Build n-gram counts for generation"""
    # ... your code here
        
        # ... your code here
    
    # ... your code here

def get_top_k_words(context, ngram_model, k=5):
    """Get top k most probable words given a context"""
    # ... your code here

def generate_sentence(ngram_model, n, max_length=20, seed_words=None):
    """
    Generate a sentence using n-gram model
    
    Parameters:
    - ngram_model: Dictionary mapping contexts to possible next words
    - n: Order of n-gram (2 for bigram, 3 for trigram, 4 for 4-gram)
    - max_length: Maximum number of words to generate
    - seed_words: Starting words (if None, start with <s>)
    
    Returns:
    - Generated sentence as string
    """
    # ... your code here
        
        # Get top 5 most probable words
        # ... your code here
        
        # Randomly select from top 5
        # ... your code here
    
    # Remove start tokens and return
    # ... your code here

# Build models
# ... your code here

# Calculate vocabulary size for the corpus
# ... your code here

# Build counts for probability calculation
# ... your code here

# Generate sentences
# ... your code here
    
    # Bigram generation
    # ... your code here
    
    # Calculate probability with Add-One smoothing
    # ... your code here
    
    # Trigram generation
    # ... your code here
    
    # Calculate probability with Add-One smoothing
    # ... your code here
    
    # 4-gram generation
    # ... your code here

# Generate with seed words
# ... your code here
```

# Exercise 5: Simplified Bigram EM Algorithm

## Background
The EM (Expectation-Maximization) algorithm is often used in NLP to optimize mixture weights for combining different language models, such as unigram and bigram models. This exercise explores a simplified version of this approach, focusing on calculating and updating mixture weights for unigram and bigram probabilities using a small corpus.

## Corpus with Sentence Boundaries
We are given a small corpus with three sentences and sentence boundaries, as follows:

1. `a b a`
2. `b c b`
3. `a b c`

## Steps of the EM Algorithm
1. **Initialization**: Start with initial values for the mixture weights: λ₁ = 0.5 and λ₂ = 0.5.
   
2. **E-Step (Expectation Step)**:
   - For each bigram $(w_{i-1}, w_i)$ in the corpus, calculate the combined probability (total_prob) using the current λ values:

$$
\text{total_prob}_{\text{(w_{i-1}, w_i)}} = \lambda_1 \cdot P_{\text{unigram}}(w_i) + \lambda_2 \cdot P_{\text{bigram}}(w_{i-1}, w_i)
$$
     
   - Compute the unigram and bigram contributions for each bigram:
     - **Unigram contribution**: $ \frac{\lambda_1 \cdot P_{\text{unigram}}(w_i)}{\text{total_prob}} $
     - **Bigram contribution**: $ \frac{\lambda_2 \cdot P_{\text{bigram}}(w_{i-1}, w_i)}{\text{total_prob}} $

3. **M-Step (Maximization Step)**:
   - Sum up the unigram and bigram contributions across all bigrams in the corpus.
   - Update the λ values using the total unigram and bigram contributions:
     $$
     \lambda_1 = \frac{\text{Total Unigram Contributions}}{\text{Total Contributions (Unigram + Bigram)}}
     $$
     $$
     \lambda_2 = \frac{\text{Total Bigram Contributions}}{\text{Total Contributions (Unigram + Bigram)}}
     $$

4. **Iteration and Convergence**:
   - Repeat the E-step and M-step until the changes in λ values are below a specified threshold (e.g., 0.001).

## Questions

1. What are the updated values of λ₁ and λ₂ after the first EM step?
2. What are the final values of λ₁ and λ₂ after the algorithm has converged?
3. How many iterations did it take for the algorithm to converge?
4. How would the results change if λ₁ and λ₂ were initialized with different values?

<!-- cell 10 | code -->
```python
from collections import Counter
import nltk

def calculate_em_algorithm(corpus_sentences, initial_lambda1=0.5, initial_lambda2=0.5, 
                          # ... your code here
    """
    Implement EM algorithm for mixture of unigram and bigram models
    
    Parameters:
    - corpus_sentences: List of sentences (as lists of tokens with boundaries)
    - initial_lambda1: Initial weight for unigram
    - initial_lambda2: Initial weight for bigram
    - threshold: Convergence threshold
    - max_iterations: Maximum number of iterations
    
    Returns:
    - Final lambda values and number of iterations
    """
    
    # Initialize lambdas
    # ... your code here
    
    # Calculate unigram probabilities
    # ... your code here
    
    # Calculate bigram probabilities
    # ... your code here
    
    # EM iterations
    # ... your code here
        # E-step: Calculate expected counts
        # ... your code here
                
                # Get probabilities
                # ... your code here
                
                # Calculate total probability
                # ... your code here
                    # Calculate contributions
                    # ... your code here
        
        # M-step: Update lambdas
        # ... your code here
        
        # Check convergence
        # ... your code here
    
    # ... your code here

# Define corpus with sentence boundaries
# ... your code here

# Run EM algorithm with initial values λ₁ = 0.5, λ₂ = 0.5
# ... your code here

# Test with different initial values
# ... your code here
```

# Exercise 6: Training and Evaluating an n-gram Language Model using KenLM

## Objective
Learn to train an n-gram language model using KenLM, apply different smoothing techniques, and evaluate the model’s performance through perplexity. You’ll also print the model vocabulary, calculate sentence probabilities, and generate random sentences.

## Instructions

### 1. Setup
- Load the provided corpus, **"TED2013.ar-en.en,"** and use it to train a KenLM trigram language model.

### 2. Sentence Probability Calculation
- Use the trained model to calculate the probability of a given sentence.

### 3. Sentence Smoothness Evaluation
- Use the model to rank sentences based on their linguistic smoothness.

### 4. Arabic Usage
- Perform the same tasks using the provided Arabic corpus **"TED2013.ar-en.ar,"**.

<!-- cell 12 | code -->
```python
# Step 1: Install KenLM if not already installed
# If KenLM is not installed, use the following command in the terminal to install it:
!pip install kenlm
!git clone https://github.com/kpu/kenlm.git
!cd kenlm && mkdir build && cd build && cmake .. && make -j4
```

**Output:**
```text
Collecting kenlm
  Downloading kenlm-0.3.0.tar.gz (427 kB)
  Installing build dependencies: started
  Installing build dependencies: finished with status 'done'
  Getting requirements to build wheel: started
  Getting requirements to build wheel: finished with status 'done'
  Preparing metadata (pyproject.toml): started
  Preparing metadata (pyproject.toml): finished with status 'done'
Building wheels for collected packages: kenlm
  Building wheel for kenlm (pyproject.toml): started
  Building wheel for kenlm (pyproject.toml): finished with status 'error'
Failed to build kenlm
```

<!-- cell 13 | code -->
```python
!kenlm/build/bin/lmplz -h
```

<!-- cell 14 | code -->
```python
import kenlm
import random
import os
from collections import defaultdict

def train_ngram_model(corpus_path, model_path, order=3):
    """
    Goal:
        Train an n-gram model using KenLM on a specified corpus and save the model.

    Input:
        - corpus_path (str): Path to the corpus text file for training the model.
        - model_path (str): Path to save the trained ARPA model file.
        - order (int): Order of the n-gram model (e.g., 3 for a trigram model).

    Output:
        - Saves the trained model as an ARPA file at the specified model_path.
    """
    from subprocess import run

    # ... your code here

    # Print stdout and stderr to diagnose issues
    # ... your code here

def load_ngram_probabilities(model_path):
    """
    Goal:
        Load n-gram probabilities from an ARPA file into a nested dictionary structure.

    Input:
        - model_path (str): Path to the ARPA model file to load.

    Output:
        - dict: A nested dictionary where each key is a context (tuple of words)
                and values are dictionaries mapping next words to their probabilities.
    """
    # ... your code here

            # ... your code here

    # ... your code here

def calculate_sentence_probability(model, sentence):
    """
    Calculate the probability of a given sentence using the KenLM model.

    Parameters:
        model (kenlm.Model): The trained KenLM model.
        sentence (str): The sentence whose probability needs to be calculated.

    Returns:
        float: The probability of the sentence.
    """
    # Calculate log probability
    # ... your code here

def sort_sentences_by_smoothness(model, test_sentences):
    # ... your code here

    # Sort by score (higher is better/smoother)
    # ... your code here


# ... your code here

# Load the KenLM model
# ... your code here

# Define test sentences
# ... your code here

# Calculate probabilities for sample sentences
# ... your code here
```

# **Appendix: Detailed Calculations for the First EM Step (Exercise 5)**

## Initial Setup
- Initial λ₁ = 0.5, λ₂ = 0.5

## Corpus with Sentence Boundaries
Sentences = [
* `['<s>', 'a', 'b', 'a', '</s>']`,
* `['<s>', 'b', 'c', 'b', '</s>']`,
* `['<s>', 'a', 'b', 'c', '</s>']`
]

## Unigram Counts
- Count of "\<s>": 3
- Count of "a": 3
- Count of "b": 4
- Count of "c": 2
- Count of "\</s>": 3
- **Total** = 15

## Unigram Probabilities
$$
P_{\text{unigram}} =
\begin{cases}
    P(\text{"<s>"}) = \frac{3}{15} = 0.2000 \\
    P(\text{"a"}) = \frac{3}{15} = 0.2000 \\
    P(\text{"b"}) = \frac{4}{15} \approx 0.2667 \\
    P(\text{"c"}) = \frac{2}{15} \approx 0.1333 \\
    P(\text{"</s>"}) = \frac{3}{15} = 0.2000
\end{cases}
$$

## Bigram Counts
- Count of ("\<s>", "a"): 2
- Count of ("\<s>", "b"): 1
- Count of ("a", "b"): 2
- Count of ("b", "a"): 1
- Count of ("b", "c"): 2
- Count of ("c", "b"): 1
- Count of ("a", "\</s>"): 1
- Count of ("b", "\</s>"): 1
- Count of ("c", "\</s>"): 1

## Bigram Probabilities
$$
P_{\text{bigram}} =
\begin{cases}
    P(\text{"<s>", "a"}) = \frac{2}{3} \approx 0.6667 \\
    P(\text{"<s>", "b"}) = \frac{1}{3} \approx 0.3333 \\
    P(\text{"a", "b"}) = \frac{2}{3} \approx 0.6667 \\
    P(\text{"b", "a"}) = \frac{1}{4} = 0.25 \\
    P(\text{"b", "c"}) = \frac{2}{4} = 0.5 \\
    P(\text{"c", "b"}) = \frac{1}{2} = 0.5 \\
    P(\text{"a", "</s>"}) = \frac{1}{3} \approx 0.3333 \\
    P(\text{"b", "</s>"}) = \frac{1}{4} = 0.25 \\
    P(\text{"c", "</s>"}) = \frac{1}{2} = 0.5
\end{cases}
$$

# Step 1: E-Step Calculation for Each Sentence

We will be using the below formula for calculating $\text{total\_prob}$ for the bigram $(w_{i-1}, w_i)$ which combines the unigram and bigram probabilities using the initial values of $\lambda_1$ and $\lambda_2$:

$$
\text{total_prob}_{\text{(w_{i-1}, w_i)}} = \lambda_1 \cdot P_{\text{unigram}}(w_i) + \lambda_2 \cdot P_{\text{bigram}}(w_{i-1}, w_i)
$$
### First Sentence: ["\<s>", "a", "b", "a", "\</s>"]

1. **Bigram ("\<s>", "a")**
   - $\text{total_prob} = 0.5 \times 0.2000 + 0.5 \times 0.6667 = 0.4334$
   - $\text{unigram_contribution} = \frac{(0.5 \times 0.2000)}{0.4334} = 0.2307$
   - $\text{bigram_contribution} = \frac{(0.5 \times 0.6667)}{0.4334} = 0.7693$

2. **Bigram ("a", "b")**
   - $ \text{total_prob} = 0.5 \times 0.2667 + 0.5 \times 0.6667 = 0.4667 $
   - $ \text{unigram_contribution} = \frac{(0.5 \times 0.2667)}{0.4667} = 0.2857 $
   - $ \text{bigram_contribution} = \frac{(0.5 \times 0.6667)}{0.4667} = 0.7143 $

3. **Bigram ("b", "a")**
   - $ \text{total_prob} = 0.5 \times 0.2000 + 0.5 \times 0.2500 = 0.2250 $
   - $ \text{unigram_contribution} = \frac{(0.5 \times 0.2000)}{0.2250} = 0.4444 $
   - $ \text{bigram_contribution} = \frac{(0.5 \times 0.2500)}{0.2250} = 0.5556 $

4. **Bigram ("a", "\</s>")**
   - $ \text{total_prob} = 0.5 \times 0.2000 + 0.5 \times 0.3333 = 0.2667 $
   - $ \text{unigram_contribution} = \frac{(0.5 \times 0.2000)}{0.2667} = 0.3750 $
   - $ \text{bigram_contribution} = \frac{(0.5 \times 0.3333)}{0.2667} = 0.6250 $

**Total for first sentence:**
- **Unigram contributions**: $0.2307 + 0.2857 + 0.4444 + 0.3750 = 1.3358$
- **Bigram contributions**: $0.7693 + 0.7143 + 0.5556 + 0.6250 = 2.6642$

### Second Sentence: ["\<s>", "b", "c", "b", "\</s>"]

1. **Bigram ("\<s>", "b")**
   - $ \text{total_prob} = 0.5 \times 0.2667 + 0.5 \times 0.3333 = 0.3000 $
   - $ \text{unigram_contribution} = \frac{(0.5 \times 0.2667)}{0.3000} = 0.4445 $
   - $ \text{bigram_contribution} = \frac{(0.5 \times 0.3333)}{0.3000} = 0.5555 $

2. **Bigram ("b", "c")**
   - $ \text{total_prob} = 0.5 \times 0.1333 + 0.5 \times 0.5000 = 0.3167 $
   - $ \text{unigram_contribution} = \frac{(0.5 \times 0.1333)}{0.3167} = 0.2105 $
   - $ \text{bigram_contribution} = \frac{(0.5 \times 0.5000)}{0.3167} = 0.7895 $

3. **Bigram ("c", "b")**
   - $ \text{total_prob} = 0.5 \times 0.2667 + 0.5 \times 0.5000 = 0.3834 $
   - $ \text{unigram_contribution} = \frac{(0.5 \times 0.2667)}{0.3834} = 0.3478 $
   - $ \text{bigram_contribution} = \frac{(0.5 \times 0.5000)}{0.3834} = 0.6522 $

4. **Bigram ("b", "\</s>")**
   - $ \text{total_prob} = 0.5 \times 0.2000 + 0.5 \times 0.2500 = 0.2250 $
   - $ \text{unigram_contribution} = \frac{(0.5 \times 0.2000)}{0.2250} = 0.4444 $
   - $ \text{bigram_contribution} = \frac{(0.5 \times 0.2500)}{0.2250} = 0.5556 $

**Total for second sentence:**
- **Unigram contributions**: $0.4445 + 0.2105 + 0.3478 + 0.4444 = 1.4472$
- **Bigram contributions**: $0.5555 + 0.7895 + 0.6522 + 0.5556 = 2.5528$

### Third Sentence: ["\<s>", "a", "b", "c", "\</s>"]

1. **Bigram ("\<s>", "a")**
   - $ \text{total_prob} = 0.5 \times 0.2000 + 0.5 \times 0.6667 = 0.4334 $
   - $ \text{unigram_contribution} = \frac{(0.5 \times 0.2000)}{0.4334} = 0.2307 $
   - $ \text{bigram_contribution} = \frac{(0.5 \times 0.6667)}{0.4334} = 0.7693 $

2. **Bigram ("a", "b")**
   - $ \text{total_prob} = 0.5 \times 0.2667 + 0.5 \times 0.6667 = 0.4667 $
   - $ \text{unigram_contribution} = \frac{(0.5 \times 0.2667)}{0.4667} = 0.2857 $
   - $ \text{bigram_contribution} = \frac{(0.5 \times 0.6667)}{0.4667} = 0.7143 $

3. **Bigram ("b", "c")**
   - $ \text{total_prob} = 0.5 \times 0.1333 + 0.5 \times 0.5000 = 0.3167 $
   - $ \text{unigram_contribution} = \frac{(0.5 \times 0.1333)}{0.3167} = 0.2105 $
   - $ \text{bigram_contribution} = \frac{(0.5 \times 0.5000)}{0.3167} = 0.7895 $

4. **Bigram ("c", "\</s>")**
   - $ \text{total_prob} = 0.5 \times 0.2000 + 0.5 \times 0.5000 = 0.3500 $
   - $ \text{unigram_contribution} = \frac{(0.5 \times 0.2000)}{0.3500} = 0.2857 $
   - $ \text{bigram_contribution} = \frac{(0.5 \times 0.5000)}{0.3500} = 0.7143 $

**Total for third sentence:**
- **Unigram contributions**: $0.2307 + 0.2857 + 0.2105 + 0.2857 = 1.0126$
- **Bigram contributions**: $0.7693 + 0.7143 + 0.7895 + 0.7143 = 2.9874$

# Step 2: M-Step - Calculate Updated Lambda Values
Using the total expected counts to update λ values:
- **Total unigram contributions**: $1.3358 + 1.4472 + 1.0126 = 3.7956$
- **Total bigram contributions**: $2.6642 + 2.5528 + 2.9874 = 8.2044$

Updated λ values:
$$
λ₁ = \frac{3.7956}{12.0} = 0.3163
$$
$$
λ₂ = \frac{8.2044}{12.0} = 0.6837
$$

# Final Lambda Values
- $λ₁ = 0.3163$
- $λ₂ = 0.6837$
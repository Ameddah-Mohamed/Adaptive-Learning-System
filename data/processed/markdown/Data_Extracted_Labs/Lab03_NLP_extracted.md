---
Lab: 03
Title: Lab: N-gram Language Models
Notebook: 03/Lab3_NLP.ipynb
Source_Type: Lab
Version: with_solutions
Visibility: instructor_only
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
nltk.download('punkt')

# Define the corpus (a collection of sentences)
corpus = [
    "I love chocolate cake",
    "I love chocolate ice cream",
    "I love cookies",
    "I enjoy vanilla cake",
    "I enjoy vanilla ice cream",
    "I enjoy cookies",
    "Chocolate is my favorite",
    "Vanilla cookies are great",
    "Chocolate cookies are also great"
]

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
    processed = []

    for sentence in sentences:
        tokens = word_tokenize(sentence.lower())
        if n == 2:
            tokens = ['<s>'] + tokens + ['</s>']
        elif n == 3:
            tokens = ['<s>', '<s>'] + tokens + ['</s>']
        processed.append(tokens)

    return processed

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
    processed_sentences = prepare_sentences(sentences, n)

    # Count n-grams and (n-1)-grams
    ngram_counts = Counter()
    context_counts = Counter()

    for tokens in processed_sentences:
        if n == 2:
            ngrams_list = list(bigrams(tokens))
            contexts_list = list(nltk.ngrams(tokens, n - 1))
        elif n == 3:
            ngrams_list = list(trigrams(tokens))
            contexts_list = list(nltk.ngrams(tokens, n - 1))

        ngram_counts.update(ngrams_list)
        context_counts.update(contexts_list)

    return ngram_counts, context_counts


# ---- Question 2 & 3 & 4: Calculate sentence probability ----
def calculate_sentence_probability(sentence, ngram_counts, context_counts, n, unseen_prob=0.0001):
    tokens = word_tokenize(sentence.lower())

    if n == 2:
        tokens = ['<s>'] + tokens + ['</s>']
        ngrams = list(bigrams(tokens))
    elif n == 3:
        tokens = ['<s>', '<s>'] + tokens + ['</s>']
        ngrams = list(trigrams(tokens))

    sentence_probability = 1.0

    for ngram in ngrams:
        context = ngram[:-1]
        ngram_count = ngram_counts[ngram]
        context_count = context_counts[context]

        if context_count == 0 or ngram_count == 0:
            probability = unseen_prob  # Use small probability instead of 0
        else:
            probability = ngram_count / context_count

        sentence_probability *= probability

    return sentence_probability


def calculate_log_sentence_probability(sentence, ngram_counts, context_counts, n, unseen_prob=0.0001):
    tokens = word_tokenize(sentence.lower())

    if n == 2:
        tokens = ['<s>'] + tokens + ['</s>']
        ngrams = list(bigrams(tokens))
    elif n == 3:
        tokens = ['<s>', '<s>'] + tokens + ['</s>']
        ngrams = list(trigrams(tokens))

    log_sentence_probability = 0.0

    for ngram in ngrams:
        context = ngram[:-1]
        ngram_count = ngram_counts[ngram]
        context_count = context_counts[context]
        
        if context_count == 0 or ngram_count == 0:
            probability = unseen_prob  # Use small probability
        else:
            probability = ngram_count / context_count
        
        log_sentence_probability += math.log(probability)
    
    return log_sentence_probability
# Example usage
bigram_counts, bigram_contexts = calculate_ngram_probabilities(corpus, 2)
trigram_counts, trigram_contexts = calculate_ngram_probabilities(corpus, 3)

# Example sentences
test_sentences = [
    "I enjoy chocolate cake",
    "I hate chocolate cake",
    "He told me about it"
]

for sent in test_sentences:
    print("\t\t---------------------------\t\t")
    # Calculate normal probabilities using bigram and trigram models
    bigram_sentence_prob = calculate_sentence_probability(sent, bigram_counts, bigram_contexts, 2)
    print(f"Bigram model probability of '{sent}': {bigram_sentence_prob}")
print("----------------------------------------------------------------")
for sent in test_sentences:
    print("\t\t---------------------------\t\t")
    # Log probabilities using bigram and trigram models
    log_bigram_sentence_prob = calculate_log_sentence_probability(sent, bigram_counts, bigram_contexts, 2)
    # Output for bigram model
    print(f"Log bigram model probability of '{sent}': {log_bigram_sentence_prob}")
print("----------------------------------------------------------------")
```

**Output:**
```text
---------------------------
Bigram model probability of 'I enjoy chocolate cake': 8.333333333333334e-06
		---------------------------
Bigram model probability of 'I hate chocolate cake': 1.666666666666667e-09
		---------------------------
Bigram model probability of 'He told me about it': 1.0000000000000001e-24
----------------------------------------------------------------
		---------------------------
Log bigram model probability of 'I enjoy chocolate cake': -11.695247021764182
		---------------------------
Log bigram model probability of 'I hate chocolate cake': -20.212440213180418
		---------------------------
Log bigram model probability of 'He told me about it': -55.26204223185709
----------------------------------------------------------------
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
    vocab = set()

    for sentence in sentences:
        tokens = word_tokenize(sentence.lower())
        vocab.update(tokens)

    return len(vocab)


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
    tokens = word_tokenize(sentence.lower())
    tokens = ['<s>'] * (n - 1) + tokens + ['</s>']


    sentence_probability = 0.0
    
    ngrams = list(nltk.ngrams(tokens, n))

    for ngram in ngrams:
        context = ngram[:-1]
        ngram_count = ngram_counts.get(ngram, 0)
        context_count = context_counts.get(context, 0)
        
        # Add-one smoothing formula
        probability = (ngram_count + 1) / (context_count + vocab_size)
        sentence_probability += math.log(probability)
    

    return sentence_probability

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
    tokens = word_tokenize(sentence.lower())

    if n == 2:
        tokens = ['<s>'] + tokens + ['</s>']
        ngrams = list(bigrams(tokens))
    elif n == 3:
        tokens = ['<s>', '<s>'] + tokens + ['</s>']
        ngrams = list(trigrams(tokens))

    sentence_probability = 0.0

    for ngram in ngrams:
        context = ngram[:-1]
        ngram_count = ngram_counts.get(ngram, 0)
        context_count = context_counts.get(context, 0)

        # Add-k smoothing formula
        probability = (ngram_count + k) / (context_count + k * vocab_size)
        sentence_probability += math.log(probability)
    # your code here

    return sentence_probability

def interpolation_smoothing(sentence, unigram_counts, ngram_counts, context_counts,
                          total_words, n, lambdas=None):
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
    tokens = word_tokenize(sentence.lower())

    # Set default lambdas if not provided
    if lambdas is None:
        if n == 2:
            lambdas = [0.3, 0.7]  # [unigram, bigram]
        else:
            lambdas = [0.1, 0.3, 0.6]  # [unigram, bigram, trigram]

    # Add appropriate start/end tokens
    if n == 2:
        tokens = ['<s>'] + tokens + ['</s>']
        start_index = 1
    else:  # n == 3
        tokens = ['<s>', '<s>'] + tokens + ['</s>']
        start_index = 2

    sentence_probability = 0.0
    # Inside interpolation_smoothing function, after the comment "# your code here":

    for i in range(start_index, len(tokens)):
        word = tokens[i]
        
        # Unigram probability
        unigram_prob = unigram_counts.get(word, 0) / total_words if total_words > 0 else 0.0001
        
        if n == 2:
            # Bigram interpolation
            bigram = (tokens[i-1], word)
            context = (tokens[i-1],)
            bigram_count = ngram_counts.get(bigram, 0)
            context_count = context_counts[1].get(context, 0)
            bigram_prob = bigram_count / context_count if context_count > 0 else 0
            
            interpolated_prob = lambdas[0] * unigram_prob + lambdas[1] * bigram_prob
        
        else:  # n == 3
            # Trigram interpolation
            bigram = (tokens[i-1], word)
            trigram = (tokens[i-2], tokens[i-1], word)
            bigram_context = (tokens[i-1],)
            trigram_context = (tokens[i-2], tokens[i-1])
            
            bigram_count = context_counts[1].get(bigram, 0) if bigram in ngram_counts else ngram_counts.get(bigram, 0)
            bigram_context_count = unigram_counts.get(tokens[i-1], 0)
            bigram_prob = bigram_count / bigram_context_count if bigram_context_count > 0 else 0
            
            trigram_count = ngram_counts.get(trigram, 0)
            trigram_context_count = context_counts[2].get(trigram_context, 0)
            trigram_prob = trigram_count / trigram_context_count if trigram_context_count > 0 else 0
            
            interpolated_prob = (lambdas[0] * unigram_prob + 
                            lambdas[1] * bigram_prob + 
                            lambdas[2] * trigram_prob)
        
        # Handle zero probability
        if interpolated_prob == 0:
            interpolated_prob = 0.0001
        
        sentence_probability += math.log(interpolated_prob)

    return sentence_probability

def stupid_backoff(sentence, unigram_counts, ngram_counts, total_words,
                  context_counts, n, alpha=0.4):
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
    tokens = word_tokenize(sentence.lower())

    if n == 2:
        tokens = ['<s>'] + tokens + ['</s>']
        start_index = 1
    else:  # n == 3
        tokens = ['<s>', '<s>'] + tokens + ['</s>']
        start_index = 2

    sentence_probability = 0.0


    for i in range(start_index, len(tokens)):
        word = tokens[i]
        
        if n == 2:
            # Bigram backoff
            bigram = (tokens[i-1], word)
            context = (tokens[i-1],)
            bigram_count = ngram_counts[2].get(bigram, 0)
            context_count = context_counts[1].get(context, 0)
            
            if bigram_count > 0 and context_count > 0:
                prob = bigram_count / context_count
            else:
                # Backoff to unigram
                unigram_count = unigram_counts.get(word, 0)
                prob = alpha * (unigram_count / total_words if total_words > 0 else 0.0001)
                if prob == 0:
                    prob = 0.0001
        
        else:  # n == 3
            # Trigram backoff
            trigram = (tokens[i-2], tokens[i-1], word)
            trigram_context = (tokens[i-2], tokens[i-1])
            trigram_count = ngram_counts[3].get(trigram, 0)
            trigram_context_count = context_counts[2].get(trigram_context, 0)
            
            if trigram_count > 0 and trigram_context_count > 0:
                prob = trigram_count / trigram_context_count
            else:
                # Backoff to bigram
                bigram = (tokens[i-1], word)
                bigram_context = (tokens[i-1],)
                bigram_count = ngram_counts[2].get(bigram, 0)
                bigram_context_count = context_counts[1].get(bigram_context, 0)
                
                if bigram_count > 0 and bigram_context_count > 0:
                    prob = alpha * (bigram_count / bigram_context_count)
                else:
                    # Backoff to unigram
                    unigram_count = unigram_counts.get(word, 0)
                    prob = alpha * alpha * (unigram_count / total_words if total_words > 0 else 0.0001)
                    if prob == 0:
                        prob = 0.0001
        
        sentence_probability += math.log(prob)

    return sentence_probability



"""
Main function demonstrating the usage of different smoothing methods with both
bigram and trigram models, as well as calculating and printing perplexities.
"""
nltk.download('punkt')

corpus = [
    "I love chocolate cake",
    "I love chocolate ice cream",
    "I love cookies",
    "I enjoy vanilla cake",
    "I enjoy vanilla ice cream",
    "I enjoy cookies",
    "Chocolate is my favorite",
    "Vanilla cookies are great",
    "Chocolate cookies are also great"
]

# Initialize counts
vocab_size = get_vocabulary_size(corpus)
unigram_counts = Counter()

# Create separate counters for different n-gram orders
ngram_counts = {1: Counter(), 2: Counter(), 3: Counter()}  # 1:unigram, 2:bigram, 3:trigram
context_counts = {1: Counter(), 2: Counter()}  # 1:unigram context, 2:bigram context

# Process corpus
for sentence in corpus:
    tokens = word_tokenize(sentence.lower())
    unigram_counts.update(tokens)

    # Add appropriate padding for different n-grams
    bigram_tokens = ['<s>'] + tokens + ['</s>']
    trigram_tokens = ['<s>', '<s>'] + tokens + ['</s>']

    # Update counts
    ngram_counts[1].update(tokens)  # unigrams
    for bigram in bigrams(bigram_tokens):
        ngram_counts[2][bigram] += 1
        context_counts[1][bigram[:-1]] += 1
    for trigram in trigrams(trigram_tokens):
        ngram_counts[3][trigram] += 1
        context_counts[2][trigram[:-1]] += 1

total_words = sum(unigram_counts.values())

# Test sentences
test_sentences = [
    "I enjoy chocolate cake",
    "I hate chocolate cake",
    "He told me about it"
]

# Test each smoothing method with both bigrams and trigrams
for sentence in test_sentences:
    print(f"\nAnalyzing sentence: '{sentence}'")
    sentence_length = len(word_tokenize(sentence))

    print("\nBigram Models (n=2):")
    for method, func in [("Add-one smoothing", add_one_smoothing)]:
        log_prob = func(sentence, ngram_counts[2], context_counts[1], vocab_size, 2)
        print(f"{method}: Log probability = {log_prob}")

    print("\nTrigram Models (n=3):")
    for method, func in [("Add-one smoothing", add_one_smoothing)]:
        log_prob = func(sentence, ngram_counts[3], context_counts[2], vocab_size, 3)
        print(f"{method}: Log probability = {log_prob}")
```

**Output:**
```text
Analyzing sentence: 'I enjoy chocolate cake'

Bigram Models (n=2):
Add-one smoothing: Log probability = -9.76663636978693

Trigram Models (n=3):
Add-one smoothing: Log probability = -10.568235258574376

Analyzing sentence: 'I hate chocolate cake'

Bigram Models (n=2):
Add-one smoothing: Log probability = -10.970609174112866

Trigram Models (n=3):
… (9 more lines)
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
    return math.exp(-log_probability / sentence_length)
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
nltk.download('gutenberg')

# Load a text from Gutenberg corpus
text = gutenberg.words('carroll-alice.txt')
corpus_sentences = []

# Create sentences from the text (group words into sentences)
current_sentence = []
for word in text:
    current_sentence.append(word.lower())
    if word in ['.', '!', '?']:
        if len(current_sentence) > 1:
            corpus_sentences.append(' '.join(current_sentence))
        current_sentence = []

# Build n-gram models
def build_ngram_model(sentences, n):
    """Build n-gram counts for generation"""
    ngram_model = defaultdict(list)
    
    for sentence in sentences:
        tokens = word_tokenize(sentence.lower())
        tokens = ['<s>'] * (n - 1) + tokens + ['</s>']
        
        for i in range(len(tokens) - n + 1):
            context = tuple(tokens[i:i + n - 1])
            next_word = tokens[i + n - 1]
            ngram_model[context].append(next_word)
    
    return ngram_model

def get_top_k_words(context, ngram_model, k=5):
    """Get top k most probable words given a context"""
    if context not in ngram_model:
        return []
    
    word_counts = Counter(ngram_model[context])
    top_words = word_counts.most_common(k)
    return [word for word, count in top_words]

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
    if seed_words:
        tokens = seed_words if isinstance(seed_words, list) else [seed_words]
    else:
        tokens = ['<s>'] * (n - 1)
    
    for _ in range(max_length):
        context = tuple(tokens[-(n-1):])
        
        # Get top 5 most probable words
        top_words = get_top_k_words(context, ngram_model, k=5)
        
        if not top_words or '</s>' in top_words[:1]:
            break
        
        # Randomly select from top 5
        next_word = random.choice(top_words)
        
        if next_word == '</s>':
            break
        
        tokens.append(next_word)
    
    # Remove start tokens and return
    result = [t for t in tokens if t != '<s>']
    return ' '.join(result)

# Build models
print("Building n-gram models...")
bigram_model = build_ngram_model(corpus_sentences[:1000], 2)
trigram_model = build_ngram_model(corpus_sentences[:1000], 3)
fourgram_model = build_ngram_model(corpus_sentences[:1000], 4)

# Calculate vocabulary size for the corpus
vocab_size = get_vocabulary_size(corpus_sentences[:1000])

# Build counts for probability calculation
bigram_counts, bigram_contexts = calculate_ngram_probabilities(corpus_sentences[:1000], 2)
trigram_counts, trigram_contexts = calculate_ngram_probabilities(corpus_sentences[:1000], 3)

# Generate sentences
print("\n=== Generated Sentences ===\n")

for i in range(3):
    print(f"--- Generation {i+1} ---")
    
    # Bigram generation
    bigram_sentence = generate_sentence(bigram_model, 2, max_length=15)
    print(f"Bigram: {bigram_sentence}")
    
    # Calculate probability with Add-One smoothing
    log_prob = add_one_smoothing(bigram_sentence, bigram_counts, bigram_contexts, vocab_size, 2)
    print(f"  Add-One Log Probability: {log_prob:.4f}")
    
    # Trigram generation
    trigram_sentence = generate_sentence(trigram_model, 3, max_length=15)
    print(f"Trigram: {trigram_sentence}")
    
    # Calculate probability with Add-One smoothing
    log_prob = add_one_smoothing(trigram_sentence, trigram_counts, trigram_contexts, vocab_size, 3)
    print(f"  Add-One Log Probability: {log_prob:.4f}")
    
    # 4-gram generation
    fourgram_sentence = generate_sentence(fourgram_model, 4, max_length=15)
    print(f"4-gram: {fourgram_sentence}")
    print()

# Generate with seed words
print("\n=== Seeded Generation ===")
seed = ['alice']
print(f"Seed: {seed}")
print(f"Bigram: {generate_sentence(bigram_model, 2, max_length=15, seed_words=seed)}")
print(f"Trigram: {generate_sentence(trigram_model, 3, max_length=15, seed_words=seed)}")
print(f"4-gram: {generate_sentence(fourgram_model, 4, max_length=15, seed_words=seed)}")
```

**Output:**
```text
Building n-gram models...

=== Generated Sentences ===

--- Generation 1 ---
Bigram: she could not the king and , ' s the queen , ' said the
  Add-One Log Probability: -71.6629
Trigram: i ' ll have nothing more to do it again !
  Add-One Log Probability: -77.1111
4-gram: she had just succeeded in curving it down into a graceful zigzag , and was

--- Generation 2 ---
Bigram: she was a large letters .
  Add-One Log Probability: -34.5447
Trigram: alice looked very anxiously into its eyes were nearly out of its right paw round
… (16 more lines)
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
                          threshold=0.001, max_iterations=100):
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
    lambda1 = initial_lambda1
    lambda2 = initial_lambda2
    
    # Calculate unigram probabilities
    unigram_counts = Counter()
    for sentence in corpus_sentences:
        unigram_counts.update(sentence)
    
    total_words = sum(unigram_counts.values())
    unigram_probs = {word: count / total_words for word, count in unigram_counts.items()}
    
    # Calculate bigram probabilities
    bigram_counts = Counter()
    bigram_context_counts = Counter()
    
    for sentence in corpus_sentences:
        for i in range(len(sentence) - 1):
            bigram = (sentence[i], sentence[i+1])
            context = sentence[i]
            bigram_counts[bigram] += 1
            bigram_context_counts[context] += 1
    
    bigram_probs = {}
    for bigram, count in bigram_counts.items():
        context = bigram[0]
        bigram_probs[bigram] = count / bigram_context_counts[context]
    
    # EM iterations
    iteration = 0
    
    print("Initial values:")
    print(f"λ₁ (unigram) = {lambda1:.4f}, λ₂ (bigram) = {lambda2:.4f}\n")
    
    for iteration in range(1, max_iterations + 1):
        # E-step: Calculate expected counts
        total_unigram_contribution = 0.0
        total_bigram_contribution = 0.0
        
        for sentence in corpus_sentences:
            for i in range(len(sentence) - 1):
                w_prev = sentence[i]
                w_curr = sentence[i + 1]
                bigram = (w_prev, w_curr)
                
                # Get probabilities
                p_unigram = unigram_probs.get(w_curr, 0)
                p_bigram = bigram_probs.get(bigram, 0)
                
                # Calculate total probability
                total_prob = lambda1 * p_unigram + lambda2 * p_bigram
                
                if total_prob > 0:
                    # Calculate contributions
                    unigram_contribution = (lambda1 * p_unigram) / total_prob
                    bigram_contribution = (lambda2 * p_bigram) / total_prob
                    
                    total_unigram_contribution += unigram_contribution
                    total_bigram_contribution += bigram_contribution
        
        # M-step: Update lambdas
        total_contributions = total_unigram_contribution + total_bigram_contribution
        new_lambda1 = total_unigram_contribution / total_contributions
        new_lambda2 = total_bigram_contribution / total_contributions
        
        print(f"Iteration {iteration}:")
        print(f"  Unigram contributions: {total_unigram_contribution:.4f}")
        print(f"  Bigram contributions: {total_bigram_contribution:.4f}")
        print(f"  Updated λ₁ = {new_lambda1:.4f}, λ₂ = {new_lambda2:.4f}")
        
        # Check convergence
        change = abs(new_lambda1 - lambda1) + abs(new_lambda2 - lambda2)
        print(f"  Change: {change:.6f}\n")
        
        if change < threshold:
            lambda1 = new_lambda1
            lambda2 = new_lambda2
            print(f"Converged after {iteration} iterations!")
            break
        
        lambda1 = new_lambda1
        lambda2 = new_lambda2
    
    return lambda1, lambda2, iteration

# Define corpus with sentence boundaries
corpus = [
    ['<s>', 'a', 'b', 'a', '</s>'],
    ['<s>', 'b', 'c', 'b', '</s>'],
    ['<s>', 'a', 'b', 'c', '</s>']
]

print("=== EM Algorithm for Bigram Model ===\n")
print("Corpus:")
for i, sent in enumerate(corpus, 1):
    print(f"{i}. {' '.join(sent)}")
print()

# Run EM algorithm with initial values λ₁ = 0.5, λ₂ = 0.5
final_lambda1, final_lambda2, iterations = calculate_em_algorithm(
    corpus, 
    initial_lambda1=0.5, 
    initial_lambda2=0.5,
    threshold=0.001
)

print(f"\n=== Final Results ===")
print(f"Final λ₁ (unigram weight): {final_lambda1:.4f}")
print(f"Final λ₂ (bigram weight): {final_lambda2:.4f}")
print(f"Number of iterations: {iterations}")

# Test with different initial values
print("\n\n=== Testing with different initial values ===\n")
print("Initial λ₁ = 0.3, λ₂ = 0.7:")
final_lambda1_alt, final_lambda2_alt, iterations_alt = calculate_em_algorithm(
    corpus, 
    initial_lambda1=0.3, 
    initial_lambda2=0.7,
    threshold=0.001
)

print(f"\nFinal λ₁: {final_lambda1_alt:.4f}, Final λ₂: {final_lambda2_alt:.4f}")
print(f"Iterations: {iterations_alt}")
```

**Output:**
```text
=== EM Algorithm for Bigram Model ===

Corpus:
1. <s> a b a </s>
2. <s> b c b </s>
3. <s> a b c </s>

Initial values:
λ₁ (unigram) = 0.5000, λ₂ (bigram) = 0.5000

Iteration 1:
  Unigram contributions: 3.7959
  Bigram contributions: 8.2041
  Updated λ₁ = 0.3163, λ₂ = 0.6837
  Change: 0.367351
… (139 more lines)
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

    command = [
        'kenlm/build/bin/lmplz',  # Full path to lmplz in Colab
        '--order', str(order),
        '--text', corpus_path,
        '--arpa', model_path,
        '--temp_prefix', '/tmp'
    ]

    print(f"Training a {order}-gram model...")
    result = run(command, capture_output=True, text=True)

    # Print stdout and stderr to diagnose issues
    print(result.stdout)
    if result.stderr:
        print("Error output:", result.stderr)

    print(f"Model saved to {model_path}")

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
    ngram_probs = defaultdict(lambda: defaultdict(float))
    current_order = 0

    with open(model_path, 'r') as f:
        for line in f:
            line = line.strip()
            if line.startswith('\\'):
                if 'grams:' in line:
                    current_order = int(line[1])
                continue

            if not line or line.startswith('\\'):
                continue

            parts = line.split('\t')
            if len(parts) >= 2:
                prob = float(parts[0])
                ngram = tuple(parts[1].split())
                if len(ngram) == current_order:
                    context = ngram[:-1]
                    next_word = ngram[-1]
                    ngram_probs[context][next_word] = prob

    return ngram_probs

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
    log_prob = model.score(sentence, bos=True, eos=True)
    probability = 10 ** (log_prob / 10)  # Assuming KenLM logs are base 10
    return probability

def sort_sentences_by_smoothness(model, test_sentences):
    scored_sentences = []
    for sentence in test_sentences:
        score = model.score(sentence, bos=True, eos=True)
        scored_sentences.append((sentence, score))

    # Sort by score (higher is better/smoother)
    scored_sentences.sort(key=lambda x: x[1], reverse=True)

    print("\nSentences ranked by smoothness (most to least smooth):")
    for i, (sentence, score) in enumerate(scored_sentences, 1):
        print(f"{i}. Score: {score:.4f} - {sentence}")

    return scored_sentences


model_path = 'ngram_model.arpa'

# Load the KenLM model
model = kenlm.Model(model_path)

# Define test sentences
test_sentences1 = [
    "The ocean is vast and mysterious.",
    "ocean The mysterious is vast.",
    "The vast ocean is mysterious.",
    "The mysterious vast ocean is and.",
]

test_sentences2 = [
    "The sun rises in the east and sets in the west.",
    "The rises sun in the east and sets in the west.",
    "The sun rises in the west and sets in the east.",
    "The sun west rises in east the  and sets in the."
]

print("=== Test Sentences 1 ===")
sort_sentences_by_smoothness(model, test_sentences1)

print("\n=== Test Sentences 2 ===")
sort_sentences_by_smoothness(model, test_sentences2)

# Calculate probabilities for sample sentences
sample_sentence = "The ocean is vast and mysterious."
prob = calculate_sentence_probability(model, sample_sentence)
print(f"\nProbability of '{sample_sentence}': {prob}")
```

**Output:**
```text
AttributeError: module 'kenlm' has no attribute 'Model'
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
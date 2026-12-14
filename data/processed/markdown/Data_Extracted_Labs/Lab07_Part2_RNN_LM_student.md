---
Lab: 07
Title: Exercise 2: Text Generation with Recurrent Neural Networks (LSTM, GRU)
Notebook: 07/LAB7_Part2_RNN_LM.ipynb
Source_Type: Lab
Version: student
Visibility: student_safe
Student_Source: 07/LAB7_Part2_RNN_LM.ipynb
---

# Lab 07: Exercise 2: Text Generation with Recurrent Neural Networks (LSTM, GRU)

# Exercise 2: Text Generation with Recurrent Neural Networks (LSTM, GRU)

## Introduction

In this exercise, we will explore the use of LSTM and GRU models for language modeling and text generation. You will implement both character-based and word-based text generation tasks, using the TED2013 dataset.

## Tasks

### Task 1: Prepare the Corpus
1. Load the text corpus `TED2013.ar-en.en` and perform the following preprocessing steps:
   - Convert all text to lowercase.
   - Remove any special characters or punctuation marks.
   
2. Prepare the corpus for both character-based and word-based text generation:
   - For both cases, create sequences of fixed length.
   - Generate input-output pairs for training the models.

### Task 2: Build the RNN Language Models (LM)
1. Create a character-based language model using Keras and TensorFlow, and train it on the preprocessed corpus.
   
2. Similarly, create a word-based language model using Keras and TensorFlow, and train it as well.

3. Generate text from a given seed:
   - First, use the character-based model to generate text.
   - Then, use the word-based model to generate text.


### Extra Work (Optional): Experimenting with Temperature

In this task, experiment with different temperature values and observe how the generated text changes. Use a character-level and a word-level language model to generate text from a given seed, and test different temperatures such as 0.5, 1.0, and 2.0.

# Temperature in Text Generation

**Temperature** is a hyperparameter used in the sampling process during text generation that controls the randomness or creativity of the predictions made by the model. It directly affects the probability distribution from which the next token (character or word) is sampled.

### How Temperature Works

1. **Logits - The Raw Model Outputs**:  
   The model outputs a set of *logits*, which are raw scores representing the relative likelihood of each token being the next one in a sequence. These logits are unnormalized and must be processed to derive a probability distribution.

2. **Scaling the Logits with Temperature**:  
   To adjust the model's behavior, we apply a *temperature* parameter during sampling. The temperature scales the logits before converting them into probabilities using the softmax function. This is represented mathematically as:

   $$ \text{adjusted_logits}_i = \frac{\text{logits}_i}{T} $$

   Here:
   - $T$ is the temperature.
   - When $T=1$, the logits remain unchanged.
   - When $T<1$, the logits are magnified, making high values relatively higher and low values relatively lower.
   - When $T>1$, the logits are compressed, reducing the differences between high and low values.

3. **Converting Logits to Probabilities**:  
   After scaling the logits, we apply the softmax function to convert them into probabilities. The softmax function normalizes the logits into a probability distribution:

   $$ p_i = \frac{e^{\frac{\text{logits}_i}{T}}}{\sum_{j=1}^n e^{\frac{\text{logits}_j}{T}}} $$

   This formula ensures the resulting probabilities sum to 1.

4. **Effect of Temperature**:
   - **Low Temperature ($T < 1$)**:  
     Lowering the temperature magnifies the differences between logits, making the probability distribution more concentrated. This leads to more deterministic and repetitive text generation, as the model strongly favors the most probable tokens.
   - **High Temperature ($T > 1$)**:  
     Increasing the temperature compresses the logits, resulting in a more uniform probability distribution. This increases the chances of selecting less probable tokens, leading to more diverse and creative text but with a greater risk of incoherence.

<!-- cell 1 | code -->
```python
!apt-get install unrar
!unrar x Lab7_data.rar
!ls
```

<!-- cell 2 | code -->
```python
!pip install nltk
import nltk
nltk.download('punkt')
nltk.download('punkt_tab')
```

**Output:**
```text
Requirement already satisfied: nltk in c:\users\rosey\anaconda3\envs\nlp\lib\site-packages (3.9.2)
Requirement already satisfied: click in c:\users\rosey\anaconda3\envs\nlp\lib\site-packages (from nltk) (8.3.0)
Requirement already satisfied: joblib in c:\users\rosey\anaconda3\envs\nlp\lib\site-packages (from nltk) (1.5.2)
Requirement already satisfied: regex>=2021.8.3 in c:\users\rosey\anaconda3\envs\nlp\lib\site-packages (from nltk) (2025.9.18)
Requirement already satisfied: tqdm in c:\users\rosey\anaconda3\envs\nlp\lib\site-packages (from nltk) (4.67.1)
Requirement already satisfied: colorama in c:\users\rosey\anaconda3\envs\nlp\lib\site-packages (from click->nltk) (0.4.6)
```

<!-- cell 3 | code -->
```python
# =======================================================
# 1. IMPORTS
# =======================================================

import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Embedding, Dropout
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.optimizers import Adam

import re
import matplotlib.pyplot as plt
import os
import nltk  # Needed for sentence tokenization


# =======================================================
# 2. MODEL & DATA CONFIGURATION
# =======================================================

# ... your code here


# =======================================================
# 3. TEXT CORPUS LOADING + CLEANING FUNCTION
# =======================================================

def load_text_corpus(file_path):
    """
    Load a text corpus from a file and preprocess it for NLP tasks.

    Steps:
    1. Read file and convert all text to lowercase.
    2. Remove URLs.
    3. Add spacing around basic punctuation (.,!?).
    4. Remove unwanted characters, keeping only letters, digits, and punctuation.
    5. Collapse extra whitespace.
    6. Sentence tokenize the cleaned text.

    Parameters:
        file_path (str): Path to the text dataset.

    Returns:
        tuple:
            - preprocessed_text (str): Entire cleaned text corpus as one string.
            - sentences_tok (list): List of individual sentences.
    """
    # ------------------------------------------------------
    # Read entire file
    # ------------------------------------------------------
    # ... your code here

    # ------------------------------------------------------
    # Remove URLs
    # ------------------------------------------------------
    # ... your code here

    # ------------------------------------------------------
    # Add spaces around punctuation (important for tokenization)
    # ------------------------------------------------------
    # ... your code here

    # ------------------------------------------------------
    # Remove all characters except alphanumeric + .,!?
    # ------------------------------------------------------
    # ... your code here

    # ------------------------------------------------------
    # Collapse multiple spaces to a single space
    # ------------------------------------------------------
    # ... your code here

    # ------------------------------------------------------
    # Tokenize into sentences
    # ------------------------------------------------------
    # ... your code here



# =======================================================
# 4. BASIC SENTENCE LENGTH STATISTICS + HISTOGRAM
# =======================================================

def plot_sentence_length_stats(sentences):
    """
    Compute and display statistics about sentence lengths in the corpus.

    Parameters:
        sentences (list): List of sentence strings.

    Prints:
        - Total number of sentences
        - Average sentence length (# words)

    Displays:
        - Histogram of sentence lengths
    """
    # Compute sentence lengths (word counts)
    # ... your code here

    # Print statistics
    # ... your code here

    # Plot histogram
    # ... your code here



# =======================================================
# 5. EXECUTION: LOAD OR CREATE CORPUS & DISPLAY STATS
# =======================================================

# ... your code here

# If dataset is missing (common in notebook setups), create temporary dummy corpus
# ... your code here

# Load dataset and preprocess text
# ... your code here

# Plot sentence length statistics to inspect corpus structure
# ... your code here
```

<!-- cell 4 | code -->
```python
# ================================================================
# 1. CHARACTER-LEVEL SEQUENCE GENERATION
# ================================================================

import numpy as np
from tensorflow.keras.preprocessing.text import Tokenizer

def create_char_level_sequences(text, sequence_length=50, max_chars=400000):
    """
    Create character-level training sequences for next-character prediction
    (a basic character-level language model).

    This function prepares the data by tokenizing the corpus into character IDs,
    creating fixed-length input sequences (X), and extracting the single subsequent
    character (y) as the target for prediction.

    Parameters:
        text (str): The entire input corpus (e.g., a book or large text file).
        sequence_length (int): The length of each input sequence (the context window).
                               The model will try to predict the (sequence_length + 1)th character.
        max_chars (int): Maximum number of characters to process from the corpus.
                         Used to prevent excessive memory usage (RAM overload).

    Returns:
        tuple:
            - X (np.array): Encoded input sequences. Shape is (number_of_samples, sequence_length).
            - y (np.array): Encoded next-character targets. Shape is (number_of_samples,).
            - tokenizer_chars (Tokenizer): The fitted char-level tokenizer, necessary
                                           for decoding predictions and one-hot encoding targets later.
    """

    # ------------------------------------------------------------
    ## 1. Corpus Truncation
    # ------------------------------------------------------------
    # Limit the input text length to the defined maximum number of characters.
    # This is a crucial step for large corpora to ensure the resulting arrays
    # (X and y) do not exceed available memory, especially when training on limited resources.
    # ... your code here

    # ------------------------------------------------------------
    ## 2. Character-Level Tokenization
    # ------------------------------------------------------------
    # Initialize the Keras Tokenizer in character-level mode (`char_level=True`).
    # This means the tokenizer will treat every individual character (including spaces,
    # punctuation, and newline characters) as a unique token.
    # ... your code here

    # Fit the tokenizer on the corpus. This step builds the vocabulary (char -> ID mapping).
    # The vocabulary size (vocab_size) will be `len(tokenizer_chars.word_index) + 1`.
    # ... your code here

    # Initialize lists to hold the sequence inputs and the corresponding targets.
    # ... your code here

    # Step size defines how many characters to skip between the start of consecutive sequences.
    # Using `step < sequence_length` creates **overlapping sequences**, which increases the
    # amount of training data and exposes the model to more context variations.
    # ... your code here

    # ------------------------------------------------------------
    ## 3. Creating Overlapping Sequences
    # ------------------------------------------------------------
    # Iterate through the text, extracting input sequences (X) and next-character targets (y).
    # The loop stops just before the remaining text length is less than `sequence_length + 1`
    # (input sequence + the target character).
    # ... your code here
    

    # ------------------------------------------------------------
    ## 4. Encoding Characters to Integer IDs
    # ------------------------------------------------------------
    # Use the fitted tokenizer to convert the lists of character strings into lists of integer IDs.

    # `X`: Convert list of input sequences into a list of lists of integer IDs.


    # `y`: Convert list of target characters into a list of integer IDs.
    # Note: `texts_to_sequences` returns a list of lists, even for single characters.
    # ... your code here
    

    # ------------------------------------------------------------
    ## 5. Final Array Conversion
    # ------------------------------------------------------------
    # Convert the list of encoded sequences (X) into a NumPy array.


    # Convert the list of encoded targets (y) into a NumPy array and flatten it.
    # Flattening changes the shape from (num_samples, 1) to (num_samples,).


    # The returned X, y, and tokenizer are ready for building an embedding layer,
    # a recurrent network (like LSTM), and subsequent one-hot encoding of the targets (y).
    # ... your code here


# Generate character-level dataset
# ... your code here



# ================================================================
# 2. WORD-LEVEL SEQUENCE GENERATION (WITH MEMORY-SAFE FIXES)
# ================================================================

def create_word_level_sequences(sentences, sequence_length=10, max_sentences=200000):
    """
    Create word-level next-word prediction sequences.

    Major Fixes Implemented:
        - Vocabulary is limited using `num_words=MAX_VOCAB_SIZE`.
        - OOV tokens are handled safely with <unk>.
        - Sequences stored as int32 to reduce memory use.
        - Caps number of sentences to prevent RAM overflow.

    Steps:
        1. Fit word tokenizer on the sentence list.
        2. Convert each sentence into integer tokens.
        3. Generate sliding windows of length `sequence_length`.
        4. Store the following word as target.

    Parameters:
        sentences (list): Tokenized list of text sentences.
        sequence_length (int): Input window size for training.
        max_sentences (int): Maximum number of sentences to process.

    Returns:
        tuple:
            - X_words (np.array): Word-level sequences (int32).
            - y_words (np.array): Next-word targets (int32).
            - tokenizer_words (Tokenizer): Fitted tokenizer.
    """
    # ------------------------------------------------------------
    # Prevent memory overload
    # ------------------------------------------------------------
    # Truncate the input sentence list to the defined maximum count.
    # ... your code here

    # ------------------------------------------------------------
    # Word tokenizer with controlled vocabulary size
    # ------------------------------------------------------------
    # ... your code here
        # Limit the vocabulary size to include only the most frequent words.
        # ... your code here
        # Designate a token for Out-of-Vocabulary words. This is mapped to a specific index (usually 1).
        # ... your code here
    # Fit the tokenizer on the corpus to build the vocabulary (word -> ID mapping) and handle OOV.
    # ... your code here

    # ------------------------------------------------------------
    # Build word sequences (Sliding Window Mechanism) 🪟
    # ------------------------------------------------------------
    # ... your code here
        # Convert the current sentence string into a sequence of integer IDs using the fitted tokenizer.
        # [0] is used because texts_to_sequences returns a list of lists (one list per sentence).
        # ... your code here
        # Require enough words for a full window: sequence_length (input) + 1 (target).
        
        # ... your code here
        # Iterate through the token list to create overlapping sliding windows.
            # The loop runs until the start index 'i' is `sequence_length` words away from the end.
                # Input sequence (X): Slice the token list to get the context window of length `sequence_length`.
                # Target word (y): The word immediately following the input sequence (the word at index `i + sequence_length`).
            # ... your code here
    

    # ------------------------------------------------------------
    # Convert to arrays using int32 (Memory Optimization)
    # ------------------------------------------------------------
    # Convert the list of integer sequences into a NumPy array with 32-bit integers.
    # This choice of dtype is sufficient for word indices and significantly reduces RAM usage
    # compared to the default 64-bit float/integer types.
    # ... your code here
    # Convert the list of integer targets into a NumPy array with 32-bit integers.
    # ... your code here

    # Return the prepared dataset and the tokenizer object.
    # ... your code here


# Generate word-level dataset
# Call the function using the assumed global variable 'sentences_tok'.
# ... your code here
# Print the shape of the resulting input array to confirm the number of samples and sequence length.
# ... your code here
```

<!-- cell 5 | code -->
```python
# =====================================================================
# 3. MODEL BUILDING (WITH STABLE OPTIMIZERS + GRADIENT CLIPPING)
# =====================================================================

def build_char_level_model(sequence_length, vocab_size, units=128):
    """
    Build a character-level LSTM model for next-character prediction.

    Architecture:
        - Embedding layer
        - LSTM → Dropout → LSTM → Dropout
        - Softmax output over full character vocabulary

    Key Fixes:
        - Uses Adam optimizer with clipnorm=1.0 to prevent exploding gradients.
        - Uses dropout for generalization.

    Parameters:
        sequence_length (int): Input sequence length.
        vocab_size (int): Number of unique characters.
        units (int): Number of LSTM units (default: 128).

    Returns:
        keras.Model: Compiled char-level model.
    """

    # ... your code here

    # Stable training with gradient clipping
    # ... your code here



def build_word_level_model(sequence_length, vocab_size, units=128):
    """
    Build a word-level LSTM model for next-word prediction.

    Architecture:
        - Word embedding layer (EMBEDDING_DIM defined earlier)
        - LSTM → Dropout → LSTM → Dropout
        - Dense softmax output over vocabulary

    Key Fixes:
        - Vocabulary limited using Tokenizer num_words.
        - Gradient clipping stabilizes next-word training.
        - Higher dropout than char model (word models overfit easier).

    Parameters:
        sequence_length (int): Input sequence length.
        vocab_size (int): Limited vocabulary size.
        units (int): Number of LSTM units.

    Returns:
        keras.Model: Compiled model.
    """

    # ... your code here



# =====================================================================
# 4. TRAIN CHARACTER-LEVEL MODEL
# =====================================================================

# ... your code here



# =====================================================================
# 5. TRAIN WORD-LEVEL MODEL
# =====================================================================

# ... your code here

# Ensure vocabulary passed to model matches Tokenizer limit
# ... your code here
```

<!-- cell 6 | code -->
```python
# =====================================================================
# 4. TEXT GENERATION (CHAR-LEVEL OR WORD-LEVEL)
# =====================================================================

def generate_text(model, tokenizer, seed_text, is_char_level=True,
                  # ... your code here
    """
    Generate text using a trained LSTM model (either char-level or word-level).

    This function:
        1. Tokenizes the seed text
        2. Predicts the next character/word repeatedly
        3. Applies temperature-based sampling
        4. Ensures '<unk>' and padding tokens are never generated
        5. Builds the generated sequence step-by-step

    Parameters:
    ----------
    model (keras.Model):
        Trained character-level or word-level LSTM model.
    tokenizer (Tokenizer):
        Fitted Keras tokenizer for characters or words.
    seed_text (str):
        Starting text used to begin generation.
    is_char_level (bool):
        If True → character-level generation.
        If False → word-level generation.
    next_tokens (int):
        Number of characters/words to generate.
    temperature (float):
        Controls creativity:
            - Low temp (0.2–0.5) = predictable, safe text
            - Medium temp (0.7) = balanced
            - High temp (1.0–1.5) = creative, chaotic

    Returns:
    --------
    str:
        The concatenated generated text.

    Notes:
    ------
    - The model has a fixed input length.
    - We always pad/truncate the seed to match this length.
    - <unk> tokens and padding (0 index) are suppressed to reduce garbage output.
    """

    # ==============================================================
    # 1. Model input length (fixed at training time)
    # ==============================================================
    # ... your code here

    # Lookup <unk> (if exists)
    # ... your code here

    # ==============================================================
    # 2. Generate tokens one at a time
    # ==============================================================
    # ... your code here

        # ----------------------------------------------------------
        # (A) Convert current text → numerical tokens
        # ----------------------------------------------------------
        # ... your code here
        
        
        # Pad/Truncate to match model input length
        # ... your code here
            # ------------------------------------------------------
            # (B) Get model's probability distribution for next token
            # ------------------------------------------------------
            # ... your code here

            # ------------------------------------------------------
            # (C) Suppress invalid tokens:
            #     - Padding index = 0
            #     - <unk> token
            # ------------------------------------------------------
            # Never generate padding
            # Suppress unknown token
            # ------------------------------------------------------
            # (D) Re-normalize the probability distribution
            # ------------------------------------------------------
            # Avoid division by zero; generation stops

            # ... your code here
            
            # ------------------------------------------------------
            # (E) Apply temperature scaling
            # ------------------------------------------------------

            # Softmax after scaling


            # ------------------------------------------------------
            # (F) Random sampling from distribution
            # ------------------------------------------------------

            # Safety fallback: ensure we don't pick index 0


            # ------------------------------------------------------
            # (G) Convert token → actual text
            # ------------------------------------------------------


            # ------------------------------------------------------
            # (H) Append to output and update rolling window
            # ------------------------------------------------------
            # ... your code here
                
        # ... your code here
    
    # ... your code here



# =====================================================================
# DEMO: GENERATE TEXT
# =====================================================================

# ... your code here
```

<!-- cell 7 | code -->
```python
# ===============================================================
# 5. MODEL EVALUATION: PERPLEXITY AND ACCURACY
# ===============================================================

import math

def calculate_perplexity(model, X_test, y_test):
    """
    Calculate the perplexity of a trained model efficiently.

    Perplexity is a common metric for language models:
        Perplexity = exp(CrossEntropyLoss)

    Lower perplexity = better predictive performance.

    Steps:
        1. Evaluate the model on test data to get the cross-entropy loss.
        2. Use exp(loss) to compute perplexity.

    Parameters:
    ----------
    model : keras.Model
        Trained character-level or word-level model.
    X_test : np.array
        Test sequences (inputs).
    y_test : np.array
        True targets corresponding to X_test.

    Returns:
    -------
    tuple:
        - perplexity (float): Exponential of the model's loss.
        - accuracy (float): Model accuracy on the test set.
    """
    # ... your code here

    # ----------------------------------------------------------
    # 1. Evaluate model: returns [loss, accuracy]
    # ----------------------------------------------------------
    # ... your code here

    # ----------------------------------------------------------
    # 2. Compute perplexity: exp(loss) for cross-entropy
    # ----------------------------------------------------------
    # ... your code here



# ===============================================================
# 6. PREPARE TEST DATA (LAST 10% OF DATA)
# ===============================================================

# Use last 10% of sequences for testing
# ... your code here



# ===============================================================
# 7. CHARACTER-LEVEL EVALUATION
# ===============================================================
# ... your code here
# Note: Char-level perplexity is usually low (1–10), because vocabulary is small (~50 chars)



# ===============================================================
# 8. WORD-LEVEL EVALUATION
# ===============================================================
# ... your code here
# Note: Good word-level perplexity for simple LSTMs is typically between 50 and 200
```
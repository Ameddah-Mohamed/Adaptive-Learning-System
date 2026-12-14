---
Lab: 07
Title: Exercise 3: Sequence-to-Sequence Models for Transliteration (Arabic
Notebook: 07/LAB7_Part3_seq2seq.ipynb
Source_Type: Lab
Version: student
Visibility: student_safe
Student_Source: 07/LAB7_Part3_seq2seq.ipynb
---

# Lab 07: Exercise 3: Sequence-to-Sequence Models for Transliteration (Arabic

# Exercise 3: Sequence-to-Sequence Models for Transliteration (Arabic

---

to English)

## Introduction

In this exercise, we will explore different sequence-to-sequence (seq2seq) models. The goal is to implement various encoder-decoder architectures for the task of **transliteration of Arabic words to English**. Transliteration is the process of converting text from one script to another, and in this case, we aim to convert Arabic script into Latin script using sequence-to-sequence models. This exercise covers different types of encoder-decoder models, including basic LSTM/GRU models, bidirectional encoders, and ultimately a bidirectional encoder-decoder model with attention (as an optional additional task). We will evaluate the performance of each model using **BLEU scores**.

### Key Notions:

- **Encoder-Decoder Architecture**: A neural network architecture that consists of two parts:
  - **Encoder**: Takes an input sequence (e.g., a word in Arabic script) and compresses it into a fixed-size context vector (or sequence of vectors).
  - **Decoder**: Takes the context vector and generates the output sequence (the transliterated word in English), one token at a time.

- **Bidirectional RNN**: A type of recurrent neural network (RNN) where two separate RNNs process the sequence in both forward and backward directions. This allows the model to capture both past and future context, improving performance on tasks like transliteration.

- **Attention Mechanism**: A mechanism that allows the decoder to focus on specific parts of the input sequence at each time step. It improves the model's ability to handle long sequences by enabling the decoder to dynamically select which part of the encoder's output should be used to generate the next token.

---

## Tasks

### Task 1: Dataset Analysis and Preprocessing

1. **Analyze the dataset**: Inspect the distribution of sequence lengths and choose appropriate maximum sequence lengths for both the input and output sequences.
   
2. **Choose vocabulary sizes**: Decide on the vocabulary sizes for both input (Arabic characters) and output (Latin characters). Consider using character-level tokenization or subword tokenization techniques like BPE (Byte Pair Encoding).
   
3. **Sequence Padding and Truncation**: Pad or truncate sequences to the chosen maximum length and prepare input-output pairs for training.

---

### Task 2: Basic Encoder-Decoder Model

1. **Implement a basic encoder-decoder model** using LSTM or GRU cells for both the encoder and decoder.
   - Use an embedding layer for character-level or subword-level input sequences.
   - The encoder generates a context vector, and the decoder uses it to generate the output sequence (transliterated word) one token at a time.

2. **Train the model** on the preprocessed transliteration dataset.

3. **Evaluate the model** on the dev and test sets of transliteration dataset.

---

### Task 3: Bidirectional Encoder-Decoder Model (to do at home)

1. **Implement a bidirectional encoder-decoder model** by using a bidirectional RNN for the encoder.
   - The bidirectional encoder processes the input sequence from both directions, capturing richer context for transliteration.

2. **Train the bidirectional model** and evaluate its performance on the dataset.

3. **Evaluate the model** on the dev and test sets of transliteration dataset.


---

### Task 4: Bidirectional Encoder-Decoder with Attention (to do at home, optional)

1. **Optional (for at-home work)**: **Add an attention mechanism** to the bidirectional encoder-decoder model. Implement the following:
   - Compute attention scores between the encoder's hidden states and the decoder's previous states.
   - Use the attention scores to compute a context vector, which is then used by the decoder to generate the next token in the transliteration sequence.

2. **Train and evaluate** the bidirectional encoder-decoder model with attention on the transliteration dataset.

3. **Evaluate the model** on the dev and test sets of transliteration dataset.


---

## Questions for Exploration:

1. **How does the bidirectional encoder improve transliteration performance** compared to the basic encoder-decoder model?
2. **What is the impact of adding an attention mechanism** to the bidirectional encoder-decoder model? Does it significantly improve transliteration accuracy?
3. **Compare the performance of LSTM and GRU architectures** in terms of:
   - Transliteration quality
   - Training time
   - Memory usage
4. **What are the advantages and limitations of the basic encoder-decoder architecture** compared to the bidirectional model?
5. **What BLEU score threshold would you consider a good result** for a transliteration task, and how do the models' BLEU scores compare to this threshold?

<!-- cell 1 | code -->
```python
import tensorflow as tf
import matplotlib.pyplot as plt
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.utils import to_categorical
import numpy as np
import os
import pandas as pd
# Set seeds for reproducibility
# ... your code here

# Special tokens for decoder sequences
# ... your code here

# Maximum sequence length for padding/truncation
# ... your code here
# ===============================================================
# 1. LOAD DATA
# ===============================================================

def load_data(base_path=""):
    """
    Load Arabic and Latin transliteration datasets from text files.
    If files are missing, create dummy data for testing.

    Instructional Comments:
    - Loop through each expected dataset file (train/dev/test for AR and EN)
    - For each file:
        - Check if the file exists
            - If yes: read lines and strip newline characters
            - If no: create a small dummy list of Arabic or Latin words for testing
    - Store all data in a dictionary with keys:
      'train_ar', 'train_en', 'dev_ar', 'dev_en', 'test_ar', 'test_en'
    """
    # ... your code here
            # Read lines from file and strip whitespace
            # ... your code here
            # Create small dummy data if file is missing
            # ... your code here



# ===============================================================
# 2. PREPARE TOKENIZERS
# ===============================================================

def prepare_tokenizers_and_data(data):
    """
    Fit character-level tokenizers for Arabic and Latin scripts.

    Instructional Comments:
    - Create an Arabic tokenizer:
        - Character-level
        - No filtering
        - Preserve case
        - Fit on training Arabic words
    - Create a Latin tokenizer:
        - Character-level
        - No filtering
        - Preserve case
        - Prepend START_TOKEN and append END_TOKEN for all training Latin words
    - Return both tokenizers
    """
    # Arabic tokenizer
    # ... your code here

    # Latin tokenizer
    # ... your code here



# ===============================================================
# 3. ENCODE DATA INTO ONE-HOT ARRAYS
# ===============================================================

def encode_data(arabic_list, latin_list, ar_tok, la_tok):
    """
    Convert sequences of Arabic words and Latin transliterations into one-hot arrays
    for a seq2seq model.

    Instructional Comments:
    1. Arabic encoder:
        - Convert Arabic words to integer sequences using ar_tok
        - Pad sequences to MAX_SEQ_LENGTH
        - Convert to one-hot encoding (num_classes = vocab size + 1)
    2. Latin decoder input:
        - Prepend START_TOKEN to each word
        - Convert to integer sequences using la_tok
        - Pad sequences to MAX_SEQ_LENGTH
        - Convert to one-hot encoding
    3. Latin decoder output:
        - Append END_TOKEN to each word
        - Convert to integer sequences using la_tok
        - Pad sequences to MAX_SEQ_LENGTH
        - Convert to one-hot encoding
    4. Return: enc_oh, dec_oh_in, dec_oh_out
    """
    # Step 1: Arabic encoder
    # ... your code here

    # Step 2: Latin decoder input
    # ... your code here

    # Step 3: Latin decoder output
    # ... your code here



# ===============================================================
# 4. EXECUTE PREPROCESSING
# ===============================================================

# Load dataset
# ... your code here

# Fit tokenizers
# ... your code here

# Compute vocabulary sizes (used later for embedding layers)
# ... your code here

# Encode training, dev, and test sets
# ... your code here
```

<!-- cell 2 | code -->
```python
# ===============================================================
# 2. MODEL DEFINITIONS
# ===============================================================

def build_basic_lstm():
    """
    Build a basic seq2seq model with LSTM encoder and LSTM decoder.

    Instructional Comments:
    1. Encoder:
       - Input shape: (None, n_ar) where n_ar = Arabic vocab size
       - LSTM layer:
         - Units = LATENT_DIM
         - return_state=True to extract hidden and cell states
         - dropout=0.2 to reduce overfitting
       - Capture hidden (h) and cell (c) states for decoder initialization

    2. Decoder:
       - Input shape: (None, n_la) where n_la = Latin vocab size
       - LSTM layer:
         - Units = LATENT_DIM
         - return_sequences=True to output a sequence
         - return_state=True to propagate states
         - Initialize states with encoder's h and c
       - Dense layer with softmax activation over n_la units for output

    3. Create training model:
       - Inputs: [encoder_input, decoder_input]
       - Output: decoder Dense output

    4. Create inference encoder model:
       - Input: encoder_input
       - Output: encoder states [h, c]

    5. Create inference decoder model:
       - Inputs: [decoder_input, encoder states]
       - Outputs: [decoder output, hidden state, cell state]

    Returns:
    - model: full training seq2seq model
    - enc_model: inference encoder model
    - dec_model: inference decoder model
    """
    from tensorflow.keras.layers import Input, LSTM, Dense
    from tensorflow.keras.models import Model
    
    # Encoder
    # ... your code here
    
    # Decoder
    # ... your code here
    
    # Training model
    # ... your code here
    
    # Inference encoder
    # ... your code here
    
    # Inference decoder
    # ... your code here




def build_bilstm():
    """
    Build a seq2seq model with a Bidirectional LSTM encoder and LSTM decoder.

    Instructional Comments:
    1. Encoder:
       - Input shape: (None, n_ar)
       - Bidirectional LSTM:
         - Units = LATENT_DIM
         - return_state=True to get forward and backward hidden and cell states
         - dropout=0.2
       - Concatenate forward and backward states for decoder initialization

    2. Decoder:
       - Input shape: (None, n_la)
       - LSTM layer:
         - Units = LATENT_DIM*2 (because encoder states are concatenated)
         - return_sequences=True
         - return_state=True
         - Initialize states with concatenated encoder states
       - Dense layer with softmax over n_la units

    3. Create training model, inference encoder, and inference decoder models similarly
    """
    from tensorflow.keras.layers import Input, LSTM, Dense, Bidirectional, concatenate
    from tensorflow.keras.models import Model
    
    # Encoder
    # ... your code here
    
    # Decoder
    # ... your code here
    
    # Training model
    # ... your code here
    
    # Inference encoder
    # ... your code here
    
    # Inference decoder
    # ... your code here





def build_attention():
    """
    Build a seq2seq model with Bidirectional LSTM encoder, LSTM decoder, and attention.

    Instructional Comments:
    1. Encoder:
       - Input shape: (None, n_ar)
       - Bidirectional LSTM:
         - Units = LATENT_DIM
         - return_sequences=True for attention
         - return_state=True for hidden states
         - dropout=0.2
       - Concatenate forward and backward states

    2. Decoder:
       - LSTM with Units = LATENT_DIM*2
       - return_sequences=True for attention
       - return_state=True
       - Initialize with encoder states

    3. Attention Layer:
       - Compute attention between decoder outputs and encoder outputs
       - Concatenate attention context with decoder outputs

    4. Dense layer with softmax over n_la units for final output

    5. Create training model, inference encoder, and inference decoder models with attention

    Notes:
    - dec_model for inference takes decoder input, encoder output, and previous decoder states
    - Output includes next token probabilities and updated decoder states
    """
    from tensorflow.keras.layers import Input, LSTM, Dense, Bidirectional, concatenate, Attention
    from tensorflow.keras.models import Model
    
    # Encoder
    # ... your code here
    
    # Decoder
    # ... your code here
    
    # Attention
    # ... your code here
    
    # Training model
    # ... your code here
    
    # Inference encoder
    # ... your code here
    
    # Inference decoder
    # ... your code here
```

<!-- cell 3 | code -->
```python
# ===============================================================
# 3. METRICS & BATCH DECODING
# ===============================================================

def min_edit_distance(target, source):
    """
    Compute the Levenshtein distance between two strings.

    Instructional Comments:
    1. Inputs: target string, source string
    2. Handle edge cases:
       - If one string is empty, distance = length of the other
    3. Initialize a DP table of size (len(target)+1) x (len(source)+1)
       - dp[i][0] = i (deletion cost)
       - dp[0][j] = j (insertion cost)
    4. Fill DP table:
       - cost = 0 if characters match, else 1
       - dp[i][j] = min(
           dp[i-1][j] + 1,      # deletion
           dp[i][j-1] + 1,      # insertion
           dp[i-1][j-1] + cost  # substitution
         )
    5. Return dp[n][m] as minimum edit distance
    """
    # ... your code here



def decode_batch(input_seqs, enc_model, dec_model, batch_size=128, use_attention=False):
    """
    Decode sequences in batches for faster inference.

    Instructional Comments:
    1. Inputs:
       - input_seqs: numpy array or tensor of one-hot encoded sequences
       - enc_model: trained encoder (can return states or attention context)
       - dec_model: trained decoder (can use attention or not)
       - batch_size: size of batch decoding
       - use_attention: boolean, whether attention is used
    2. Iterate over batches:
       - Slice input sequences for current batch
       - Convert to tensor
    3. Get encoder outputs:
       - If attention, enc_model returns [enc_out, h, c]
       - Else, enc_model returns states [h, c]
    4. Initialize decoder target:
       - Start with START_TOKEN in one-hot format
    5. Iteratively decode max sequence length:
       - Call decoder with current target and states
       - Update states
       - Take argmax over output probabilities for predicted token
       - Append predicted token to decoded sequence
       - Stop sequence if END_TOKEN predicted or empty
       - Update target tensor for next step
    6. Collect all decoded sequences and return
    """
def decode_batch(input_seqs, enc_model, dec_model, batch_size=128, use_attention=False):
    """
    Decode sequences in batches for faster inference using the trained encoder and decoder models.

    This function implements the **auto-regressive decoding loop** over batches of input sequences.
    It translates an input sequence one token (or character) at a time, using the previously
    predicted token as the input for the next step, a crucial process for Seq2Seq inference.

    Parameters:
        input_seqs (np.array): Numpy array of one-hot encoded source sequences
                               (e.g., Arabic). Shape (num_samples, max_input_len, n_ar).
        enc_model (tf.keras.Model): The trained inference encoder model, which returns the context states.
        dec_model (tf.keras.Model): The trained inference decoder model, which takes states and returns predictions/new states.
        batch_size (int): Number of sequences to decode simultaneously for efficient use of hardware.
        use_attention (bool): Flag indicating if the models include an attention mechanism, which affects
                              the required inputs and outputs of the encoder and decoder.

    Returns:
        list: A list of decoded sequences (e.g., Latin translations).
    """
    # ... your code here

    # ------------------------------------------------------------
    ## 1. Batch Iteration and Preparation
    # ------------------------------------------------------------
    # Loop through the entire input dataset in increments of `batch_size`.
    # ... your code here

        # Convert the batch of one-hot encoded source sequences into a TensorFlow tensor.
        # ... your code here

        # ------------------------------------------------------------
        ## 2. Encoder Forward Pass (Generate Context)
        # ------------------------------------------------------------
        # Run the encoder once to generate the initial context vector(s) for the current batch.

        # ... your code here
            # If Attention is used, the encoder returns the full sequence of outputs (enc_out)
            # for the attention mechanism, along with the final hidden (h) and cell (c) states.
            # ... your code here
            # For a basic Seq2Seq model, the encoder only returns the final recurrent states [h, c].
            # ... your code here
            # Ensure the results are correctly unpacked into a list [h, c].
            # ... your code here

        # ------------------------------------------------------------
        ## 3. Decoder Initial Input Setup 🚀
        # ------------------------------------------------------------
        # The decoder must be initialized with the START_TOKEN at the first time step.
        # `n_la` is the Latin target vocabulary size.
        # ... your code here

        # Locate the one-hot index for the START_TOKEN and set it to 1.0 for all samples in the batch.
        # ... your code here

        # Initialize tracking variables for the decoding process.
        # ... your code here

        # ------------------------------------------------------------
        ## 4. Iterative Auto-Regressive Decoding Loop 🎯
        # ------------------------------------------------------------
        # Loop for a fixed number of steps, up to the maximum expected sequence length.
        # ... your code here
            # Check if all sequences in the batch have hit the END_TOKEN.
            # ... your code here

            # --- Call Decoder Model ---
            # Inputs to the decoder: [current predicted token], [previous states], and optionally [encoder outputs].

            # ... your code here
                # Decoder receives the single current token, the encoder output sequence (`enc_out`),
                # and the previous hidden states (`states`).
                # ... your code here
                # Decoder receives the single current token and the previous hidden states (`states`).
                # ... your code here

            # --- State Update and Prediction ---
            # ... your code here

            # Get the index (ID) of the token with the highest probability (Greedy Decoding).
            # output[:, -1, :] slices the probability distribution for the single (last) timestep.
            # ... your code here

            # --- Prepare Next Decoder Input and Update Results ---
            # ... your code here

                # ... your code here

                # Check for termination conditions.
                # ... your code here
                    # Set the predicted token as the input for the next time step (auto-regressive step).
                    # ... your code here

            # Convert the new one-hot inputs to a tensor for the next decoder call.
            # ... your code here

        # ------------------------------------------------------------
        ## 5. Collect and Return 📦
        # ------------------------------------------------------------
        # Add the completed and truncated (or max-length) decoded strings from the batch to the final list.
        # ... your code here

    # ... your code here
```

<!-- cell 4 | code -->
```python
def calculate_all_metrics(predictions, targets):
    """
    Calculate evaluation metrics for predicted sequences.

    Instructional Comments:
    1. Word Accuracy:
       - Count exact matches between prediction and target
    2. Character-level accuracy:
       - Count correct characters at same positions
    3. Character Error Rate (CER):
       - Compute edit distance between predicted and target
       - CER = total edit distance / total reference characters
    4. Precision:
       - Correctly predicted characters / total predicted characters
    5. Average reference and predicted sequence lengths
    6. Return dictionary with metrics: word_acc, cer, char_acc, precision, avg_ref_len, avg_pred_len
    """
    # ... your code here
        # Word Accuracy
        # ... your code here

        # Edit Distance
        # ... your code here

        # Character stats
        # ... your code here

        # Character accuracy at same positions
        # ... your code here

    # ... your code here



def evaluate_model(model_name, enc, dec, inputs, targets, use_attn=False):
    """
    Run full evaluation of a seq2seq model.

    Instructional Comments:
    1. Print which model is being evaluated
    2. Decode input sequences in batches using decode_batch()
       - Pass encoder and decoder models
       - Pass use_attention flag if attention model
    3. Compute metrics using calculate_all_metrics()
    4. Return metrics dictionary and decoded predictions
    """
    # ... your code here


# ==========================================
# 4. HELPER FUNCTIONS
# ==========================================

def plot_training_graphs(history, model_name):
    """
    Plot the training and validation loss and accuracy over epochs.

    Instructional Comments:
    1. Inputs:
       - history: Keras History object from model.fit()
       - model_name: string label for title
    2. Create a figure with 1 row and 2 columns (subplots)
       - Left plot: Loss
       - Right plot: Accuracy
    3. Plot training and validation loss on left subplot
       - Set labels, title, grid, and legend
    4. Plot training and validation accuracy on right subplot
       - Set labels, title, grid, and legend
    5. Adjust layout and display plot
    """
    # ... your code here

    # Loss Plot
    # ... your code here

    # Accuracy Plot
    # ... your code here



# ==========================================
# 5. MAIN LOOP
# ==========================================

# Instructional Comments:
# 1. Define a list of models to run:
#    - Tuple of (model_name, build_function, use_attention_flag)
# 2. Initialize an empty results dictionary to store metrics, predictions, and inference models
# 3. Iterate over models_to_run:
#    a. Print header for clarity
#    b. Build the model using its build function
#       - train_model: full seq2seq for training
#       - inf_enc: encoder for inference
#       - inf_dec: decoder for inference
#    c. Compile training model with optimizer, loss, and metrics
#    d. Train model using .fit() with training and dev sets
#       - Capture the history object
#    e. Plot training graphs using plot_training_graphs()
#    f. Evaluate model on dev and test sets using evaluate_model()
#    g. Print metrics in formatted table
#    h. Store all relevant info in results dictionary

# ... your code here

    # Build the training and inference models
    # ... your code here

    # Compile the training model with Adam optimizer, categorical crossentropy loss, and token-level accuracy
    # ... your code here

    # Train the model on training data and validate on dev set
    # ... your code here
```

<!-- cell 5 | code -->
```python
# ... your code here
    # Plot training vs dev loss and accuracy
    # ... your code here

    # Evaluate model on dev and test datasets using the inference encoder/decoder
    # ... your code here

    # Print metrics in formatted manner
    # ... your code here

    # Store encoder, decoder, attention flag, metrics, and predictions
    # ... your code here
```

<!-- cell 6 | code -->
```python
# ==========================================
# 6. COMPREHENSIVE COMPARISON
# ==========================================

# Instructional Comments:
# 1. Print a header for the comparison section
# 2. Create a DataFrame summarizing each model's test metrics:
#    - Word Accuracy, Character Accuracy, Character Error Rate (CER), Precision, Average Predicted Length
# 3. Use the results dictionary to extract metrics for each model
# 4. Display the DataFrame

# ... your code here


# Instructional Comments:
# 5. Plot visual comparison of the key metrics across models
#    - Use a 2x2 grid of subplots
#    - Metrics: Word Accuracy, Character Accuracy, CER, Precision
#    - Annotate bars with metric values for clarity
#    - Add grid, axis labels, titles, and rotation for readability

# ... your code here

    # Annotate bars with metric values
    # ... your code here

# ... your code here


# Instructional Comments:
# 6. Show sample predictions side-by-side for a few examples
#    - Display Arabic input, true transliteration, and predictions from each model
#    - Limit number of examples for clarity (e.g., first 15)
#    - Print in tabular format with aligned columns

# ... your code here

    # ... your code here

# ... your code here


# Instructional Comments:
# 7. Define a helper function for interactive transliteration testing
#    - Input: Arabic text, optional model name (default best model)
#    - Steps:
#       a. Convert input text to sequence using Arabic tokenizer
#       b. Pad the sequence to MAX_SEQ_LENGTH
#       c. Convert to one-hot representation
#       d. Use decode_batch with the chosen model to generate transliteration
#       e. Print input and output
#    - Returns generated transliteration

def test_transliteration(arabic_text, model_name='BiLSTM + Attention'):
    """Test transliteration on custom input"""
    # ... your code here


# Instructional Comments:
# 8. Demonstrate interactive testing with a few sample Arabic words
# ... your code here
```

<!-- cell 7 | code -->
```python
# ... your code here
```

<!-- cell 8 | code -->
```python
# ... your code here
```

<!-- cell 9 | code -->
```python
# ... your code here
```
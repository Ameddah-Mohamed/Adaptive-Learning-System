---
Lab: 06
Title: The model learns to maximize p(context | target_word)
Notebook: 06/Lab6_NLP_Ex2_Skipgram.ipynb
Source_Type: Lab
Version: student
Visibility: student_safe
Student_Source: 06/Lab6_NLP_Ex2_Skipgram.ipynb
---

# Lab 06: The model learns to maximize p(context | target_word)

## **Exercise 2: Skip-Gram Model**

The Skip-Gram model predicts context words given a target word. For each word in a sequence, it attempts to predict the surrounding words within a specified window size.

### Mathematical Formulation

The Skip-Gram model is designed to learn word embeddings by predicting the context words surrounding a given target word. Intuitively, the model captures semantic relationships between words by maximizing the likelihood of observing the actual context words for each target word in a corpus.

Given a sequence of training words $w_1, w_2, \ldots, w_T$, the Skip-Gram model maximizes the following objective function:

$$
\mathcal{L} = \frac{1}{T} \sum_{t=1}^{T} \sum_{\substack{-c \leq j \leq c \\ j \neq 0}} \log p(w_{t+j} | w_t)
$$

### Intuition Behind the Equation

1. **Objective:**  
   The goal of the Skip-Gram model is to maximize the probability of correctly predicting the context words ($w_{t+j}$) given a target word ($w_t$). The target word acts as an anchor, and the model tries to learn its embedding so that it can effectively represent and predict the context words in its vicinity.

2. **Two Summations:**
   - The **outer summation** over $t$ iterates through all the words in the corpus ($T$ total words).
   - The **inner summation** over $j$ iterates over the context window, considering all words within a fixed range $c$ of the target word $w_t$ (excluding the target word itself, $j \neq 0$). This ensures that the model accounts for multiple context words for each target word.

3. **Normalization Factor $1/T$:**
   Dividing by $T$ ensures that the loss is averaged over the entire corpus, making the training process scale-independent with respect to the corpus size.

### Breaking Down the Probability

The conditional probability $p(w_{t+j} | w_t)$ is modeled using the **softmax function**:

$$
p(w_o | w_i) = \frac{\exp(\mathbf{v}_{w_o}^{\top} \mathbf{v}_{w_i})}{\sum_{w=1}^{|V|} \exp(\mathbf{v}_w^{\top} \mathbf{v}_{w_i})}
$$

Here:
- $\mathbf{v}_{w_i}$ is the **input embedding** of the target word $w_i$.
- $\mathbf{v}_{w_o}$ is the **output embedding** of the context word $w_o$.
- $|V|$ is the vocabulary size, meaning the denominator sums over all words in the vocabulary.

The **dot product** $\mathbf{v}_{w_o}^{\top} \mathbf{v}_{w_i}$ measures the alignment or similarity between the target and context embeddings. The higher the similarity, the higher the conditional probability $p(w_o | w_i)$ after applying softmax.

### Example

Consider the sentence: **"The quick brown fox jumps over the lazy dog"** with a context window size of $c=2$. For the target word "brown," the model predicts its context words:

```python
target_word = "brown"
context = ["The", "quick", "fox", "jumps"]
# The model learns to maximize p(context | target_word)
```

**Task:**
**Task 1: Data Preprocessing**  
Implement `preprocess_corpus(corpus)` to tokenize the text, convert it to sequences of indices, and build the vocabulary.  

**Task 2: Skip-Gram Pairs**  
Write `generate_skipgram_pairs(sequences, window_size)` to generate (target, context) pairs from tokenized sequences.  

**Task 3: Model Architecture**  
- Create `create_skipgram_model(vocab_size, embedding_dim)`.  
- Use `print_model_architecture(model, input_shape)` to display the model summary.

**Task 4: Training**  
Train the model on the provided corpus with window size 2 and embedding dimension 20.

**Task 5: Embedding Visualization**  
Use `plot_word_embeddings(model, tokenizer)` to visualize word embeddings with PCA.

**Task 6: Find Similar Words**  
Implement `find_similar_words(word, tokenizer, model, top_n=3)` to find top-n similar words using cosine similarity.  
Test the function for words: `"cat"`, `"dog"`, `"love"`, `"people"`, `"toy"`, `"the"`.

<!-- cell 1 | code -->
```python
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, Dense, Lambda, Flatten
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.utils import to_categorical
import tensorflow as tf
from tensorflow.keras.callbacks import EarlyStopping


def preprocess_corpus(corpus):
    """
    Tokenize and preprocess the corpus into sequences of word indices.

    Args:
        corpus (list of str): A list of sentences (text corpus), where each sentence is a string.
            Example:
                ["The cat plays with the toy.", "The dog plays with the toy."]

    Returns:
        tokenizer (Tokenizer object imported from tensorflow.keras.preprocessing.text): Fitted tokenizer containing word-index mappings (vocab).
        sequences (list of list of int): A list of tokenized sentences, where each word in a sentence is represented by its index (using vocab word-index mappings).
            Example: [[1, 2, 3, 4, 5], [1, 6, 3, 4, 5]]
        vocab_size (int): The total number of unique words in the corpus, plus one for padding (we add pad token to make all sents have the same size, index 0).

    Example:
        input:    corpus = ["the cat plays with the toy", "The dog plays"]
        output:   Index to Word: {1: 'the', 2: 'plays', 3: 'cat', 4: 'with', 5: 'toy', 6: 'dog'}
                  sequences: [[1, 3, 2, 4, 1, 5], [1, 6, 2]]
                  vocab_size: 7
    """
    # ... your code here

# Testing Tokenizer on toy example
# ... your code here
```

<!-- cell 2 | code -->
```python
def generate_skipgram_pairs(sequences, window_size=2):
    """
    Generate skip-gram pairs from tokenized sequences using a sliding context window.

    Args:
        sequences (list): A list of tokenized sequences, where each sequence is a list of integers representing words.
            Example: [[1, 2, 3, 4, 5], [6, 7, 8]]
        window_size (int): The size of the context window on each side of the target word (default: 2).
            For example, if window_size=2, the context includes 2 words to the left and 2 words to the right of the target.

    Returns:
        pairs (list of tuple): A list of (target, context) tuples, where each tuple contains a target word and one of its context words.
            Example: [(2, 1), (2, 3), (3, 2), (3, 4), ...]
        x_train (ndarray): An array of target words for training.
            Example: [2, 2, 3, 3, ...]
        y_train (ndarray): An array of context words corresponding to each target word.
            Example: [1, 3, 2, 4, ...]

    Example:
        Input: sequences = [[1, 2, 3, 4]], window_size = 2
        Output: pairs = [(2, 1), (2, 3), (3, 2), (3, 4), (4, 3)]
                x_train = [2, 2, 3, 3, 4]
                y_train = [1, 3, 2, 4, 3]
    """

    # ... your code here





# ... your code here

# Preprocess the corpus
# ... your code here
# Generate skip-gram pairs
# ... your code here

# Print detailed information
# ... your code here
```

<!-- cell 3 | code -->
```python
def create_skipgram_model(vocab_size, embedding_dim):
    """Create Skip-gram model using Sequential API"""

    # Initialize the Sequential model
    # ... your code here

        # Embedding layer:
        # This layer is used to create word embeddings for the input words.
        # It transforms the input index (which represents a word) into a dense vector representation (embedding).
        # - vocab_size: The size of the vocabulary (number of unique words).
        # - embedding_dim: The dimensionality of the word vectors (e.g., 100, 200).
        # - input_length=1: We are providing a single word as input (length of 1).
        # - name="Word_Embedding": The name for this layer, used for clarity.
        # Embedding(..., name="Word_Embedding"),

        # Flatten layer:
        # This layer flattens the output from the embedding layer, which is a 2D matrix (batch_size, embedding_dim),
        # into a 1D vector. This is necessary before passing the data to a fully connected (Dense) layer.
        # - name="Flatten": The name for this layer, used for clarity.
        # Flatten(name="Flatten"),

        # Dense layer:
        # This layer performs a fully connected operation, mapping the flattened vector to the vocabulary size.
        # The output of this layer is a vector where each value corresponds to the probability of each word in the vocabulary.
        # - vocab_size: The number of output units, which corresponds to the size of the vocabulary.
        # - activation='softmax': Softmax activation ensures the output values are probabilities, summing up to 1.
        # - name="Softmax_Output": The name for this layer, used for clarity.
        # Dense(..., name="Softmax_Output")
        # ... your code here

    # Compile the model:
    # - optimizer='adam': Adam optimizer is used for efficient training, especially in cases with sparse gradients.
    # - loss='categorical_crossentropy': Categorical cross-entropy loss function is used for multi-class classification problems.
    # - metrics=['accuracy']: We track accuracy to evaluate the model’s performance during training.
    # ... your code here

    # Return the compiled model
    # ... your code here

def print_model_architecture(model, input_shape):
    """Print the model architecture (layers, names, and shapes)."""
    # Build the model by providing an example input shape (batch size, sequence length).

    # ... your code here

    # Print model summary to see the details about each layer and its output shapes.
    # ... your code here


# ... your code here
```

<!-- cell 4 | code -->
```python
def train_model(model, contexts, targets, epochs=300, batch_size=4):
    """Train the Skip-gram model"""
    # ... your code here

# Model parameters
# ... your code here

# Create and preprocess corpus
# ... your code here

# Generate training data
# ... your code here

# Create and train model
# ... your code here

# Print model architecture
# ... your code here

# Train the model
# ... your code here
```

<!-- cell 5 | code -->
```python
def get_word_vector(word, tokenizer, model):
    """
    Get embedding vector for a word.

    The goal of this function is to retrieve the embedding vector of a given word from the trained Skip-gram model.
    The function uses the tokenizer to look up the word index and fetch the corresponding embedding vector from the model.

    Input:
        - word (str): The word for which we want to retrieve the embedding vector.
        - tokenizer (keras.preprocessing.text.Tokenizer): The tokenizer used during model training. It provides the word index.
        - model (keras.models.Sequential): The trained Skip-gram model that contains the word embedding layer.

    Output:
        - (numpy.ndarray or None): The embedding vector of the word as a numpy array if the word is in the vocabulary.
          Returns `None` if the word is not found in the tokenizer's word index.

    Hint: use model.get_layer('layername').get_weights()[0] to get the weights of a given layer

    Example:
        - Input: word="king", tokenizer=tokenizer_object, model=model_object
        - Output: array([0.123, 0.456, ..., -0.789])  # The embedding vector of "king"

    If the word is not found:
        - Input: word="unknown_word", tokenizer=tokenizer_object, model=model_object
        - Output: None
    """
    # your code here
    # ... your code here


def find_similar_words(word, tokenizer, model, top_n=3):
    """
    Find most similar words using cosine similarity.

    The goal of this function is to find the most similar words to the input word based on cosine similarity of their
    embedding vectors. It computes the cosine similarity between the embedding vector of the input word and all the
    other word embeddings in the model's vocabulary and returns the top_n most similar words.

    Input:
        - word (str): The word for which we want to find similar words.
        - tokenizer (keras.preprocessing.text.Tokenizer): The tokenizer used during model training. It provides the word index and index_word mapping.
        - model (keras.models.Sequential): The trained Skip-gram model with the word embeddings.
        - top_n (int, optional): The number of most similar words to return (default is 3).

    Output:
        - (list of tuples): A list of tuples, each containing a word and its similarity score.
          The list is sorted in descending order of similarity, and the length of the list is at most `top_n`.
          Each tuple is of the form (word, similarity).

    Example:
        - Input: word="king", tokenizer=tokenizer_object, model=model_object, top_n=3
        - Output:
          [("queen", 0.89),
           ("prince", 0.75),
           ("monarch", 0.72)]

    If the word is not in the vocabulary:
        - Input: word="unknown_word", tokenizer=tokenizer_object, model=model_object, top_n=3
        - Output: []
    """
    # ... your code here


def plot_word_embeddings(model, tokenizer):
    """Visualize word embeddings using PCA"""

    # Get the embedding weights from the model's 'Word_Embedding' layer
    # model.get_layer('Word_Embedding').get_weights()[0] returns the weight matrix of the embedding layer
    # This matrix has a shape of (vocab_size, embedding_dim), where each row is a word's embedding.
    # ... your code here

    # Apply PCA (Principal Component Analysis) to reduce the dimensionality of the embeddings
    # from high-dimensional space (e.g., 100 dimensions) to 2 dimensions for visualization.
    # ... your code here

    # Create a plot to visualize the 2D word embeddings
    # ... your code here

    # Loop through the vocabulary and plot each word's reduced embedding (2D coordinates)
    # ... your code here

        # Plot the word's embedding as a scatter point
        # ... your code here

        # Annotate the scatter point with the word (placing the word label at the coordinates)
        # ... your code here

    # Set the title for the plot
    # ... your code here

    # Enable the grid for better visibility of the plot
    # ... your code here

    # Show the plot
    # ... your code here


# ... your code here
```
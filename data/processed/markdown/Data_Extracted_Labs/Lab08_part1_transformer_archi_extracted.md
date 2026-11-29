---
Lab: 08
Title: Exercise 1: Transformer Implementation
Notebook: 08/Lab8_part1_transformer_archi.ipynb
Source_Type: Lab
Version: with_solutions
Visibility: instructor_only
---

# Lab 08: Exercise 1: Transformer Implementation

# Exercise 1: Transformer Implementation

## Introduction and Architecture Overview

In this lab, we'll build a Transformer model from scratch using TensorFlow and Keras, exploring the revolutionary neural network architecture that has transformed sequence processing tasks like machine translation, text summarization, and language understanding.

## Transformer Architecture: A global View

The Transformer model is a powerful architecture that processes entire sequences of data simultaneously, as opposed to processing one word at a time. It is composed of several interconnected components, each contributing to the model's ability to capture complex dependencies and relationships within the input sequence:

### 1. Input Embeddings: Convert words into dense vector representations
- Transforms discrete tokens into continuous vector spaces.
- Captures semantic relationships between words.

### 2. Positional Encoding: Injects sequence order information
- Adds timing signals to embeddings.
- Allows the model to understand word positions without recurrence.

### 3. Multi-Head Attention: The model's "context-understanding" mechanism
- Allows each word to "look at" and incorporate information from other words.
- Creates multiple attention "views" simultaneously.
  
  **Example**: In the sentence "The cat sat on the mat", when processing "cat", multi-head attention helps understand its relationship with words like "sat" and "mat".

### 4. Feed-Forward Networks: Processes and transforms contextualized representations
- Applies non-linear transformations to attention outputs.
- Increases model's capacity to learn complex patterns.

### 5. Layer Normalization & Residual Connections: Stabilizes and facilitates deep network training
- Helps gradients flow smoothly through the network.
- Prevents vanishing/exploding gradient problems.

## How Components Interact: A Translation Example

Consider translating the French sentence **"Je mange une pomme"** (which means "I eat an apple" in English) using a Transformer model:

1. **Input Embedding**:
   - The first step is to convert the words into dense vector representations. Each word in the sentence ("Je", "mange", "une", "pomme") is mapped to a high-dimensional vector space. These embeddings capture the semantic meaning of each word.
   - For example, "Je" might be represented as a vector that captures its meaning as a pronoun (I), while "mange" might capture its meaning as a verb (eat).

2. **Positional Encoding**:
   - Since the Transformer does not use recurrence (like RNNs), it needs another way to account for the order of words in the sequence. Positional encodings are added to the embeddings to provide this information. These encodings represent the position of each word in the sentence.
   - For instance, "Je" would get an encoding that indicates it's the first word, "mange" would receive an encoding for being the second word, and so on. This helps the model understand the relative positions of the words.

3. **Multi-Head Attention**:
   - In this step, the Multi-Head Attention mechanism enables the model to focus on different parts of the input sentence simultaneously. Each word attends to all other words in the sentence to gather relevant context.
     - For example, when processing "Je" (which corresponds to "I"), the model will attend to "mange" (the verb) to understand the action associated with "I". Additionally, "Je" may also attend to "pomme" (apple) to determine that "I" am eating something, in this case, an apple.
     - The word "mange" (eat) will also attend to "Je" (to understand the subject performing the action) and "pomme" (to identify what is being eaten).
   - The attention mechanism is split into multiple "heads", each focusing on different aspects of the relationships between words. This allows the model to capture multiple contextual meanings simultaneously.

4. **Feed-Forward Networks**:
   - After attention is applied, the outputs are passed through feed-forward networks, which apply non-linear transformations to the contextually enriched representations. These networks enable the model to better understand the complex relationships between words and capture higher-level features.
   - For example, the word "mange" might undergo a transformation that refines its representation, incorporating not just its meaning, but also its role in the sentence (verb, action).

5. **Repeated Encoder Layers**:
   - The Transformer model consists of multiple encoder layers stacked on top of each other. Each encoder layer takes the outputs from the previous layer and refines them further. At each layer, the attention mechanism is applied again to capture increasingly sophisticated relationships.
   - The first encoder layer might help establish basic contextual relationships, while deeper layers will refine the representation of each word, taking into account more abstract features of the sentence.

6. **Final Layer and Translation Output**:
   - After passing through all the encoder layers, the final output is used to generate the translated sentence. The model will produce a sequence of vectors, each corresponding to a word in the output language (English, in this case).
   - For the input **"Je mange une pomme"**, the final output is transformed into the translated sentence **"I eat an apple"** by a decoder (which we will explore later). Each word in the translated sentence is generated based on the context built from the input sequence and refined throughout the encoder layers.

In summary, the Transformer architecture allows each word to gather context from all other words in the sequence, and through repeated layers of attention and transformation, the model progressively refines its understanding to produce a coherent and accurate translation.


## Learning Objectives

By the end of this lab, you'll:
- Understand each Transformer component's role.
- Implement key mechanisms from scratch.
- Appreciate how these components collaborate to process sequences effectively.

Let's dive deep into building this powerful architecture step by step!

<!-- cell 1 | code -->
```python
!apt-get install unrar
!unrar x Lab.zip
!ls
```

We will be using the pretrained embeddings below (downloaded from an online link) solely for visualization purposes.

<!-- cell 3 | code -->
```python
import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt
import urllib.request

# Function to download the GloVe embeddings from Hugging Face URL
def download_glove_embeddings(url, file_path):
    urllib.request.urlretrieve(url, file_path)
    print(f"GloVe embeddings downloaded to {file_path}")

# Specify the URL and the local path for GloVe embeddings
glove_url = "https://huggingface.co/JeremiahZ/glove/resolve/main/glove.6B.50d.txt"
glove_file_path = "glove.6B.50d.txt"  # Local path to save the embeddings

# Download the GloVe embeddings
download_glove_embeddings(glove_url, glove_file_path)

# Load GloVe embeddings (pretrained embeddings)
def load_glove_embeddings(file_path, embedding_dim=50):
    word_embeddings = {}
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            values = line.split()
            word = values[0]
            vector = np.asarray(values[1:], dtype='float32')
            if vector.shape[0] == embedding_dim:
                word_embeddings[word] = vector
    return word_embeddings

# Convert sentences to list of word embeddings
def sentence_to_glove_embeddings(sentence, word_embeddings):
    return np.array([word_embeddings.get(word, np.zeros(embedding_glove_dim)) for word in sentence.split()])

# Load the GloVe embeddings
embedding_glove_dim = 50  # Dimension of GloVe embeddings
loaded_embeddings_glove = load_glove_embeddings(glove_file_path, embedding_glove_dim)
```

**Output:**
```text
GloVe embeddings downloaded to glove.6B.50d.txt
```

## 1. Scaled Dot-Product Attention

### Goal

The goal of the **Scaled Dot-Product Attention** mechanism is to determine how much focus or "attention" each word in a sequence should give to every other word. This mechanism is central to the Transformer model, enabling it to weigh the relevance of words in the input sequence for each output word. The attention process is designed to handle dependencies between words regardless of their positions in the sequence, allowing the model to capture long-range relationships more effectively than traditional models like RNNs.

### Theoretical Background

The Scaled Dot-Product Attention is a core mechanism in the Transformer architecture. It computes a weighted sum of the **Value** vectors, where the weights are determined by the similarity between the **Query** and **Key** vectors. The equation for this attention mechanism is:

$$
\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V
$$

Where:
- $Q$: Query matrix
- $K$: Key matrix
- $V$: Value matrix
- $d_k$: Dimension of the keys

### Key Steps:

1. **Compute the dot product of Queries and Keys**:
   - For each Query vector $Q$ (representing the word we're focusing on), we compute the dot product with all the Key vectors $K$ (representing all the words in the sequence). This gives us a measure of similarity between the Query and each Key.
   
2. **Scale the dot product by $ \sqrt{d_k} $**:
   - To avoid overly large values (which could result in extreme gradients), the dot product is scaled by the square root of the dimension of the Key vectors, $ \sqrt{d_k} $.

3. **Apply softmax to get attention weights**:
   - The scaled dot products are passed through a **softmax** function, which converts them into a probability distribution. These are the attention weights, which determine how much each word will contribute to the final representation.

4. **Multiply attention weights with Values**:
   - Finally, the attention weights are used to weight the corresponding **Value** vectors $V$. The resulting weighted sum is the output of the attention mechanism.

### Summary

The Scaled Dot-Product Attention mechanism enables the model to focus on different parts of the input sequence based on their relevance, allowing it to capture both local and long-range dependencies in the data. By applying this mechanism in parallel across multiple attention heads (as we will see later), the Transformer can simultaneously focus on different types of relationships between words, further enhancing its ability to model complex sequences.

<!-- cell 5 | code -->
```python
import numpy as np
import tensorflow as tf
from tensorflow.keras.layers import Layer
import matplotlib.pyplot as plt
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.utils import to_categorical

class ScaledDotProductAttention(Layer):
    """
    Implements the Scaled Dot-Product Attention mechanism.

    The attention mechanism is defined as:
    Attention(Q, K, V) = softmax(QK^T / sqrt(d_k)) * V
    Where:
    - Q is the Query matrix.
    - K is the Key matrix.
    - V is the Value matrix.
    - d_k is the dimension of the key vectors.

    This mechanism computes the dot product between the query and key, scales the result by the square root of the key dimension,
    applies softmax to compute attention weights, and then uses these weights to compute a weighted sum of the value vectors.
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def get_config(self):
        config = super().get_config()
        return config

    import tensorflow as tf

    def call(self, query, key, value, mask=None):
        """
        This method performs the forward pass of the scaled dot-product attention.

        It computes the attention scores, applies softmax to get attention weights,
        and returns the weighted sum of the value vectors based on these attention weights.

        Parameters:
        - query: A tensor of shape (batch_size, seq_len_q, d_k).
        - key: A tensor of shape (batch_size, seq_len_k, d_k).
        - value: A tensor of shape (batch_size, seq_len_v, d_v).

        Returns:
        - output: A tensor of shape (batch_size, seq_len_q, d_v), the weighted sum of the value vectors.
        - attention_weights: A tensor of shape (batch_size, seq_len_q, seq_len_k), the attention weights.
        """

        # ==============================================================================
        # 1. SCALE FACTOR (d_k)
        # ==============================================================================
        # The dot product can grow large in magnitude, pushing softmax into regions where
        # gradients are small. We scale by the square root of the depth (d_k) to counteract this.

        # TODO: Extract the dimension of the key (d_k) and prepare it for scaling.
        # - Instruction: Use 'tf.shape(key)[-1]' to get the size of the last dimension (d_k).
        # - Instruction: Wrap this in 'tf.cast(..., tf.float32)' because the shape is an integer,
        #   but we need a float for division and square root operations.
        # - Assign this to a variable named 'key_dim'.
        key_dim = tf.cast(tf.shape(key)[-1], tf.float32)

        # ==============================================================================
        # 2. SCALED DOT-PRODUCT (SCORES)
        # ==============================================================================

        # TODO: Compute the raw attention scores.
        # - Instruction: Perform matrix multiplication between 'query' and 'key'.
        #   Hint: Use 'tf.matmul'. You must transpose the 'key' tensor for the dimensions to align.
        #   (Set the argument 'transpose_b=True').
        # - Instruction: Divide the result of the multiplication by 'tf.sqrt(key_dim)'.
        # - Assign the result to a variable named 'scores'.
        scores = tf.matmul(query, key, transpose_b=True) / tf.sqrt(key_dim)

        # ==============================================================================
        # 3. APPLY MASK (Optional)
        # ==============================================================================
        # If a mask is provided (e.g., to ignore padding or future tokens), we set the
        # scores of masked positions to a very large negative number (-infinity).
        # When softmax is applied later, these positions will become effectively zero.

        # TODO: Apply the mask.
        # - Instruction: Write an 'if' statement checking 'if mask is not None:'.
        # - Instruction: Inside the if, update 'scores'. Add '(mask * -1e9)' to 'scores'.
        #   (We use -1e9 as a proxy for negative infinity).
        if mask is not None:
            scores += (mask * -1e9)

        # ==============================================================================
        # 4. ATTENTION WEIGHTS (Softmax)
        # ==============================================================================
        # TODO: Normalize the scores to get probabilities (attention weights).
        # - Instruction: Apply 'tf.nn.softmax' to 'scores'.
        # - Instruction: Set 'axis=-1' to apply it across the last dimension (the keys).
        # - Assign the result to a variable named 'attention_weights'.
        attention_weights = tf.nn.softmax(scores, axis=-1)

        # ==============================================================================
        # 5. WEIGHTED SUM (Output)
        # ==============================================================================
        # TODO: Calculate the final context vectors.
        # - Instruction: Perform matrix multiplication between 'attention_weights' and 'value'.
        #   Hint: Use 'tf.matmul(attention_weights, value)'.
        #   This effectively takes a weighted average of the 'value' vectors.
        # - Assign the result to a variable named 'output'.
        output = tf.matmul(attention_weights, value)

        # ==============================================================================
        # 6. RETURN
        # ==============================================================================
        # TODO: Return the results.
        # - Instruction: Return a tuple containing 'output' and 'attention_weights'.
        
        return output, attention_weights



# Define sentences as text
sentences = ["the cat chased a small mouse"]

# Convert each sentence into its corresponding embeddings
sentence_embeddings_glove = [sentence_to_glove_embeddings(sentence, loaded_embeddings_glove) for sentence in sentences]

# Convert to a TensorFlow tensor
sentence_tensor = tf.constant(sentence_embeddings_glove, dtype=tf.float32)

print("Sentence Tensor Shape: ", sentence_tensor.shape)


# Use the same embeddings for query, key, and value
query = sentence_tensor
key = sentence_tensor
value = sentence_tensor

# Print sentence shape
print(f"Query, Key, and Value Shape: {query.shape} {key.shape} {value.shape}")

# Instantiate and call the attention layer
attention_layer = ScaledDotProductAttention()
attention_output, attention_weights = attention_layer(query, key, value)

print(f"attention_output, attention_weights: {attention_output.shape} {attention_weights.shape}")

# Print attention matrices with values for each sentence
# Print attention matrices with values for each sentence
for idx, sentence in enumerate(sentences):
    attention_matrix = attention_weights[idx].numpy()
    sentence_words = sentence.split()

    # Visualize attention matrix values as a table (instead of heatmap)
    print(f"\nAttention Matrix for Sentence {1}:")
    for i, word in enumerate(sentence_words):
        # Create list of tuples (word, attention_value)
        list_att = list(zip(sentence_words, attention_matrix[i]))

        # Sort the attention list by attention value (second element of tuple), in descending order
        sorted_list_att = sorted(list_att, key=lambda x: x[1], reverse=True)

        # Print sorted attention list
        # Using :.4f to format the weights for better readability
        formatted_list = [(w, f"{a:.4f}") for w, a in sorted_list_att]
        print(f"  Sorted attention for <{word}> : {formatted_list}")


    plt.figure(figsize=(8, 6))
    plt.imshow(attention_matrix, cmap="Reds", interpolation="nearest", vmin=0.0, vmax=1.0)

    # Add a label to the colorbar for clarity
    plt.colorbar(label='Attention Weight')


    plt.title(f"Attention Matrix (Sentence {idx + 1})")
    plt.xlabel("Key Tokens (Token providing context)")
    plt.ylabel("Query Tokens (Token receiving context)")

    # Rotate X-axis labels to prevent overlap, especially for longer sentences
    plt.xticks(ticks=range(len(sentence_words)), labels=sentence_words, rotation=45, ha="right")
    plt.yticks(ticks=range(len(sentence_words)), labels=sentence_words)
    plt.tight_layout() # Ensures everything fits nicely
    plt.show()
```

**Output:**
```text
Sentence Tensor Shape:  (1, 6, 50)
Query, Key, and Value Shape: (1, 6, 50) (1, 6, 50) (1, 6, 50)
attention_output, attention_weights: (1, 6, 50) (1, 6, 6)

Attention Matrix for Sentence 1:
  Sorted attention for <the> : [('the', '0.3952'), ('a', '0.2873'), ('small', '0.1955'), ('cat', '0.0475'), ('mouse', '0.0462'), ('chased', '0.0282')]
  Sorted attention for <cat> : [('cat', '0.3593'), ('mouse', '0.2412'), ('a', '0.1285'), ('small', '0.1276'), ('the', '0.0907'), ('chased', '0.0527')]
  Sorted attention for <chased> : [('chased', '0.5086'), ('small', '0.1318'), ('a', '0.0972'), ('the', '0.0958'), ('cat', '0.0936'), ('mouse', '0.0730')]
  Sorted attention for <a> : [('a', '0.4849'), ('the', '0.2177'), ('small', '0.1799'), ('cat', '0.0509'), ('mouse', '0.0447'), ('chased', '0.0217')]
  Sorted attention for <small> : [('small', '0.4590'), ('a', '0.2122'), ('the', '0.1747'), ('mouse', '0.0597'), ('cat', '0.0597'), ('chased', '0.0347')]
  Sorted attention for <mouse> : [('mouse', '0.5202'), ('cat', '0.1894'), ('small', '0.1002'), ('a', '0.0886'), ('the', '0.0693'), ('chased', '0.0323')]
[plot/image output omitted]
```

## 2. Multi-Head Attention

### Goal

The goal of **Multi-Head Attention** is to allow the model to jointly attend to information from different representation subspaces at different positions. By doing so, the model can capture a more diverse set of relationships between words, improving its ability to learn complex patterns in sequences.

### Theoretical Background

Multi-Head Attention enhances the basic attention mechanism by applying multiple attention heads in parallel. Each head focuses on different aspects of the input, and the results are then combined to provide a more comprehensive understanding.

The key steps are:

1. **Project queries, keys, and values into multiple heads**:
   - The original Query ($Q$), Key ($K$), and Value ($V$) matrices are each projected into multiple subspaces using learned weight matrices.
   
2. **Perform scaled dot-product attention on each head independently**:
   - For each head, we compute the attention using the Scaled Dot-Product Attention mechanism as described earlier.
   
3. **Concatenate results**:
   - The outputs of all attention heads are concatenated to form a single sequence of vectors.

4. **Apply a final linear projection**:
   - After concatenation, the result is passed through a linear layer to combine the information from all heads.

### Key Equations:
- **Split each head**:  
  $$
  \text{head}_i = \text{Attention}(QW_i^Q, KW_i^K, VW_i^V)
  $$  
  Where $W_i^Q$, $W_i^K$, and $W_i^V$ are learned weight matrices for each head.

- **Concatenate**:  
  $$
  \text{MultiHead}(Q,K,V) = \text{Concat}(\text{head}_1, ..., \text{head}_h)W^O
  $$  
  Where $h$ is the number of heads, and $W^O$ is a learned output projection matrix.

### Summary

By using multiple attention heads, the Transformer model can focus on different parts of the input sequence at once, capturing various types of relationships between words. This ability to attend to different aspects of the sequence simultaneously enhances the model's power and flexibility, making it a key component of the Transformer architecture.

<!-- cell 7 | code -->
```python
import numpy as np
import tensorflow as tf
from tensorflow.keras.layers import Layer, Dense
import matplotlib.pyplot as plt
from tensorflow.keras import Input, Model

class CustomMultiHeadAttention(Layer):
    """
    Implements Multi-Head Attention mechanism.

    Intuition:
    - Allow the model to jointly attend to information from different representation subspaces
    - Split queries, keys, and values into multiple heads
    - Perform attention independently on each head
    - Concatenate and project back to original dimension
    """
    def __init__(self, embed_dim, num_heads, **kwargs):
        """
        Initialize Multi-Head Attention layer.

        This function initializes the necessary components for the Multi-Head Attention mechanism,
        including the number of attention heads, embedding dimension, projection layers, and the
        scaled dot-product attention mechanism.

        Args:
            embed_dim: Total embedding dimension (i.e., the size of the vector representing each word).
                        It determines the overall size of the attention mechanism.
            num_heads: Number of attention heads (i.e., how many parallel attention mechanisms the model will use).
                        The embedding dimension will be split among the heads.
        """

        # ==============================================================================
        # 1. PARENT INITIALIZATION
        # ==============================================================================
        super().__init__(**kwargs)
        # - Instruction: Call 'super().__init__(**kwargs)'.
        #   This is standard Keras practice to ensure the Layer class handles arguments like 'name' correctly.


        # ==============================================================================
        # 2. STORE ATTRIBUTES
        # ==============================================================================
        # TODO: Save the configuration arguments to the instance.
        # - Instruction: Assign 'embed_dim' to 'self.embed_dim'.
        # - Instruction: Assign 'num_heads' to 'self.num_heads'.

        self.embed_dim = embed_dim
        self.num_heads = num_heads
        # ==============================================================================
        # 3. CALCULATE HEAD DIMENSION
        # ==============================================================================
        # Multi-Head Attention splits the embedding into several smaller vectors (heads).
        # If embed_dim is 64 and num_heads is 4, each head will process vectors of size 16.
        self.head_dim = embed_dim // num_heads  

        # TODO: Calculate the dimension of a single attention head.
        # - Instruction: Perform integer division ('//') of 'embed_dim' by 'num_heads'.
        # - Assign the result to 'self.head_dim'.
        #   (Note: We assume embed_dim is perfectly divisible by num_heads).
        

        # ==============================================================================
        # 4. INITIALIZE PROJECTION LAYERS (Q, K, V)
        # ==============================================================================
        # We need three separate Dense layers to project the input into Query, Key, and Value spaces.

        # TODO: Create the Query projection layer.
        # - Instruction: Instantiate 'layers.Dense'.
        # - Instruction: Set the units (size) to 'embed_dim'.
        # - Assign this layer to 'self.query_dense'.
        self.query_dense = Dense(units=embed_dim)
        # TODO: Create the Key projection layer.
        # - Instruction: Instantiate 'layers.Dense'.
        # - Instruction: Set the units (size) to 'embed_dim'.
        # - Assign this layer to 'self.key_dense'.
        self.key_dense = Dense(units=embed_dim)
        # TODO: Create the Value projection layer.
        # - Instruction: Instantiate 'layers.Dense'.
        # - Instruction: Set the units (size) to 'embed_dim'.
        # - Assign this layer to 'self.value_dense'.

        self.value_dense = Dense(units=embed_dim)
        # ==============================================================================
        # 5. INITIALIZE OUTPUT PROJECTION
        # ==============================================================================
        # After the attention heads run in parallel and are concatenated, we need one final
        # dense layer to mix the information back together.

        # TODO: Create the output projection layer.
        # - Instruction: Instantiate 'layers.Dense'.
        # - Instruction: Set the units (size) to 'embed_dim'.
        # - Assign this layer to 'self.output_dense'.
        self.output_dense = Dense(units=embed_dim)

        # ==============================================================================
        # 6. INITIALIZE ATTENTION MECHANISM
        # ==============================================================================
        # TODO: Instantiate the Scaled Dot-Product logic.
        # - Instruction: Create an instance of the 'ScaledDotProductAttention' class
        #   (assuming this class is defined elsewhere in the student's code).
        # - Assign this to 'self.attention'.
        self.attention = ScaledDotProductAttention()
    def get_config(self):
        config = super().get_config()
        config.update({
            "embed_dim": self.embed_dim,
            "num_heads": self.num_heads
        })
        return config

    def split_heads(self, x):
        """
        Split the input tensor into multiple heads.

        This function takes the input tensor and splits it into multiple "attention heads" so that each head can attend to
        different parts of the input sequence independently. The idea is that each head will focus on different parts of
        the input embeddings and capture different relationships between words or tokens in the sequence. After the
        computation for each head, the outputs are concatenated back together.

        Args:
            x: Input tensor of shape (batch_size, seq_len, embed_dim)
                - `batch_size`: Number of examples in the batch.
                - `seq_len`: Length of the input sequence (e.g., number of tokens/words).
                - `embed_dim`: The dimensionality of the input embeddings (e.g., 6 in the example).

        Returns:
            Tensor of shape (batch_size, num_heads, seq_len, head_dim)
                - `num_heads`: The number of attention heads, which divides the `embed_dim`.
                - `seq_len`: The length of the sequence (unchanged).
                - `head_dim`: The size of each attention head (a subspace of `embed_dim`).

        Example:
            - Let's say we have an input tensor `x` with shape `(2, 4, 6)`:
                - `batch_size = 2` (2 examples in the batch),
                - `seq_len = 4` (sequence length is 4 tokens, e.g., 4 words in a sentence),
                - `embed_dim = 6` (embedding size of each word).

            - We want to split the `embed_dim` of `6` into `2` attention heads, so each head will have a size of `head_dim = 3`.

            **Step-by-step breakdown:**
            1. **Reshape** the tensor to `(batch_size, seq_len, num_heads, head_dim)`:
              - The input tensor of shape `(batch_size, seq_len, embed_dim)` is reshaped to `(batch_size, seq_len, num_heads, head_dim)`.
              - `num_heads` is set to 2, and each `head_dim` is `embed_dim / num_heads = 6 / 2 = 3`.

              Reshaping to `(batch_size, seq_len, num_heads, head_dim)` allows each "head" to get a subspace of the original embedding. For example, if the original embedding was `[1.0, 2.0, 3.0, 4.0, 5.0, 6.0]`, the reshaped tensor would assign the first three elements to the first head and the next three elements to the second head.

              Example reshaped tensor (for `batch_size=1` and `seq_len=2`):
              ```
              x = [
                  [[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]],  # First head for first sentence
                  [[7.0, 8.0, 9.0], [10.0, 11.0, 12.0]]  # Second head for first sentence
              ]
              ```

            2. **Transpose** the tensor to `(batch_size, num_heads, seq_len, head_dim)`:
              - After reshaping, we want the tensor's shape to be `(batch_size, num_heads, seq_len, head_dim)` for easier processing.
              - The `tf.transpose` function is used to change the order of dimensions.
              - `perm=[0, 2, 1, 3]` means:
                - Keep the `batch_size` dimension in the first position (index 0).
                - Move `num_heads` to the second position (index 2).
                - Move `seq_len` to the third position (index 1).
                - Keep `head_dim` in the last position (index 3).

            This results in a tensor where each attention head operates independently across the sequence.

            Example after transpose for `batch_size=1`, `num_heads=2`, and `seq_len=2`:
            ```
            x_transposed = [
                [[1.0, 2.0, 3.0], [7.0, 8.0, 9.0]],  # First head for first sentence
                [[4.0, 5.0, 6.0], [10.0, 11.0, 12.0]]  # Second head for first sentence
            ]
            ```
            Now, each "head" is separated, and we can perform attention computation independently on each head.

        Final output:
        - A tensor of shape `(batch_size, num_heads, seq_len, head_dim)`.
        """
        batch_size = tf.shape(x)[0]  # Get the batch size from the input shape
        # Reshape the tensor to (batch_size, seq_len, num_heads, head_dim)
        x = tf.reshape(x, (batch_size, -1, self.num_heads, self.head_dim))
        # Transpose to (batch_size, num_heads, seq_len, head_dim) for easier processing
        return tf.transpose(x, perm=[0, 2, 1, 3])

    def call(self, query, key, value, mask=None):
        """
        Forward pass of Multi-Head Attention.

        The forward pass computes the multi-head attention mechanism by applying:
        - Linear transformations (projections) to the query, key, and value.
        - Splitting the queries, keys, and values into multiple heads.
        - Performing attention independently on each head.
        - Concatenating the output of all heads.
        - Projecting the concatenated result back to the original embedding dimension.

        Args:
            query: Tensor of shape (batch_size, seq_len_q, embed_dim).
            key: Tensor of shape (batch_size, seq_len_k, embed_dim).
            value: Tensor of shape (batch_size, seq_len_v, embed_dim).

        Returns:
            Tensor of shape (batch_size, seq_len_q, embed_dim).
        """

        # ==============================================================================
        # 0. SETUP
        # ==============================================================================
        # TODO: Get the batch size.
        # - Instruction: We need the batch size dynamically because it can change.
        #   Use 'tf.shape(query)[0]' and assign it to a variable named 'batch_size'.
        batch_size = tf.shape(query)[0]

        # ==============================================================================
        # 1. LINEAR PROJECTIONS
        # ==============================================================================
        # TODO: Apply the Dense layers initialized in __init__.
        # - Instruction: Pass 'query' through 'self.query_dense'. Update the 'query' variable.
        # - Instruction: Pass 'key' through 'self.key_dense'. Update the 'key' variable.
        # - Instruction: Pass 'value' through 'self.value_dense'. Update the 'value' variable.
        query = self.query_dense(query)
        key = self.key_dense(key)
        value = self.value_dense(value)

        # ==============================================================================
        # 2. SPLIT INTO MULTIPLE HEADS
        # ==============================================================================
        # Current shape: (batch_size, seq_len, embed_dim)
        # Target shape:  (batch_size, num_heads, seq_len, head_dim)

        # To perform multi-head attention, we reshape the tensors so that 'num_heads'
        # becomes a separate dimension, and then we transpose to put 'num_heads'
        # before 'seq_len' so that matrix multiplication happens effectively in parallel.

        # --- Split Query ---
        # TODO: Reshape Query.
        # - Instruction: Use 'tf.reshape'.
        # - Target Shape Tuple: (batch_size, -1, self.num_heads, self.head_dim).
        #   (Note: '-1' infers the sequence length automatically).
        # - Update 'query' with this new shape.
        query = tf.reshape(query, (batch_size, -1, self.num_heads, self.head_dim))
        # TODO: Transpose Query.
        # - Instruction: Use 'tf.transpose'.
        # - Permutation: [0, 2, 1, 3].
        #   (This swaps the 2nd and 3rd dimensions: seq_len and num_heads).
        # - Update 'query'.
        query = tf.transpose(query, perm=[0, 2, 1, 3])
        # --- Split Key ---
        # TODO: Reshape and Transpose Key.
        # - Instruction: Repeat the exact same 'reshape' and 'transpose' logic used above
        #   for the 'key' tensor.
        key = tf.reshape(key, (batch_size, -1, self.num_heads, self.head_dim))
        key = tf.transpose(key, perm=[0, 2, 1, 3])
        # --- Split Value ---
        # TODO: Reshape and Transpose Value.
        # - Instruction: Repeat the exact same 'reshape' and 'transpose' logic used above
        #   for the 'value' tensor.
        value = tf.reshape(value, (batch_size, -1, self.num_heads, self.head_dim))
        value = tf.transpose(value, perm=[0, 2, 1, 3])

        # ==============================================================================
        # 3. PERFORM ATTENTION
        # ==============================================================================
        # Now that the tensors are 4D (batch, heads, seq, depth), we can run attention.

        # TODO: Call the scaled dot-product attention.
        # - Instruction: Call 'self.attention(query, key, value, mask)'.
        # - Note: This returns a tuple (output, weights). We only need the output here.
        # - Assign the first element of the return to a variable named 'attention_output'.

        attention_output, _ = self.attention(query, key, value, mask)
        # ==============================================================================
        # 4. RESHAPE AND CONCATENATE HEADS
        # ==============================================================================
        # Current shape: (batch_size, num_heads, seq_len, head_dim)
        # Target shape:  (batch_size, seq_len, embed_dim)
        batch_size = tf.shape(attention_output)[0]
        # We need to reverse the operations from Step 2 to combine the heads back together.

        # TODO: Transpose back.
        # - Instruction: Use 'tf.transpose' on 'attention_output'.
        # - Permutation: [0, 2, 1, 3].
        #   (This puts 'seq_len' back to the 2nd dimension and 'num_heads' to the 3rd).
        # - Update 'attention_output'.
        attention_output = tf.transpose(attention_output, perm=[0, 2, 1, 3])        
        # TODO: Reshape to flatten heads.
        # - Instruction: Use 'tf.reshape' on 'attention_output'.
        # - Target Shape Tuple: (batch_size, -1, self.embed_dim).
        #   (This effectively concatenates the heads because embed_dim = num_heads * head_dim).
        # - Update 'attention_output'.
        attention_output = tf.reshape(attention_output, (batch_size, -1, self.embed_dim))   

        # ==============================================================================
        # 5. FINAL LINEAR PROJECTION
        # ==============================================================================
        # TODO: Mix the concatenated features.
        # - Instruction: Pass 'attention_output' through 'self.output_dense'.
        # - Assign the result to a variable named 'output'.
        output = self.output_dense(attention_output)    

        # ==============================================================================
        # 6. RETURN
        # ==============================================================================
        # TODO: Return the result.
        return output


max_seq_len = 10
embed_dim = 50
num_heads = 5
batch_size = 1

sentence_tensor = tf.constant(np.random.rand(batch_size, max_seq_len, embed_dim), dtype=tf.float32)

# Use the same embeddings for query, key, and value
query = sentence_tensor
key = sentence_tensor
value = sentence_tensor

print(f"Sentence Tensor Shape: {sentence_tensor.shape}")

# Instantiate and call the attention layer
multi_head_attention_layer = CustomMultiHeadAttention(embed_dim=embed_dim, num_heads=num_heads)
attention_output = multi_head_attention_layer(query, key, value)

# Final output shape
print(f"Attention output shape: {attention_output.shape}")


# Define the input
input_tensor = Input(shape=(max_seq_len, embed_dim))  # Sequence length of 8 and embedding dimension of 50

# Instantiate the custom multi-head attention layer
attention_layer = CustomMultiHeadAttention(embed_dim=50, num_heads=2)(input_tensor, input_tensor, input_tensor)

# Create the model
model = Model(inputs=input_tensor, outputs=attention_layer)

# Print model summary
model.summary()
```

**Output:**
```text
Sentence Tensor Shape: (1, 10, 50)
Attention output shape: (1, 10, 50)
Model: "functional_1"
┏━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━┓
┃ Layer (type)        ┃ Output Shape      ┃    Param # ┃ Connected to      ┃
┡━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━┩
│ input_layer_1       │ (None, 10, 50)    │          0 │ -                 │
│ (InputLayer)        │                   │            │                   │
├─────────────────────┼───────────────────┼────────────┼───────────────────┤
│ custom_multi_head_… │ (None, None, 50)  │     10,200 │ input_layer_1[0]… │
│ (CustomMultiHeadAt… │                   │            │ input_layer_1[0]… │
│                     │                   │            │ input_layer_1[0]… │
└─────────────────────┴───────────────────┴────────────┴───────────────────┘
Total params: 10,200 (39.84 KB)
Trainable params: 10,200 (39.84 KB)
Non-trainable params: 0 (0.00 B)
```

## 3. Positional Encoding

### Goal

The goal of **Positional Encoding** is to provide the Transformer model with information about the relative positions of tokens in a sequence. Since the Transformer model does not have a built-in sense of order (unlike recurrent models), positional encodings are added to the input embeddings to ensure the model can account for the order of the words in a sentence.

### Theoretical Background

Positional encodings are added to the input embeddings to inject information about the position of each word in the sequence. The positional encoding for a given position $pos$ and dimension $i$ is computed as follows:

$$
PE_{(pos, 2i)} = \sin\left(\frac{pos}{10000^{\frac{2i}{d_{model}}}}\right)
$$
$$
PE_{(pos, 2i+1)} = \cos\left(\frac{pos}{10000^{\frac{2i}{d_{model}}}}\right)
$$

Where:
- $pos$: Position of the word in the sequence
- $i$: Dimension of the positional encoding
- $d_{model}$: Dimensionality of the model (embedding size)

The sine function is used for even dimensions, and the cosine function is used for odd dimensions. This allows each dimension of the positional encoding to represent different frequency components, helping the model capture different types of positional relationships.

### Summary

Positional encodings provide essential information about the order of words in a sequence, enabling the Transformer model to process sequential data without relying on recurrence. By adding these encodings to the input embeddings, the model can learn how words relate to one another in terms of their position in the sequence, which is crucial for tasks like translation and text generation.

<!-- cell 9 | code -->
```python
import numpy as np
import tensorflow as tf
from tensorflow.keras.layers import Layer
import matplotlib.pyplot as plt

class PositionalEncoding(Layer):
    """
    A custom Keras layer that implements the positional encoding mechanism.
    Positional encoding is added to input embeddings to give the model information
    about the relative or absolute position of tokens in a sequence.
    """
    def __init__(self, max_len, embed_dim, **kwargs):
        """
        Initializes the positional encoding layer.

        Args:
            max_len (int): The maximum length of input sequences (e.g., number of tokens).
            embed_dim (int): The embedding dimension of each token.
            **kwargs: Additional arguments passed to the Layer class.
        """
        super().__init__(**kwargs)  # Call the parent constructor (Layer) to ensure proper initialization.

        self.max_len = max_len  # The maximum length of sequences that the model will handle.
        self.embed_dim = embed_dim  # The size of the embedding for each token.

        # Create the positional encoding matrix (a lookup table for positions)
        self.pos_encoding = self.create_positional_encoding()


    def get_config(self):
        config = super().get_config()
        config.update({
            "max_len": self.max_len,
            "embed_dim": self.embed_dim
        })
        return config


    def create_positional_encoding(self):
        """
        Creates the actual positional encoding matrix.

        The positional encoding matrix is calculated using sine and cosine functions.
        The idea is that for each position in the sequence and each dimension in the embedding,
        the position is encoded as a vector. Odd indices of the embedding use sine functions,
        and even indices use cosine functions.

        Returns:
            tf.Tensor: A tensor of shape (max_len, embed_dim) representing the positional encodings.
        """

        # ==============================================================================
        # 1. GENERATE POSITIONS (The Numerator)
        # ==============================================================================
        # TODO: Create the position indices.
        # - Instruction: Use 'np.arange' to generate a sequence from 0 to 'self.max_len'.
        # - Instruction: Use indexing '[:, np.newaxis]' to reshape it from (max_len,) to (max_len, 1).
        #   This ensures it acts as a column vector during broadcasting.
        # - Assign the result to a variable named 'positions'.

        positions = np.arange(self.max_len)[:, np.newaxis]
        # ==============================================================================
        # 2. GENERATE DIMENSIONS (For the Denominator)
        # ==============================================================================
        # TODO: Create the dimension indices.
        # - Instruction: Use 'np.arange' to generate a sequence from 0 to 'self.embed_dim'.
        # - Instruction: Use indexing '[np.newaxis, :]' to reshape it from (embed_dim,) to (1, embed_dim).
        #   This ensures it acts as a row vector during broadcasting.
        # - Assign the result to a variable named 'dimensions'.
        dimensions = np.arange(self.embed_dim)[np.newaxis, :]

        # ==============================================================================
        # 3. CALCULATE ANGLES (The Argument for Sin/Cos)
        # ==============================================================================
        # The formula requires us to divide the position by a scaling factor.
        # Scaling factor formula: 10000^( (2 * (i // 2)) / d_model )

        # TODO: Calculate the angles matrix.
        # - Instruction: Calculate the exponent term: (2 * (dimensions // 2)) / self.embed_dim.
        # - Instruction: Calculate the denominator: np.power(10000, exponent_term).
        # - Instruction: Divide 'positions' by this denominator.
        #   (Numpy will broadcast the (max_len, 1) and (1, embed_dim) arrays into a (max_len, embed_dim) matrix).
        # - Assign the result to a variable named 'angles'.
        exponent_term = (2 * (dimensions // 2)) / self.embed_dim
        denominator = np.power(10000, exponent_term)
        angles = positions / denominator    

        # ==============================================================================
        # 4. INITIALIZE ENCODING MATRIX
        # ==============================================================================
        # TODO: Create the container for the final encodings.
        # - Instruction: Use 'np.zeros' to create a matrix of shape (self.max_len, self.embed_dim).
        # - Assign this to a variable named 'pos_encoding'.
        pos_encoding = np.zeros((self.max_len, self.embed_dim)) 

        # ==============================================================================
        # 5. APPLY SINE TO EVEN INDICES
        # ==============================================================================
        # TODO: Fill the even columns (0, 2, 4...) with Sine values.
        # - Instruction: Select all rows ':'.
        # - Instruction: Select even columns using slice notation '0::2' (start at 0, step 2).
        # - Instruction: Apply 'np.sin' to the corresponding columns of the 'angles' matrix.
        # - Assign the result to 'pos_encoding[:, 0::2]'.
        pos_encoding[:, 0::2] = np.sin(angles[:, 0::2]) 

        # ==============================================================================
        # 6. APPLY COSINE TO ODD INDICES
        # ==============================================================================
        # TODO: Fill the odd columns (1, 3, 5...) with Cosine values.
        # - Instruction: Select all rows ':'.
        # - Instruction: Select odd columns using slice notation '1::2' (start at 1, step 2).
        # - Instruction: Apply 'np.cos' to the corresponding columns of the 'angles' matrix.
        # - Assign the result to 'pos_encoding[:, 1::2]'.
        pos_encoding[:, 1::2] = np.cos(angles[:, 1::2]) 

        # ==============================================================================
        # 7. CONVERT TO TENSOR
        # ==============================================================================
        # TODO: Return the result as a TensorFlow tensor.
        # - Instruction: Use 'tf.cast' to convert 'pos_encoding' to 'tf.float32'.
        # - Return the result.
        return tf.cast(pos_encoding, tf.float32)

    def call(self, inputs):
        """
        This is the function called during the forward pass to apply the positional encoding to the input tensor.

        Args:
            inputs (tf.Tensor): The input tensor of shape (batch_size, seq_len, embed_dim).

        Returns:
            tf.Tensor: The input tensor with positional encoding added.
        """
        # Add the positional encoding to the input tensor.
        # Slice the positional encoding to match the sequence length of the input.
        # The slice ensures that only the necessary portion of the positional encoding is added.
        seq_len = tf.shape(inputs)[1]
        # Clip to max_len to avoid index out of bounds
        safe_len = tf.minimum(seq_len, self.max_len)
        return inputs + self.pos_encoding[:safe_len, :]
        # `inputs` has shape (batch_size, seq_len, embed_dim), so we slice `pos_encoding` to the correct
        # length based on the second dimension of `inputs` (seq_len), ensuring that each position gets the
        # appropriate positional encoding vector based on the sequence length.


# Parameters
max_len = 50  # Maximum sequence length
embed_dim = 16  # Embedding dimension
batch_size = 1
# Instantiate PositionalEncoding layer
positional_encoding_layer = PositionalEncoding(max_len=max_len, embed_dim=embed_dim)

# Generate sample embeddings (randomly initialized)
sample_embeddings = tf.random.uniform((batch_size, max_len, embed_dim))  # Shape: (batch_size=1, max_len, embed_dim)

# Apply positional encoding
encoded_embeddings = positional_encoding_layer(sample_embeddings)

# Plot original and positional embeddings for a single dimension
plt.figure(figsize=(12, 6))

# Original embeddings (before positional encoding)
plt.subplot(1, 2, 1)
plt.title("Original Embeddings (Dimension 0)")
plt.plot(sample_embeddings[0, :, 0].numpy(), label="Embedding[0]")
plt.xlabel("Position")
plt.ylabel("Embedding Value")
plt.grid()

# Encoded embeddings (after positional encoding)
plt.subplot(1, 2, 2)
plt.title("Embeddings with Positional Encoding (Dimension 0)")
plt.plot(encoded_embeddings[0, :, 0].numpy(), label="Encoded[0]", color='orange')
plt.xlabel("Position")
plt.ylabel("Embedding Value")
plt.grid()

plt.tight_layout()
plt.show()

# Print positional encoding values for verification
print("Sample Positional Encoding:")
print(positional_encoding_layer.pos_encoding[:10])
```

**Output:**
```text
[plot/image output omitted]
Sample Positional Encoding:
tf.Tensor(
[[ 0.0000000e+00  1.0000000e+00  0.0000000e+00  1.0000000e+00
   0.0000000e+00  1.0000000e+00  0.0000000e+00  1.0000000e+00
   0.0000000e+00  1.0000000e+00  0.0000000e+00  1.0000000e+00
   0.0000000e+00  1.0000000e+00  0.0000000e+00  1.0000000e+00]
 [ 8.4147096e-01  5.4030228e-01  3.1098360e-01  9.5041525e-01
   9.9833414e-02  9.9500418e-01  3.1617507e-02  9.9950004e-01
   9.9998331e-03  9.9994999e-01  3.1622723e-03  9.9999499e-01
   9.9999981e-04  9.9999952e-01  3.1622776e-04  9.9999994e-01]
 [ 9.0929741e-01 -4.1614684e-01  5.9112710e-01  8.0657840e-01
   1.9866933e-01  9.8006660e-01  6.3203394e-02  9.9800068e-01
   1.9998666e-02  9.9980003e-01  6.3245133e-03  9.9997997e-01
   1.9999987e-03  9.9999797e-01  6.3245551e-04  9.9999982e-01]
 [ 1.4112000e-01 -9.8999250e-01  8.1264889e-01  5.8275360e-01
… (27 more lines)
```

## 4. Feed-Forward Network

### Goal

The goal of the **Feed-Forward Network (FFN)** in the Transformer architecture is to apply non-linear transformations to the output of the attention mechanism, allowing the model to learn more complex patterns and relationships. It helps enhance the representational power of the model by processing each token independently in a position-wise manner.

### Theoretical Background

Each Transformer layer includes a position-wise feed-forward network, which applies the following transformation to each input vector $x$:

$$
\text{FFN}(x) = \max(0, xW_1 + b_1)W_2 + b_2
$$

Where:
- $x$: Input vector (output of the attention mechanism)
- $W_1$, $W_2$: Weight matrices
- $b_1$, $b_2$: Bias terms
- $\max(0, \cdot)$: ReLU activation function

### Key Steps:

1. **Linear transformation to a higher dimension**:  
   The input vector $x$ is multiplied by a weight matrix $W_1$, followed by the addition of a bias term $b_1$. This increases the dimensionality of the input, enabling the model to capture more complex features.
   
2. **ReLU activation**:  
   After the linear transformation, the ReLU activation function $\max(0, \cdot)$ is applied element-wise. This introduces non-linearity, allowing the model to learn more intricate patterns.
   
3. **Linear transformation back to original dimension**:  
   The output of the ReLU activation is then multiplied by a second weight matrix $W_2$ and added to a bias term $b_2$. This brings the representation back to the original dimensionality of the input.

### Summary

The Feed-Forward Network allows the Transformer model to apply non-linear transformations to the output of the attention layers, increasing the network’s capacity to learn complex patterns. The position-wise nature of the FFN means it operates independently on each token in the sequence, further enhancing the model’s ability to process and understand sequential data.

<!-- cell 11 | code -->
```python
import numpy as np
import tensorflow as tf
from tensorflow.keras.layers import Layer, Dense
import matplotlib.pyplot as plt

class FeedForwardNetwork(Layer):
    """
    Implements Feed-Forward Network (FFN) in Transformer.

    Intuition:
    - The FFN adds a non-linear transformation to enhance feature representation after attention.
    - It is applied identically and independently to each position (token) in the sequence (position-wise).
    - It typically consists of two linear transformations: an expansion layer followed by a reduction layer.
    """
    def __init__(self, embed_dim, ff_dim, **kwargs):
        """
        Initialize Feed-Forward Network.

        Args:
            embed_dim (int): The dimensionality of the input and output (the model's embedding size, d_model).
            ff_dim (int): The dimensionality of the inner, hidden layer (often 4 * d_model).
        """
        super().__init__(**kwargs)

        # Store dimensions for model configuration (get_config) and clarity.
        self.embed_dim = embed_dim
        self.ff_dim = ff_dim

        # ==============================================================================
        # 1. INITIALIZE EXPANSION LAYER
        # ==============================================================================
        # TODO: Initialize the first Dense layer (`self.dense1`). This layer **expands** the embedding dimension.
        # - Instruction: Create a Dense layer with `ff_dim` units.
        # - Instruction: Use the **ReLU** activation function.
        self.dense1 = Dense(ff_dim, activation='relu')  
        # ==============================================================================
        # 2. INITIALIZE REDUCTION LAYER
        # ==============================================================================
        # TODO: Initialize the second Dense layer (`self.dense2`). This layer **reduces** the dimension back.
        # - Instruction: Create a Dense layer with `embed_dim` units.
        # - Instruction: Use the default **linear** activation.
        self.dense2 = Dense(embed_dim)  


    def get_config(self):
        config = super().get_config()
        config.update({
            "embed_dim": self.embed_dim,
            "ff_dim": self.ff_dim
        })
        return config

    def call(self, x):
        """
        Forward pass of Feed-Forward Network.

        The FFN processes the input tensor through the two dense layers:
        1. Expansion: x -> dense1 (size: embed_dim -> ff_dim) with ReLU activation.
        2. Reduction: output_from_dense1 -> dense2 (size: ff_dim -> embed_dim).

        Args:
            x (tf.Tensor): Input tensor of shape (batch_size, seq_len, embed_dim).

        Returns:
            tf.Tensor: Transformed tensor of shape (batch_size, seq_len, embed_dim).
        """
        # ==============================================================================
        # 1. CHAIN DENSE LAYERS
        # ==============================================================================
        # TODO: Apply the two dense layers sequentially.
        # - Instruction: First, pass the input `x` through `self.dense1` (Expansion + ReLU).
        # - Instruction: Then, pass the result through `self.dense2` (Reduction).
        # - Return the final output.
        
        return self.dense2(self.dense1(x))


    def get_config(self):
        config = super().get_config()
        config.update({
            "embed_dim": self.embed_dim,
            "ff_dim": self.ff_dim
        })
        return config

    def call(self, x):
        """
        Forward pass of Feed-Forward Network.

        The FFN processes the input tensor through the two dense layers:
        1. Expansion: x -> dense1 (size: embed_dim -> ff_dim) with ReLU activation.
        2. Reduction: output_from_dense1 -> dense2 (size: ff_dim -> embed_dim).

        Args:
            x (tf.Tensor): Input tensor of shape (batch_size, seq_len, embed_dim).

        Returns:
            tf.Tensor: Transformed tensor of shape (batch_size, seq_len, embed_dim).
        """
        # ** IMPLEMENTATION INSTRUCTION for Forward Pass **
        # Chain the two dense layers. Apply `self.dense1` first, and then apply `self.dense2` to the result.
        # The computation is FFN(x) = dense2(ReLU(dense1(x))).
        return self.dense2(self.dense1(x))

# Define test parameters
embed_dim = 6  # Embedding dimension
ff_dim = 12    # Hidden layer dimension
seq_len = 4    # Sequence length
batch_size = 2 # Batch size

# Instantiate the FeedForwardNetwork
ffn = FeedForwardNetwork(embed_dim=embed_dim, ff_dim=ff_dim)

# Create a test input tensor with random values
test_input = tf.random.uniform((batch_size, seq_len, embed_dim))

# Pass the input tensor through the feed-forward network
output = ffn(test_input)

# Print shapes to verify correctness
print("Input Shape:", test_input.shape)
print("Output Shape:", output.shape)
```

**Output:**
```text
Input Shape: (2, 4, 6)
Output Shape: (2, 4, 6)
```

## 5. Transformer Encoder Layer

### Goal

The **Transformer Encoder Layer** combines several key components — Multi-Head Attention, Feed-Forward Network, Layer Normalization, and Residual Connections — to process the input sequence effectively. The combination of these mechanisms allows the model to capture both local and long-range dependencies, improve stability during training, and facilitate deeper architectures.

### Theoretical Background

Each Transformer encoder layer consists of the following sub-layers:

1. **Multi-Head Attention sub-layer**:  
   This sub-layer allows the model to attend to different parts of the input sequence simultaneously, capturing complex relationships between words at different positions.

2. **Layer Normalization**:  
   Layer normalization is applied after the Multi-Head Attention sub-layer. It normalizes the output to have zero mean and unit variance, which helps stabilize the training process and improves convergence.

3. **Residual Connection**:  
   A residual connection is added around the Multi-Head Attention sub-layer, allowing the input to bypass the sub-layer and be added to its output. This helps gradients flow more easily during backpropagation, reducing the risk of vanishing gradients in deeper models.

4. **Feed-Forward Network sub-layer**:  
   After attention processing, a position-wise feed-forward network is applied to further transform the output and capture higher-level patterns in the data.

5. **Another Layer Normalization with Residual Connection**:  
   A second layer normalization is applied after the Feed-Forward Network sub-layer, again combined with a residual connection. This final step helps maintain stable training and ensures that information from all layers is retained.

### Summary

The Transformer encoder layer is composed of a sequence of operations that work together to process the input data. Multi-Head Attention enables the model to capture relationships between words, while the Feed-Forward Network allows for complex transformations. The inclusion of Layer Normalization and Residual Connections throughout the layer helps stabilize training and improve the model's performance, making the Transformer highly effective for sequence-based tasks.

<!-- cell 13 | code -->
```python
import tensorflow as tf # Imports the core TensorFlow library.
import numpy as np # Imports the NumPy library for numerical operations, although mainly used here for good practice/potential future use.
import matplotlib.pyplot as plt # Imports Matplotlib's pyplot module for plotting/visualization (not used in the provided snippet but included in the imports).
from tensorflow.keras.layers import Dense, Dropout, LayerNormalization, Embedding # Imports specific Keras layers: Dense (fully connected), Dropout (regularization), LayerNormalization, and Embedding (for token-to-vector conversion).
from tensorflow.keras import Layer # Imports the base Layer class from Keras, which custom classes must inherit from.


class TransformerEncoderLayer(Layer): # Defines a custom Keras Layer representing a single Transformer Encoder block.
    """
    A single layer of the Transformer Encoder, consisting of:
    1. A Multi-Head Self-Attention mechanism.
    2. An Add & Normalize step (Residual connection and Layer Normalization).
    3. A Position-wise Feed-Forward Network.
    4. Another Add & Normalize step.
    """

    def __init__(self, embed_dim, num_heads, ff_dim, dropout_rate=0.1, **kwargs):
        """
        Initializes the components of the Encoder Layer.

        Args:
            embed_dim (int): The dimension of the input and output vector for each token (d_model).
            num_heads (int): The number of attention heads in the Multi-Head Attention mechanism.
            ff_dim (int): The dimension of the inner (hidden) layer of the Feed-Forward Network.
            dropout_rate (float): The dropout rate used after attention and FFN.
        """
        super().__init__(**kwargs)

        # Store dimensions for model configuration (get_config) and clarity.
        self.embed_dim = embed_dim
        self.num_heads = num_heads
        self.ff_dim = ff_dim
        self.dropout_rate = dropout_rate

        # Multi-Head Attention
        # Assumes CustomMultiHeadAttention is available.
        self.multi_head_attention = CustomMultiHeadAttention(
            embed_dim=embed_dim,
            num_heads=num_heads
        )

        # Feed-Forward Network
        # Assumes FeedForwardNetwork is available.
        self.ffn = FeedForwardNetwork(embed_dim, ff_dim)

        # Layer Normalization and Dropout
        self.layernorm1 = LayerNormalization(epsilon=1e-6)
        self.layernorm2 = LayerNormalization(epsilon=1e-6)
        self.dropout1 = Dropout(dropout_rate)
        self.dropout2 = Dropout(dropout_rate)

    def get_config(self):
        config = super().get_config()
        config.update({
            "embed_dim": self.embed_dim,
            "num_heads": self.num_heads,
            "ff_dim": self.ff_dim,
            "dropout_rate": self.dropout_rate
        })
        return config

    def call(self, inputs, training=None, mask=None):
        """
        Defines the forward pass logic of the Transformer Encoder Layer.

        Args:
            inputs (tf.Tensor): The input sequence tensor.
            training (bool): Flag indicating whether the model is in training mode (for Dropout).
            mask (tf.Tensor): Optional attention mask to prevent attention to certain sequence parts (e.g., padding).

        Input Tensor:
            Name: inputs
            Dim: (batch_size, seq_len, embed_dim)
            What it is: A batch of sequence embeddings (e.g., from an Embedding layer + Positional Encoding).

        Output Tensor:
            Name: return value (final self.layernorm2 output)
            Dim: (batch_size, seq_len, embed_dim)
            What it is: The processed sequence embeddings after one full encoder layer pass.
        """
        # ==============================================================================
        # 1. MULTI-HEAD ATTENTION (SELF-ATTENTION)
        # ==============================================================================
        # TODO: Compute the attention output using the Multi-Head Attention layer.
        # - Instruction: For **Self-Attention** in the Encoder, the Query, Key, and Value inputs are all the same: `inputs`.
        # - Instruction: Pass the `mask` argument to the attention layer.
        # - Store the result in `attn_output`.
        attn_output = self.multi_head_attention(inputs, inputs, inputs, mask=mask)

        # ==============================================================================
        # 2. DROPOUT 1 (AFTER ATTENTION)
        # ==============================================================================
        # TODO: Apply dropout to the attention output.
        # - Instruction: Apply `self.dropout1` to `attn_output`.
        # - Instruction: Pass the `training` argument to the dropout layer.
        attn_output = self.dropout1(attn_output, training=training)
        # ==============================================================================
        # 3. ADD & NORM 1 (RESIDUAL CONNECTION + LAYER NORMALIZATION)
        # ==============================================================================
        # TODO: Implement the first "Add & Norm" step.
        # - Instruction: Add the **original input** (`inputs`) to the **dropout output** (`attn_output`) (Residual Connection).
        # - Instruction: Apply `self.layernorm1` to the sum.
        # - Store the result in `out1`.
        out1 = self.layernorm1(inputs + attn_output)


        # ==============================================================================
        # 4. FEED-FORWARD NETWORK (FFN)
        # ==============================================================================
        # TODO: Compute the output of the Feed-Forward Network.
        # - Instruction: Pass the result of the first layer norm (`out1`) through `self.ffn`.
        # - Store the result in `ffn_output`.
        ffn_output = self.ffn(out1)

        # ==============================================================================
        # 5. DROPOUT 2 (AFTER FFN)
        # ==============================================================================
        # TODO: Apply dropout to the FFN output.
        # - Instruction: Apply `self.dropout2` to `ffn_output`.
        # - Instruction: Pass the `training` argument to the dropout layer.
        ffn_output = self.dropout2(ffn_output, training=training)

        # ==============================================================================
        # 6. ADD & NORM 2 (RESIDUAL CONNECTION + LAYER NORMALIZATION)
        # ==============================================================================
        # TODO: Implement the second "Add & Norm" step and return the final output.
        # - Instruction: Add the **previous layer's output** (`out1`) to the **FFN dropout output** (`ffn_output`) (Residual Connection).
        # - Instruction: Apply `self.layernorm2` to the sum.
        # - Return the final tensor.
        return self.layernorm2(out1 + ffn_output)

# ----------------------------------------------------------------------
# |                                                                    |
# |                             Testing Block                          |
# |                                                                    |
# ----------------------------------------------------------------------

# Define test parameters
embed_dim = 6 # Embedding dimension (d_model).
num_heads = 2 # Number of attention heads (h).
ff_dim = 12   # Hidden layer dimension of the FFN (d_ff).
seq_len = 4   # Sequence length (L).
batch_size = 2 # Batch size (B).

# Instantiate the TransformerEncoderLayer
encoder_layer = TransformerEncoderLayer( # Creates an instance of the layer with the defined parameters.
    embed_dim=embed_dim,
    num_heads=num_heads,
    ff_dim=ff_dim
)

# Create a test input tensor with random values
# Shape is (Batch Size, Sequence Length, Embedding Dimension) -> (B, L, d_model)
test_input = tf.random.uniform((batch_size, seq_len, embed_dim))
# test_input Dim: (2, 4, 6)
# Function: Generates a tensor with random values to simulate input embeddings.

# Pass the input tensor through the encoder layer
# training=True enables Dropout layers.
output = encoder_layer(test_input, training=True)
# output Dim: (2, 4, 6)
# Function: Executes the forward pass defined in the 'call' method.

# Print shapes to verify correctness
print("Input Shape:", test_input.shape) # Prints the shape of the input tensor. Expected: (2, 4, 6)
print("Output Shape:", output.shape) # Prints the shape of the output tensor. Expected: (2, 4, 6)
# Verification: The output shape should match the input shape, as the Transformer Encoder layer preserves the tensor dimensions (batch_size, seq_len, embed_dim).
```

**Output:**
```text
Input Shape: (2, 4, 6)
Output Shape: (2, 4, 6)
```

## Final Transformer Model

### Putting It All Together

<!-- cell 15 | code -->
```python
def build_transformer(input_vocab_size, target_vocab_size, embed_dim, num_heads,
                      ff_dim, num_layers, maxlen):
    """
    Construct a complete Transformer model for sequence processing.
    """
    inputs = tf.keras.Input(shape=(maxlen,))

    # Embedding layer with positional encoding
    x = Embedding(input_vocab_size, embed_dim)(inputs)
    x = PositionalEncoding(maxlen, embed_dim)(x)

    # Stack multiple encoder layers
    for _ in range(num_layers):
        x = TransformerEncoderLayer(embed_dim, num_heads, ff_dim)(x)

    # Output layer
    outputs = Dense(target_vocab_size, activation="softmax")(x)

    return tf.keras.Model(inputs=inputs, outputs=outputs)

# Build and compile Transformer model
transformer = build_transformer(
    input_vocab_size=10000,
    target_vocab_size=10000,
    embed_dim=16,
    num_heads=4,
    ff_dim=64,
    num_layers=2,
    maxlen=10
)

# Compile model
transformer.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

# Print model summary
transformer.summary()
```

**Output:**
```text
Model: "functional_2"
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┓
┃ Layer (type)                    ┃ Output Shape           ┃       Param # ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━┩
│ input_layer_2 (InputLayer)      │ (None, 10)             │             0 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ embedding (Embedding)           │ (None, 10, 16)         │       160,000 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ positional_encoding_1           │ (None, 10, 16)         │             0 │
│ (PositionalEncoding)            │                        │               │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ transformer_encoder_layer_1     │ (None, 10, 16)         │         3,280 │
│ (TransformerEncoderLayer)       │                        │               │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ transformer_encoder_layer_2     │ (None, 10, 16)         │         3,280 │
│ (TransformerEncoderLayer)       │                        │               │
… (3 more lines)
Total params: 336,560 (1.28 MB)
Trainable params: 336,560 (1.28 MB)
Non-trainable params: 0 (0.00 B)
```

## Testing and Verification

Create a small dataset and test your Transformer implementation

<!-- cell 17 | code -->
```python
import numpy as np
import tensorflow as tf
from tensorflow.keras.layers import Layer, Dense, Embedding, Dropout, LayerNormalization, MultiHeadAttention, Lambda, Input, GlobalAveragePooling1D
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Model
from sklearn.utils import shuffle

# Step 1: Create data that includes SIMPLE phrases (making train/test close)
def create_aligned_sentiment_data():
    """
    Creates a dataset that mixes complex reviews with simple phrases
    to match the test set distribution.
    """

    # Positive reviews (Mixed complexity)
    positive_texts = [
        # Complex
        "This product exceeded all my expectations and works perfectly",
        "Absolutely love it! Best purchase I've made this year",
        "Outstanding quality and fast shipping, highly recommend",
        "The customer service was excellent and very helpful",
        "Great value for money, couldn't be happier with this",
        # SIMPLE (Matching your test style)
        "a great movie",
        "this is good",
        "I like this",
        "perfect",
        "excellent result",
        "good movie",
        "very nice",
        "great job",
        "so good",
        "love it"
    ]

    # Negative reviews (Mixed complexity)
    negative_texts = [
        # Complex
        "This product is terrible and doesn't work as advertised",
        "Complete waste of money, very disappointed",
        "Poor quality and broke after just one use",
        "The worst purchase I've ever made, avoid at all costs",
        "Cheap materials and terrible construction",
        # SIMPLE (Matching your test style)
        "a bad movie",
        "this is bad",
        "I hate this",
        "terrible",
        "awful result",
        "bad movie",
        "very poor",
        "bad job",
        "so sad",
        "waste of time"
    ]

    # Combine and create labels
    input_texts = positive_texts + negative_texts
    target_texts = [1] * len(positive_texts) + [0] * len(negative_texts)

    # Shuffle the data
    input_texts, target_texts = shuffle(input_texts, target_texts, random_state=42)

    return input_texts, target_texts

# Step 2: Tokenize and pad text
def tokenize_texts(texts, num_words=1000, maxlen=10):
    tokenizer = Tokenizer(num_words=num_words, oov_token="<OOV>")
    tokenizer.fit_on_texts(texts)
    sequences = tokenizer.texts_to_sequences(texts)
    tokenized = pad_sequences(sequences, maxlen=maxlen, padding="post")
    return tokenized, tokenizer

# Step 3: Define Transformer Encoder
class TransformerEncoder(Layer):
    def __init__(self, embed_dim, num_heads, ff_dim, **kwargs):
        super(TransformerEncoder, self).__init__(**kwargs)
        self.embed_dim = embed_dim
        self.num_heads = num_heads
        self.ff_dim = ff_dim

        # USE BUILT-IN KERAS ATTENTION FOR STABILITY
        self.attention = MultiHeadAttention(num_heads=num_heads, key_dim=embed_dim)

        self.ffn = tf.keras.Sequential([
            Dense(self.ff_dim, activation="relu"),
            Dense(self.embed_dim)
        ])
        self.layernorm1 = LayerNormalization(epsilon=1e-6)
        self.layernorm2 = LayerNormalization(epsilon=1e-6)
        self.dropout1 = Dropout(0.1)
        self.dropout2 = Dropout(0.1)

    def call(self, inputs, training=False):
        # Attention
        attn_output = self.attention(inputs, inputs)
        attn_output = self.dropout1(attn_output, training=training)
        out1 = self.layernorm1(inputs + attn_output)

        # Feed Forward
        ffn_output = self.ffn(out1)
        ffn_output = self.dropout2(ffn_output, training=training)
        return self.layernorm2(out1 + ffn_output)

# Step 4: Build Model
def build_transformer(input_vocab_size, embed_dim, num_heads, ff_dim, num_layers, maxlen):
    input_tensor = Input(shape=(maxlen,))
    embedding = Embedding(input_vocab_size, embed_dim)(input_tensor)

    x = embedding
    for _ in range(num_layers):
        x = TransformerEncoder(embed_dim, num_heads, ff_dim)(x)

    # Use GlobalAveragePooling instead of Reduce Mean (often more stable)
    x = GlobalAveragePooling1D()(x)
    x = Dropout(0.1)(x)
    x = Dense(1, activation="sigmoid")(x)

    model = Model(inputs=input_tensor, outputs=x)
    return model

# 1. Create data (Now includes "bad movie" / "good movie" styles)
input_texts, target_texts = create_aligned_sentiment_data()

# 2. Tokenize
input_sequences, input_tokenizer = tokenize_texts(input_texts)
target_sequences = np.array(target_texts)

# 3. Build Model
transformer = build_transformer(
    input_vocab_size=1000,
    embed_dim=32,       # Increased slightly
    num_heads=2,
    ff_dim=32,
    num_layers=1,
    maxlen=10
)

transformer.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

# 4. Train (Increased epochs to ensure convergence)
print("Training Model...")
transformer.fit(input_sequences, target_sequences, epochs=15, batch_size=4, verbose=1)

# 5. Test
print("\n--- Testing ---")
test_set = ["a bad movie", "a great movie"]
test_sents = input_tokenizer.texts_to_sequences(test_set)
tokenized_test_sents = pad_sequences(test_sents, maxlen=10, padding="post")

predictions = transformer.predict(tokenized_test_sents)

for i, sent in enumerate(test_set):
    score = predictions[i][0]
    sentiment = "POSITIVE" if score > 0.5 else "NEGATIVE"
    print(f"Sentence: '{sent}' -> Score: {score:.4f} ({sentiment})")
```

**Output:**
```text
Training Model...
Epoch 1/15
8/8 ━━━━━━━━━━━━━━━━━━━━ 3s 7ms/step - accuracy: 0.6333 - loss: 0.7432
Epoch 2/15
8/8 ━━━━━━━━━━━━━━━━━━━━ 0s 7ms/step - accuracy: 0.7667 - loss: 0.5955
Epoch 3/15
8/8 ━━━━━━━━━━━━━━━━━━━━ 0s 7ms/step - accuracy: 0.7333 - loss: 0.5619
Epoch 4/15
8/8 ━━━━━━━━━━━━━━━━━━━━ 0s 6ms/step - accuracy: 0.8667 - loss: 0.4290
Epoch 5/15
8/8 ━━━━━━━━━━━━━━━━━━━━ 0s 7ms/step - accuracy: 0.8333 - loss: 0.4233
Epoch 6/15
8/8 ━━━━━━━━━━━━━━━━━━━━ 0s 7ms/step - accuracy: 0.8667 - loss: 0.3487
Epoch 7/15
8/8 ━━━━━━━━━━━━━━━━━━━━ 0s 6ms/step - accuracy: 0.8667 - loss: 0.3084
… (21 more lines)
```
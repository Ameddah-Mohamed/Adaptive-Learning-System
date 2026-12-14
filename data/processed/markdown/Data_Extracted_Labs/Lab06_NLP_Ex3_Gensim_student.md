---
Lab: 06
Title: Exercise 3: Working with Gensim for Word2Vec Models and Embeddings
Notebook: 06/Lab6_NLP_Ex3_Gensim.ipynb
Source_Type: Lab
Version: student
Visibility: student_safe
Student_Source: 06/Lab6_NLP_Ex3_Gensim.ipynb
---

# Lab 06: Exercise 3: Working with Gensim for Word2Vec Models and Embeddings

# Exercise 3: Working with Gensim for Word2Vec Models and Embeddings

## Introduction to Gensim and Word2Vec

Gensim is a powerful library for natural language processing (NLP) and machine learning that focuses on topic modeling, document similarity, and vector space modeling. It is widely used to learn, manipulate, and perform various operations with word embeddings. Word embeddings are dense vector representations of words, where semantically similar words are closer to each other in vector space.

In this exercise, you'll train a **Skip-gram** Word2Vec model using Gensim on a large text corpus, visualize the learned embeddings, and explore some advanced features like similarity queries and loading pretrained embeddings.

## Task 1: Training a Skip-gram Word2Vec Model

Use the provided code to train a Word2Vec model on a large text corpus. The model will be trained using the Skip-gram approach, and the key parameters include:
- `vector_size`: The dimensionality of the word vectors (default: 100).
- `window`: The maximum distance between the current and predicted word within a sentence (default: 5).
- `sg`: Skip-gram model (set to 1).
- `epochs`: The number of training iterations (default: 5).
- `batch_words`: Number of words to process per batch (default: 10,000).

Once trained, the model will be saved as `skipgram_word2vec.model`. The exercise will involve inspecting the vocabulary, using the embeddings for word similarity tasks, and exploring other capabilities.

### Steps:
1. **Train the Skip-gram Word2Vec model** using the `train_skipgram_on_large_corpus()` function provided.
2. **Print the vocabulary** of the trained model.
3. **Learn word vectors**: Find the vector representation of specific words.
4. **Query most similar words**: Use the model to find the most similar words to a given word.
5. **Find most similar sentences**: Compare sentences by finding the most similar ones in terms of word vectors.

## Task 2: Visualizing Word Embeddings in 3D using TensorBoard

Once you've trained your Word2Vec model, visualize the learned word vectors in 3D using **TensorBoard**. The goal is to reduce the dimensionality of the word embeddings to 3D (using techniques like PCA) and plot them on a TensorBoard graph to inspect how the words cluster based on their semantic similarity.

### Steps:
1. Reduce the word embeddings to 3D using PCA.
2. Log the embeddings to TensorBoard.
3. Launch TensorBoard to inspect the word embeddings in 3D space.

## Task 3: Loading Pretrained Word Embeddings from Facebook

Gensim allows you to load pretrained word embeddings. In this task, you'll load the **FastText embeddings** pretrained by Facebook for both English and Arabic. These embeddings have been trained on a large corpus of text and can be used to perform word similarity, analogy tasks, and more. Gensim provides easy access to these pretrained embeddings.

### Steps:
1. Download the pretrained FastText word embeddings from Facebook (english and Arabic 300 size vectors).
Link: https://fasttext.cc/docs/en/crawl-vectors.html
2. Load the embeddings using Gensim’s `KeyedVectors` class.
3. Query the pretrained embeddings for the most similar words to a given word.

<!-- cell 1 | code -->
```python
# Install necessary libraries if not already installed
!pip install gensim -q
```

<!-- cell 2 | code -->
```python
from gensim.models import Word2Vec
from gensim.utils import simple_preprocess
import multiprocessing

def train_skipgram_on_large_corpus(corpus_path, vector_size=100, window=5, sg=1, epochs=5, batch_words=10000):
    """
    Trains a skip-gram Word2Vec model on a large text corpus using Gensim, optimized for GPU if available.

    Args:
        corpus_path (str): Path to the text corpus file (e.g., a .txt file with large text data).
        vector_size (int): Dimensionality of the word vectors (default: 100).
        window (int): Maximum distance between the current and predicted word within a sentence (default: 5).
        sg (int): Defines the training algorithm. 1 for skip-gram; 0 for CBOW (default: 1, skip-gram).
        epochs (int): Number of training iterations over the entire corpus (default: 5).
        batch_words (int): Number of words to process per batch (default: 10,000).

    Returns:
        model (gensim.models.Word2Vec): Trained Word2Vec model containing word embeddings.
    """
    import os
    from gensim.models.word2vec import LineSentence

    # Ensure the corpus file exists
    # ... your code here

    # Load the corpus using LineSentence for memory efficiency
    # LineSentence processes one line of text at a time, which is ideal for large corpora
    # ... your code here

    # Configure the Word2Vec model
    # ... your code here

    # Save the model for later use
    # ... your code here

# Example usage:
# ... your code here
```

<!-- cell 3 | code -->
```python
# Load the saved Word2Vec model
# ... your code here
```

<!-- cell 4 | code -->
```python
# Print the vocabulary of the trained model.
# ... your code here
```

<!-- cell 5 | code -->
```python
from sklearn.decomposition import PCA
import numpy as np  
import tensorflow as tf
import os
from tensorboard.plugins import projector

def visualize_word_embeddings_in_3d(model, max_words=10000):
    """
    Visualizes word embeddings in 3D using TensorBoard.

    Args:
        model (gensim.models.Word2Vec): Trained Word2Vec model containing word embeddings.
        max_words (int): Maximum number of words to visualize (default: 10000)
    """
    # Extract word vectors and corresponding words (limit to max_words for performance)
    # ... your code here

    # Reduce dimensionality to 3D using PCA
    # ... your code here

    # Set up TensorBoard log directory
    # ... your code here

    # Save the embeddings as a checkpoint
    # ... your code here
    
    # Create embeddings variable
    # ... your code here
    
    # Create a checkpoint
    # ... your code here

    # Save metadata (word labels)
    # ... your code here

    # Configure the projector
    # ... your code here
    
    # Save the projector config
    # ... your code here

# Usage
# ... your code here
```

<!-- cell 6 | code -->
```python
# ... your code here

# For each query word, find the 3 closest words in the corpus and print them along with their similarity scores.
# ... your code here
```

<!-- cell 7 | code -->
```python
import numpy as np
from gensim.utils import simple_preprocess
from gensim.models import Word2Vec

def get_sentence_vector(model, sentence):
    """
    Compute the average vector representation of a sentence.
    
    Args:
        model: Trained Word2Vec model
        sentence: String sentence to convert to vector
        
    Returns:
        numpy array: Average vector of words in the sentence, or None if no words found
    """
    # ... your code here
    # Get vectors for words that exist in vocabulary
    # ... your code here
    
    # Return the average of all word vectors
    # ... your code here

def find_most_similar_sentences(model, query, corpus, topn=3):
    """
    Find the most similar sentences in a corpus to a query sentence.
    
    Args:
        model: Trained Word2Vec model
        query: Query sentence (string)
        corpus: List of corpus sentences (list of strings)
        topn: Number of top similar sentences to return
        
    Returns:
        List of tuples (sentence, similarity_score)
    """
    # Get query vector
    # ... your code here
    
    # Compute similarity with each corpus sentence
    # ... your code here
            # Compute cosine similarity
            # ... your code here
    
    # Sort by similarity (descending) and return top N
    # ... your code here

# Load your model
# ... your code here

# Define queries and corpus
# ... your code here

# Find similar sentences for each query
# ... your code here
```

<!-- cell 8 | code -->
```python
"""
FastText Pretrained Embeddings Loader
Downloads and loads pretrained word vectors from Facebook's FastText
"""

import os
import gzip
import shutil
import requests
from tqdm import tqdm
from gensim.models import KeyedVectors

def download_file(url, filename):
    """
    Download a file with progress bar.
    
    Args:
        url: URL to download from
        filename: Local filename to save to
    """
    # ... your code here

def decompress_gz(gz_file, output_file):
    """
    Decompress a .gz file.
    
    Args:
        gz_file: Input .gz file path
        output_file: Output decompressed file path
    """
    # ... your code here

def download_fasttext_embeddings(language='en'):
    """
    Download FastText pretrained embeddings for a given language.
    
    Args:
        language: Language code ('en' for English, 'ar' for Arabic)
        
    Returns:
        str: Path to the downloaded .vec file
    """
    # ... your code here
    
    # File names
    # ... your code here
    
    # Check if already downloaded
    # ... your code here
    
    # Download if .gz doesn't exist
    # ... your code here
    
    # Decompress
    # ... your code here
        # Optionally remove .gz file to save space
        # os.remove(gz_filename)
        # ... your code here
    
    # ... your code here

def load_fasttext_model(language='en', limit=None):
    """
    Load FastText pretrained embeddings.
    
    Args:
        language: Language code ('en' or 'ar')
        limit: Maximum number of word vectors to load (None for all)
        
    Returns:
        KeyedVectors: Loaded word embeddings
    """
    # ... your code here
    
    # Load the model
    # ... your code here

# ============================================================================
# USAGE EXAMPLE
# ============================================================================

# ... your code here

# Option 1: Load full models (SLOW - may take 5-10 minutes each)
# en_model = load_fasttext_model('en')
# ar_model = load_fasttext_model('ar')

# Option 2: Load limited models (FASTER - recommended for testing)
# ... your code here

# ============================================================================
# TEST THE MODELS
# ============================================================================

# ... your code here
    
    # ... your code here
    
    # Word analogy: king - man + woman = ?
    # ... your code here

# ... your code here
    
    # Arabic test words: cat, book, love, computer, happy
    # ... your code here

# ... your code here
```
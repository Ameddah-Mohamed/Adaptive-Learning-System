---
Lab: 10
Title: Lab 10 Part 1: Retrieval-Augmented Generation (RAG)
Notebook: 10/Lab10_Part1_RAG_COMPLETE.ipynb
Source_Type: Lab
Version: student
Visibility: student_safe
Student_Source: 10/Lab10_Part1_RAG_COMPLETE.ipynb
---

# Lab 10 Part 1: Retrieval-Augmented Generation (RAG)

# Lab 10 Part 1: Retrieval-Augmented Generation (RAG)

## Introduction

In this lab, we will explore Retrieval-Augmented Generation (RAG), a method that enhances Large Language Models (LLMs) by combining them with a retrieval mechanism. RAG retrieves relevant documents from an external knowledge base to provide context for answering user queries. This approach mitigates the issues of hallucination and outdated knowledge by grounding responses in retrieved documents.

### How RAG Works

1. **Document Encoder**: Converts documents into dense vector embeddings using sentence transformers, enabling efficient semantic similarity search.
2. **Retriever**: Matches user queries to the most relevant documents based on cosine similarity between embeddings.
3. **Generator (LLM)**: Uses the retrieved documents to answer queries, strictly adhering to the provided context.

By the end of this lab, you will:
- Use sentence transformers as document encoders (all-MiniLM-L6-v2 or all-mpnet-base-v2).
- Experiment with different LLMs: Llama 3.2 3B, Gemma 3 4B, Qwen 2.5 3B, or Phi-3 Mini.
- Evaluate model performance using semantic similarity metrics.
- Design prompts that prevent LLMs from hallucinating.
- Implement a pipeline to work with PDFs for RAG (optional).

---

## Exercise 1: Document Encoding and Query Generation

### Objective

Set up a RAG pipeline using a sentence transformer as the document encoder and an LLM to generate answers. Design effective prompts that prevent hallucination.

### Instructions

1. Use the following tools and models:
   - **Document Encoder**: Sentence transformer (all-MiniLM-L6-v2 or all-mpnet-base-v2).
   - **Generators**: Choose from Llama 3.2 3B, Gemma 3 4B, Qwen 2.5 3B, or Phi-3 Mini.

2. Implement a pipeline where:
   - Documents are encoded into embeddings during setup.
   - User queries are matched with relevant documents using cosine similarity.
   - A similarity threshold filters out irrelevant documents.
   - Retrieved context and query are formatted into a structured prompt.
   - The LLM generates responses based only on the retrieved context.

3. Design a prompt that:
   - Explicitly forbids the model from using its own knowledge.
   - Provides clear instructions to answer only from context.
   - Includes a mandatory fallback: "I'm sorry, I cannot answer this question based on the provided context."
   - Uses the model's specific chat template format.

4. Experiment with generation parameters:
   - `top_k`: Number of documents to retrieve (1, 3, 5, 10)
   - `similarity_threshold`: Minimum cosine similarity (0.3, 0.5, 0.7)
   - `num_beams`: Beam search width (1, 3, 5)
   - `temperature`: Sampling temperature (0.3, 0.7, 1.2)
   - `do_sample`: Deterministic vs stochastic sampling
   - `max_new_tokens`: Maximum response length (50, 100, 150)

### Tasks

- Test different parameter values and observe effects on response quality.
- Strengthen the system prompt to prevent hallucination.
- Compare different LLMs for response quality, speed, and memory usage.

---

## Exercise 2: Evaluating RAG with Semantic Similarity

### Objective

Evaluate the quality of LLM responses using semantic similarity scores between generated answers and reference answers.

### Instructions

1. Use the provided evaluation dataset containing:
   - A knowledge base of 20 diverse documents.
   - 13 test queries with reference answers.
   - Mix of answerable and unanswerable questions.

2. For each query:
   - Retrieve relevant documents using semantic search.
   - Generate an answer using the LLM.
   - Calculate semantic similarity between generated and reference answers using the sentence transformer.
   - Similarity scores range from 0.0 (completely different) to 1.0 (identical meaning).

3. Run evaluation using `evaluate_queries()`:
   - Test different parameter combinations.
   - Record average semantic similarity scores (target: >0.6 for good performance).

### Tasks

- Run baseline evaluation with default parameters (top_k=3, temp=0.7, num_beams=3).
- Test 6 parameter combinations: greedy decoding, high beam search, low temperature, high temperature, more context, stricter threshold.
- Create a comparison table for different models: Average Similarity, Inference Time, Memory Usage.
- Examine bottom-performing queries and identify failure causes: poor retrieval, weak generation, or insufficient context.
- Reflect on trade-offs between model size, performance, and speed.

---

## Exercise 3 (Extra): PDF Knowledge Base for RAG

### Objective

Extend the RAG pipeline to work with PDF documents for real-world question-answering.

### Instructions

1. Install PDF processing library: pypdf2 or pdfplumber.

2. Implement preprocessing:
   - Extract text from PDF files in a folder.
   - Split text into chunks (sentence-based or fixed-size with overlap).
   - Store metadata: filename, page number, chunk ID.
   - Encode chunks using the sentence transformer.
   - Save embeddings, chunks, and metadata to disk.

3. At inference:
   - Load precomputed embeddings from disk.
   - Match queries with PDF chunk embeddings.
   - Retrieve relevant chunks as context for the LLM.
   - Optionally return source PDF and page number with answers.

4. Test the pipeline:
   - Prepare a folder with 3-5 PDF documents.
   - Ask factual, comparative, summary, and unanswerable questions.

### Tasks

- Implement text extraction and chunking functions.
- Experiment with chunk sizes (100, 200, 500 words) and overlap strategies.
- Create 10-15 test questions based on PDF content and evaluate using semantic similarity.
- Calculate retrieval accuracy: percentage of queries where correct chunk is in top-k.
- Reflect on PDF extraction challenges and scalability to thousands of documents.

---

## Tips and Best Practices

### Prompt Engineering
- Be explicit: "Use ONLY the context" prevents hallucination.
- Always provide a fallback response for unanswerable questions.
- Test edge cases: ambiguous queries, no relevant context.

### Performance Optimization
- Precompute and save document embeddings to disk.
- Use FP16 for 2x speed and 50% memory reduction.
- Adjust max_new_tokens to avoid over-generation.
- Clear GPU cache after large batches.

### Evaluation
- Semantic similarity scores range from 0.0 to 1.0; target >0.6 for good performance.
- Also evaluate factual accuracy and relevance manually.
- Analyze failures to distinguish retrieval vs generation issues.

### Troubleshooting
- **Model uses own knowledge**: Strengthen system prompt and lower temperature.
- **Low similarity scores**: Check retrieval quality, adjust threshold and top_k.
- **Out of memory**: Reduce batch_size, max_new_tokens, or use smaller model.

---
Good luck with your experiments! 🎓

<!-- cell 1 | code -->
```python
# ============================================================================
# SECTION 1: INSTALLATION
# ============================================================================

# Install PyTorch with GPU support (CUDA 12.1 for modern GPUs like T4, A100, V100)
!pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

# Install core libraries with specific versions for reproducibility
!pip install transformers         # Hugging Face transformers for LLMs
!pip install sentence-transformers  # For encoding text into embeddings
!pip install nltk                   # Natural Language Toolkit for BLEU scores
!pip install numpy               # Numerical operations
!pip install accelerate           # Efficient model loading and memory management
!pip install pypdf

# Download required NLTK data for tokenization and BLEU score calculation
import nltk
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)
```

<!-- cell 2 | code -->
```python
# ============================================================================
# SECTION 2: BASIC RAG PIPELINE
# ============================================================================

import torch
from sentence_transformers import SentenceTransformer, util
from transformers import AutoModelForCausalLM, AutoTokenizer
import warnings

# --- Setup ---
# ... your code here

# --- Load Models ---
# ... your code here

# --- Knowledge Base & Encoding ---
# ... your code here

# --- RAG Generation Function ---
def rag_generate(query, top_k=3, similarity_threshold=0.3, temperature=0.7, do_sample=False, num_beams=3):
    # 1. Retrieve
    # ... your code here

    # 2. Filter
    # ... your code here

    # 3. Prompt Engineering (Strict System Prompt)
    # ... your code here

    # 4. Generate
    # ... your code here

# --- Experiments ---
# ... your code here
```

<!-- cell 3 | code -->
```python
# ============================================================================
# SECTION 3: EVALUATION WITH SEMANTIC SIMILARITY
# ============================================================================

import torch
from sentence_transformers import SentenceTransformer, util
from transformers import AutoModelForCausalLM, AutoTokenizer
import warnings
import time

# ... your code here

# --- Load Models & Data ---
# ... your code here
    # Unanswerable / Out-of-Scope
    # ... your code here

# --- RAG Generation Function ---
def rag_generate_eval(query, top_k=3, similarity_threshold=0.3, temperature=0.7, do_sample=False, num_beams=3):
    # ... your code here

# --- Evaluation Function ---
def evaluate_queries(queries, **gen_params):
    # ... your code here
        
        # Calculate semantic similarity
        # ... your code here
    
    # ... your code here

# --- Run Baseline Evaluation ---
# ... your code here

# --- Parameter Experiments ---
# ... your code here

# --- Bottom Performers Analysis ---
# ... your code here
```

<!-- cell 4 | code -->
```python
# ============================================================================
# SECTION 4: PDF RAG (OPTIONAL/EXTRA)
# ============================================================================

from pypdf import PdfReader
import os
import re

# --- PDF Processing Functions ---
def extract_text_from_pdf(pdf_path):
    """Extract text from a PDF file."""
    # ... your code here

def chunk_text(text, chunk_size=200, overlap=50):
    """Split text into chunks with overlap."""
    # ... your code here

def process_pdf_folder(folder_path, chunk_size=200):
    """Process all PDFs in a folder and create knowledge base."""
    # ... your code here
            
            # ... your code here
    
    # ... your code here

# --- PDF RAG Pipeline ---
def pdf_rag_generate(query, pdf_kb, pdf_embeddings, top_k=3, similarity_threshold=0.3):
    """Generate answer from PDF knowledge base."""
    # ... your code here

# --- Example Usage (Uncomment and modify path to use) ---
# pdf_folder = "./pdfs"  # Replace with your PDF folder path
# pdf_kb, pdf_metadata = process_pdf_folder(pdf_folder, chunk_size=200)
# pdf_embeddings = retriever.encode(pdf_kb, convert_to_tensor=True, normalize_embeddings=True)
# 
# # Test query
# query = "What is the main topic discussed in the document?"
# answer = pdf_rag_generate(query, pdf_kb, pdf_embeddings, top_k=3)
# print(f"Query: {query}")
# print(f"Answer: {answer}")

# ... your code here
```
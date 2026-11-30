import type { CodingTask } from './types';

export const DEFAULT_TASKS: CodingTask[] = [
  {
    id: 'task_02_attention',
    title: 'Scaled Dot-Product Attention (PyTorch)',
    chapter: 'Chapter 09 · The Transformer',
    difficulty: 'Advanced',
    starter_code: `import torch
import torch.nn as nn
import math

def scaled_dot_product_attention(q: torch.Tensor, k: torch.Tensor, v: torch.Tensor, mask: torch.Tensor = None):
    """
    Computes Scaled Dot-Product Attention:
        Attention(Q, K, V) = softmax( (Q @ K^T) / sqrt(d_k) ) @ V

    Args:
        q: Query tensor of shape (batch_size, seq_len, d_k)
        k: Key tensor of shape (batch_size, seq_len, d_k)
        v: Value tensor of shape (batch_size, seq_len, d_v)
        mask: Optional mask tensor of shape (batch_size, seq_len, seq_len)
              where 0 indicates positions to mask out with -inf before softmax.

    Returns:
        output: Tensor of shape (batch_size, seq_len, d_v)
        attn_weights: Tensor of shape (batch_size, seq_len, seq_len)
    """
    # TODO: Calculate scores = (q @ k.transpose(-2, -1)) / math.sqrt(q.size(-1))
    # TODO: Apply mask if provided: scores = scores.masked_fill(mask == 0, -1e9)
    # TODO: Calculate softmax attention weights along dim=-1
    # TODO: Multiply attention weights by value tensor v
    pass
`,
    description: `Implement Scaled Dot-Product Attention in PyTorch according to Vaswani et al. (2017):

$$\\text{Attention}(Q, K, V) = \\text{softmax}\\left(\\frac{QK^T}{\\sqrt{d_k}}\\right)V$$

### Requirements:
1. **Matrix multiplication**: Compute query-key affinities with tensor transposition along the last two dimensions \`k.transpose(-2, -1)\`.
2. **Variance scaling**: Divide dot-product affinities by $\\sqrt{d_k}$ so gradient variance remains stable in high dimensions.
3. **Optional masking**: When a boolean mask tensor is provided ($0$ = masked), fill those positions with $-1\\times 10^9$ before applying softmax.
4. **Softmax normalization**: Compute attention weights using \`torch.softmax\` along the last dimension (\`dim=-1\`).
5. **Context projection**: Multiply attention weights by $V$ to yield final representation tensor with matching dimensions.`,
  },
  {
    id: 'task_01_bpe',
    title: 'Byte-Pair Encoding (BPE) Tokenizer',
    chapter: 'Chapter 02 · Tokenization & Normalization',
    difficulty: 'Intermediate',
    starter_code: `def learn_bpe_merges(corpus: list[str], num_merges: int) -> list[tuple[str, str]]:
    """
    Learns BPE merge rules from a corpus of words.
    Each word in the corpus should end with the end-of-word symbol '</w>'.
    
    Args:
        corpus: List of space-separated subword character strings (e.g. ['l o w </w>', 'l o w e s t </w>'])
        num_merges: Number of merge operations to perform
        
    Returns:
        List of merge pairs as tuples: [('e', 's'), ('es', 't'), ...]
    """
    merges = []
    # TODO: Count frequency of adjacent pairs across corpus and merge most frequent pair iteratively
    return merges

def apply_bpe_tokenize(word: str, merges: list[tuple[str, str]]) -> list[str]:
    """
    Applies learned BPE merge rules to tokenize a single word.
    
    Args:
        word: A single word string (e.g. 'lowest')
        merges: The ordered list of merge rules from learn_bpe_merges
        
    Returns:
        List of resulting subword tokens
    """
    # TODO: Initialize with characters + '</w>', then iteratively merge matching adjacent pairs
    return list(word) + ['</w>']
`,
    description: `Implement the Byte-Pair Encoding (BPE) vocabulary compression algorithm (Sennrich et al., 2016):

### Requirements:
1. **Pair Counting**: Given space-separated token sequences, find the most frequent contiguous symbol pair across the corpus.
2. **Merge Iteration**: Perform \`num_merges\` consecutive merge operations, adding each winning pair to the returned ordered merge list.
3. **Application**: In \`apply_bpe_tokenize\`, segment unseen words into character sequences appended with \`</w>\`, then iteratively apply the learned merge rules in the original discovery order.`,
  },
  {
    id: 'task_03_perplexity',
    title: 'Language Model Perplexity Calculator',
    chapter: 'Chapter 03 · Language Modeling',
    difficulty: 'Beginner',
    starter_code: `import math

def compute_perplexity(log_probabilities: list[float], N: int) -> float:
    """
    Computes Perplexity (PP) of a sequence of N words given their log probabilities (natural log):
        PP(W) = exp( - (1/N) * sum_{i=1}^N ln P(w_i | w_{<i}) )

    Args:
        log_probabilities: List of natural log probabilities ln P(w_i | context)
        N: Total number of tokens in the evaluated sequence

    Returns:
        float: Calculated perplexity score
    """
    # TODO: Calculate average cross entropy / negative log likelihood
    # TODO: Return exponential of cross entropy
    pass
`,
    description: `Implement the mathematical evaluation of Perplexity ($PP$) for probabilistic language models:

$$PP(W) = \\exp\\left(-\\frac{1}{N} \\sum_{i=1}^N \\ln P(w_i \\mid w_{<i})\\right) = \\sqrt[N]{\\prod_{i=1}^N \\frac{1}{P(w_i \\mid w_{<i})}}$$

### Requirements:
1. **Cross-entropy average**: Sum the input natural log probabilities $\\ln P(w_i)$ and divide by sequence length $N$.
2. **Exponentiation**: Return $\\exp(-\\text{avg\\_log\\_prob})$.
3. **Edge cases**: Handle uniform distributions where $PP = |V|$, as tested in the syllabus exercises.`,
  },
];

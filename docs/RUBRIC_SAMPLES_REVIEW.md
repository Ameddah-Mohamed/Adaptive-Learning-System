# Grading samples to review

15 graded sample answers were drafted with Claude on Dec 12, 2026 for the 5 rubrics that had none. **Status: approved on Dec 12, 2026.** The math, the code and the per-criterion totals were checked and no errors were found; all 15 are now in the training data.

**How to review:** for each sample, check that the score per criterion is what you would give. If it is, set `"review": "approved"` on that sample in `data/sft/grading_rubrics.jsonl` (or fix the scores and feedback first), then rerun `python -m src.data_processing.validate_sft_dataset` and `python -m src.data_processing.check_data_quality`. Code samples were run against the task's tests; the feedback says what the tests show.

Do not use these samples for the grading-consistency evaluation: that needs real instructor marks.

## RUBRIC-EXAM-EDITDIST-01: Dynamic Programming Minimum Edit Distance (5.0 points)

Source: Authored exercise (no exam exercise matches this rubric).

**Exercise**

Minimum edit distance with insertion cost 1, deletion cost 1 and substitution cost 2 (0 when the characters match).
(a) Give the initialization of the first row and column of D.
(b) Write the recurrence for D(i, j).
(c) Fill the table for X = "lead" (rows) and Y = "deal" (columns), give D(4, 4) and one optimal alignment.

**Criteria**

- Base Condition & Initialization (1.0 pts): Correct initialization of D[i, 0] = i*del and D[0, j] = j*ins.
- Recurrence Relation Formulation (2.0 pts): Accurate 3-way minimum formula with distinct insertion, deletion, and substitution costs.
- Table Execution & Traceback (2.0 pts): Accurate bottom-right cell evaluation and valid backtrace alignment path.

### SYN-EDIT-STRONG: 5.0 / 5.0

```text
(a) D(i,0) = i and D(0,j) = j, since each deletion or insertion costs 1.
(b) D(i,j) = min( D(i-1,j) + 1, D(i,j-1) + 1, D(i-1,j-1) + (2 if x_i != y_j else 0) )
(c)      #  d  e  a  l
   #   0  1  2  3  4
   l   1  2  3  4  3
   e   2  3  2  3  4
   a   3  4  3  2  3
   d   4  3  4  3  4
D(4,4) = 4. Backtrace: l->d (substitution, 2), e=e (0), a=a (0), d->l (substitution, 2). Total 4.
```

Score 5.0/5.0.
- Base Condition & Initialization: 1.0/1.0. Correct first row and column.
- Recurrence Relation Formulation: 2.0/2.0. All three operations with the right costs.
- Table Execution & Traceback: 2.0/2.0. Table, D(4,4) = 4 and a valid alignment are all correct.

### SYN-EDIT-PARTIAL: 2.5 / 5.0

```text
(a) D(i,0) = i, D(0,j) = j.
(b) D(i,j) = min( D(i-1,j) + 1, D(i,j-1) + 1, D(i-1,j-1) + (1 if x_i != y_j else 0) )
(c) Filling the table with this recurrence gives D(4,4) = 2.
```

Score 2.5/5.0.
- Base Condition & Initialization: 1.0/1.0. Correct.
- Recurrence Relation Formulation: 1.0/2.0. Right structure, but substitution costs 1 instead of the stated 2.
- Table Execution & Traceback: 0.5/2.0. Consistent with the wrong recurrence, but D(4,4) should be 4, the table is not shown and no alignment is given.

### SYN-EDIT-WEAK: 0.5 / 5.0

```text
Edit distance counts the letters that are different. lead and deal differ in the first and last letter, so the distance is 2. We can insert, delete or substitute letters.
```

Score 0.5/5.0.
- Base Condition & Initialization: 0.0/1.0. No initialization given.
- Recurrence Relation Formulation: 0.5/2.0. Names the three operations but gives no recurrence.
- Table Execution & Traceback: 0.0/2.0. No table; 2 ignores the substitution cost of 2 (answer is 4).

## RUBRIC-EXAM-PERP-01: Language Model Perplexity and Smoothing (4.5 points)

Source: Authored exercise (no exam exercise matches this rubric).

**Exercise**

A bigram language model uses add-1 (Laplace) smoothing with vocabulary size |V| = 5. Training counts: C(<s>) = 3, C(i) = 3, C(like) = 2, C(<s> i) = 2, C(i like) = 1, C(like nlp) = 0.
(a) Compute P(i|<s>), P(like|i) and P(nlp|like).
(b) Compute the per-word cross-entropy (natural log) of the test sequence "<s> i like nlp" (N = 3 predicted words).
(c) Compute its perplexity.

**Criteria**

- Smoothed Probability Estimation (1.5 pts): Correct application of Laplace or Add-k formula with vocabulary size |V|.
- Sequence Cross-Entropy Computation (1.5 pts): Accurate log-probability summation across word sequence.
- Perplexity Exponentiation (1.5 pts): Correct conversion exp(loss) or 2^(entropy) with matching numerical accuracy.

### SYN-PERP-STRONG: 4.5 / 4.5

```text
(a) Add-1: P(w|v) = (C(v w) + 1) / (C(v) + |V|).
P(i|<s>) = 3/8 = 0.375, P(like|i) = 2/8 = 0.25, P(nlp|like) = 1/7 = 0.1429.
(b) ln-probabilities: -0.9808, -1.3863, -1.9459; sum = -4.3130.
H = -(1/3)(-4.3130) = 1.4377 nats per word.
(c) PP = e^H = e^1.4377 = 4.2109 (check: (1/0.01339)^(1/3) = 4.21).
```

Score 4.5/4.5.
- Smoothed Probability Estimation: 1.5/1.5. Correct add-1 formula and values.
- Sequence Cross-Entropy Computation: 1.5/1.5. Correct log sum and per-word average.
- Perplexity Exponentiation: 1.5/1.5. Matching base (e) and correct value.

### SYN-PERP-PARTIAL: 3.5 / 4.5

```text
(a) P(w|v) = (C(v w) + 1) / (C(v) + 1): P(i|<s>) = 3/4 = 0.75, P(like|i) = 2/4 = 0.5, P(nlp|like) = 1/3 = 0.3333.
(b) sum of ln P = -0.2877 - 0.6931 - 1.0986 = -2.0794; H = 2.0794 / 3 = 0.6931.
(c) PP = e^0.6931 = 2.0
```

Score 3.5/4.5.
- Smoothed Probability Estimation: 0.5/1.5. Adds 1 to the count but 1 instead of |V| = 5 to the denominator, so the values are wrong (0.375, 0.25, 0.1429).
- Sequence Cross-Entropy Computation: 1.5/1.5. Correct method, applied to the wrong probabilities.
- Perplexity Exponentiation: 1.5/1.5. Correct base and computation for the student's H.

### SYN-PERP-WEAK: 1.5 / 4.5

```text
(a) P(i|<s>) = 3/8, P(like|i) = 2/8, P(nlp|like) = 1/7.
(b) cross-entropy = 0.375 + 0.25 + 0.1429 = 0.7679
(c) perplexity = 2^0.7679 = 1.7028
```

Score 1.5/4.5.
- Smoothed Probability Estimation: 1.5/1.5. Correct add-1 values.
- Sequence Cross-Entropy Computation: 0.0/1.5. Adds probabilities instead of averaging negative log-probabilities.
- Perplexity Exponentiation: 0.0/1.5. Exponentiates the wrong quantity, and base 2 does not match a natural-log entropy (answer 4.2109).

## RUBRIC-EXAM-MHA-CODE-01: PyTorch Scaled Dot-Product Attention Implementation (5.0 points)

Source: Code sandbox task task_02_attention (src/evaluator/coding_tasks/task_02_attention.py).

**Exercise**

Implement scaled_dot_product_attention(q, k, v, mask=None) in PyTorch, computing Attention(Q, K, V) = softmax(Q K^T / sqrt(d_k)) V. q and k have shape (batch, seq_len, d_k), v has shape (batch, seq_len, d_v), and mask (batch, seq_len, seq_len) has 0 where a position must be masked out. Return (output, attn_weights) with shapes (batch, seq_len, d_v) and (batch, seq_len, seq_len).

**Criteria**

- Tensor Transposition & Dot Product (2.0 pts): Correct transposition of key tensor k.transpose(-2, -1) and matmul with q.
- Variance Scaling (1.0 pts): Accurate division of attention scores by sqrt(d_k).
- Masking & Softmax Weighted Sum (2.0 pts): Correct masked_fill(-1e9) for causal mask and softmax along dimension -1.

### SYN-ATTN-STRONG: 5.0 / 5.0

```python
import math
import torch

def scaled_dot_product_attention(q, k, v, mask=None):
    d_k = q.size(-1)
    scores = torch.matmul(q, k.transpose(-2, -1)) / math.sqrt(d_k)
    if mask is not None:
        scores = scores.masked_fill(mask == 0, -1e9)
    attn_weights = torch.softmax(scores, dim=-1)
    output = torch.matmul(attn_weights, v)
    return output, attn_weights
```

Score 5.0/5.0.
- Tensor Transposition & Dot Product: 2.0/2.0. k.transpose(-2, -1) and matmul with q are correct.
- Variance Scaling: 1.0/1.0. Divides by sqrt(d_k).
- Masking & Softmax Weighted Sum: 2.0/2.0. masked_fill(mask == 0, -1e9), softmax on dim -1, weighted sum with v. Passes all 3 tests.

### SYN-ATTN-PARTIAL: 3.0 / 5.0

```python
import torch

def scaled_dot_product_attention(q, k, v, mask=None):
    scores = q @ k.transpose(-2, -1)
    if mask is not None:
        scores = scores.masked_fill(mask == 0, -1e9)
    attn_weights = torch.softmax(scores, dim=1)
    output = attn_weights @ v
    return output, attn_weights
```

Score 3.0/5.0.
- Tensor Transposition & Dot Product: 2.0/2.0. Correct transpose and product.
- Variance Scaling: 0.0/1.0. No division by sqrt(d_k); the task's tests do not check this.
- Masking & Softmax Weighted Sum: 1.0/2.0. Masking is right, but softmax on dim 1 normalizes over queries, not keys; fails the normalization test.

### SYN-ATTN-WEAK: 1.5 / 5.0

```python
import math
import torch

def scaled_dot_product_attention(q, k, v, mask=None):
    scores = torch.matmul(q, k) / math.sqrt(q.shape[-1])
    if mask is not None:
        scores = scores * mask
    attn_weights = torch.softmax(scores, dim=-1)
    return attn_weights @ v, attn_weights
```

Score 1.5/5.0.
- Tensor Transposition & Dot Product: 0.0/2.0. q @ k without transposing k: a shape error for (2, 4, 16) inputs, so every test fails.
- Variance Scaling: 1.0/1.0. Divides by sqrt(d_k) correctly.
- Masking & Softmax Weighted Sum: 0.5/2.0. Multiplying scores by the mask leaves masked positions at 0, not -1e9, so they still get weight; softmax on dim -1 is right.

## RUBRIC-EXAM-BPE-01: Byte-Pair Encoding Tokenizer Implementation (4.0 points)

Source: Code sandbox task task_01_bpe (src/evaluator/coding_tasks/task_01_bpe.py).

**Exercise**

Implement learn_bpe_merges(corpus, num_merges). Each corpus entry is a word written as space-separated symbols ending in '</w>' (e.g. "l o w e s t </w>"). Repeat num_merges times: count adjacent symbol pairs, merge the most frequent pair everywhere (break ties deterministically), and record it. Return the ordered list of merges, e.g. [('e', 's'), ('es', 't')].

**Criteria**

- Symbol Pair Frequency Aggregation (1.5 pts): Correct extraction and frequency counting of adjacent symbol bigrams.
- Greedy Merge Selection (1.0 pts): Deterministic tie-breaking and selection of maximal frequency pair.
- Corpus Vocabulary Update (1.5 pts): Accurate subword replacement without in-place iteration corruption.

### SYN-BPE-STRONG: 4.0 / 4.0

```python
from collections import Counter

def learn_bpe_merges(corpus, num_merges):
    vocab = [word.split() for word in corpus]
    merges = []
    for _ in range(num_merges):
        pairs = Counter()
        for symbols in vocab:
            for a, b in zip(symbols, symbols[1:]):
                pairs[(a, b)] += 1
        if not pairs:
            break
        # highest frequency first; ties broken by the pair itself (alphabetical)
        best = min(pairs, key=lambda p: (-pairs[p], p))
        merges.append(best)
        new_vocab = []
        for symbols in vocab:
            out, i = [], 0
            while i < len(symbols):
                if i + 1 < len(symbols) and (symbols[i], symbols[i + 1]) == best:
                    out.append(symbols[i] + symbols[i + 1])
                    i += 2
                else:
                    out.append(symbols[i])
                    i += 1
            new_vocab.append(out)
        vocab = new_vocab
    return merges

def apply_bpe_tokenize(word, merges):
    symbols = list(word) + ['</w>']
    for a, b in merges:
        out, i = [], 0
        while i < len(symbols):
            if i + 1 < len(symbols) and symbols[i] == a and symbols[i + 1] == b:
                out.append(a + b)
                i += 2
            else:
                out.append(symbols[i])
                i += 1
        symbols = out
    return symbols
```

Score 4.0/4.0.
- Symbol Pair Frequency Aggregation: 1.5/1.5. Counts adjacent symbol pairs over the whole corpus.
- Greedy Merge Selection: 1.0/1.0. Most frequent pair, ties broken alphabetically: deterministic.
- Corpus Vocabulary Update: 1.5/1.5. Builds new symbol lists left to right, so merges never cross symbol boundaries. Passes both tests.

### SYN-BPE-PARTIAL: 2.5 / 4.0

```python
def learn_bpe_merges(corpus, num_merges):
    corpus = list(corpus)
    merges = []
    for _ in range(num_merges):
        pairs = {}
        for word in corpus:
            symbols = word.split()
            for i in range(len(symbols) - 1):
                pair = (symbols[i], symbols[i + 1])
                pairs[pair] = pairs.get(pair, 0) + 1
        best = max(pairs, key=pairs.get)
        merges.append(best)
        corpus = [w.replace(best[0] + ' ' + best[1], best[0] + best[1]) for w in corpus]
    return merges

def apply_bpe_tokenize(word, merges):
    return list(word) + ['</w>']
```

Score 2.5/4.0.
- Symbol Pair Frequency Aggregation: 1.5/1.5. Correct pair counting.
- Greedy Merge Selection: 0.5/1.0. max(pairs, key=pairs.get) picks the most frequent pair, but ties fall to dictionary order instead of a stated rule.
- Corpus Vocabulary Update: 0.5/1.5. str.replace works on characters, not symbols: merging ('e', 's') turns "n e st" into "n est". apply_bpe_tokenize is not implemented.

### SYN-BPE-WEAK: 0.5 / 4.0

```python
from collections import Counter

def learn_bpe_merges(corpus, num_merges):
    counts = Counter(c for word in corpus for c in word.split())
    merges = []
    for c, _ in counts.most_common(num_merges):
        merges.append((c, c))
    return merges

def apply_bpe_tokenize(word, merges):
    return list(word) + ['</w>']
```

Score 0.5/4.0.
- Symbol Pair Frequency Aggregation: 0.5/1.5. Counts single symbols, not adjacent pairs; frequency counting is the only part in place.
- Greedy Merge Selection: 0.0/1.0. Returns (symbol, symbol) pairs that never occur; first merge should be ('e', 's').
- Corpus Vocabulary Update: 0.0/1.5. The corpus is never updated between merges. Fails both tests.

## RUBRIC-EXAM-SGNS-01: Skip-Gram Negative Sampling Objective Gradient Derivation (5.0 points)

Source: Authored exercise (no exam exercise matches this rubric).

**Exercise**

Skip-gram with negative sampling: for a center word vector v_c, its context word vector u_o and K negative sample vectors u_1..u_K, the loss is L = -ln sigma(u_o . v_c) - sum_k ln sigma(-u_k . v_c).
(a) Show that d/dz ln sigma(z) = 1 - sigma(z).
(b) Derive the gradient of the positive term with respect to v_c.
(c) Add the negative-sample terms and give the full gradient dL/dv_c.

**Criteria**

- Sigmoid Log-Derivative (2.0 pts): Proof that d/dz ln sigma(z) = 1 - sigma(z).
- Positive Target Component Gradient (1.5 pts): Accurate gradient with respect to center vector v_c for positive context word.
- Negative Sample Component Summation (1.5 pts): Accurate summation of negative gradients with correct sign handling.

### SYN-SGNS-STRONG: 5.0 / 5.0

```text
(a) ln sigma(z) = -ln(1 + e^{-z}), so d/dz ln sigma(z) = e^{-z} / (1 + e^{-z}) = 1 - sigma(z).
(b) d/dv_c [ -ln sigma(u_o . v_c) ] = -(1 - sigma(u_o . v_c)) u_o = (sigma(u_o . v_c) - 1) u_o.
(c) For each negative: d/dv_c [ -ln sigma(-u_k . v_c) ] = -(1 - sigma(-u_k . v_c)) (-u_k) = sigma(u_k . v_c) u_k.
dL/dv_c = (sigma(u_o . v_c) - 1) u_o + sum_k sigma(u_k . v_c) u_k.
```

Score 5.0/5.0.
- Sigmoid Log-Derivative: 2.0/2.0. Complete derivation.
- Positive Target Component Gradient: 1.5/1.5. Correct, with the chain rule through u_o . v_c.
- Negative Sample Component Summation: 1.5/1.5. Correct sign handling, using 1 - sigma(-x) = sigma(x).

### SYN-SGNS-PARTIAL: 4.0 / 5.0

```text
(a) d/dz ln sigma(z) = sigma'(z) / sigma(z) = sigma(z)(1 - sigma(z)) / sigma(z) = 1 - sigma(z).
(b) dL/dv_c (positive term) = (sigma(u_o . v_c) - 1) u_o.
(c) dL/dv_c = (sigma(u_o . v_c) - 1) u_o - sum_k sigma(u_k . v_c) u_k.
```

Score 4.0/5.0.
- Sigmoid Log-Derivative: 2.0/2.0. Correct via sigma' = sigma(1 - sigma).
- Positive Target Component Gradient: 1.5/1.5. Correct.
- Negative Sample Component Summation: 0.5/1.5. Sign error: the derivative of -ln sigma(-u_k . v_c) is +sigma(u_k . v_c) u_k; no working shown.

### SYN-SGNS-WEAK: 1.0 / 5.0

```text
(a) d/dz ln sigma(z) = sigma(z)(1 - sigma(z)).
(b) dL/dv_c = -sigma(u_o . v_c)(1 - sigma(u_o . v_c)) u_o.
(c) Not answered.
```

Score 1.0/5.0.
- Sigmoid Log-Derivative: 0.5/2.0. Gives the derivative of sigma itself, not of ln sigma.
- Positive Target Component Gradient: 0.5/1.5. Chain rule through u_o is right, but it carries the wrong derivative from (a).
- Negative Sample Component Summation: 0.0/1.5. Not answered.

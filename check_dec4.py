"""
check_dec4.py — December 4th deliverable check (Yacine / evaluator module)

Runs the three coding tasks (01 BPE, 02 attention, 03 perplexity) through the
sandbox end-to-end with correct reference solutions, then prints a summary.

Usage (from the repo root):
    python check_dec4.py

Expected output: "ALL 3 CODING TASKS PASS" plus a per-task PASSED line.
"""

import sys
from pathlib import Path

# Make "src" importable when run from the repo root
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from evaluator.sandbox_runner import CodeSandboxRunner  # noqa: E402

SOLUTIONS = {
    "task_01_bpe": '''
from collections import Counter

def learn_bpe_merges(corpus, num_merges):
    words = [tuple(w.split()) for w in corpus]
    merges = []
    for _ in range(num_merges):
        pairs = Counter()
        for word in words:
            for a, b in zip(word, word[1:]):
                pairs[(a, b)] += 1
        if not pairs:
            break
        best = max(pairs, key=lambda p: (pairs[p], p))
        merges.append(best)
        new_words = []
        for word in words:
            w, i = [], 0
            while i < len(word):
                if i < len(word) - 1 and (word[i], word[i + 1]) == best:
                    w.append(word[i] + word[i + 1])
                    i += 2
                else:
                    w.append(word[i])
                    i += 1
            new_words.append(tuple(w))
        words = new_words
    return merges

def apply_bpe_tokenize(word, merges):
    tokens = list(word) + ["</w>"]
    for a, b in merges:
        w, i = [], 0
        while i < len(tokens):
            if i < len(tokens) - 1 and tokens[i] == a and tokens[i + 1] == b:
                w.append(a + b)
                i += 2
            else:
                w.append(tokens[i])
                i += 1
        tokens = w
    return tokens
''',
    "task_02_attention": '''
import torch
import math

def scaled_dot_product_attention(q, k, v, mask=None):
    d_k = q.size(-1)
    scores = (q @ k.transpose(-2, -1)) / math.sqrt(d_k)
    if mask is not None:
        scores = scores.masked_fill(mask == 0, -1e9)
    attn_weights = torch.softmax(scores, dim=-1)
    output = attn_weights @ v
    return output, attn_weights
''',
    "task_03_perplexity": '''
import math

def compute_perplexity(log_probabilities, N):
    if N <= 0 or not log_probabilities:
        return float("inf")
    cross_entropy = -sum(log_probabilities) / N
    return math.exp(cross_entropy)
''',
}


def main() -> int:
    runner = CodeSandboxRunner()
    all_ok = True
    for task_id, code in SOLUTIONS.items():
        result = runner.run_submission(task_id, code)
        ok = bool(result.get("success"))
        all_ok &= ok
        status = "PASSED" if ok else "FAILED"
        print(f"[{status}] {task_id}: {result.get('passed')}/{result.get('total')} tests")
        if not ok:
            print(result.get("output", "")[:800])
    print()
    if all_ok:
        print("ALL 3 CODING TASKS PASS — Dec 4 sandbox deliverable is working.")
        return 0
    print("SOME TASKS FAILED — see output above.")
    return 1


if __name__ == "__main__":
    sys.exit(main())

"""
Small, dependency-free Okapi BM25 used for the lexical half of hybrid retrieval.

Dense embeddings capture meaning; BM25 catches exact terms that embeddings blur
(e.g. "Kneser-Ney", "CKY", "d_k", function names in lab code).
"""

from __future__ import annotations

import math
import re
from collections import Counter
from typing import Dict, List, Sequence

import numpy as np

STOPWORDS = set("""
a an the and or but if then else of to in on at by for with from into over under about as is are was were be been
being do does did doing have has had having it its this that these those there here what which who whom whose why
how when where can could should would may might must will shall i you he she we they me him her us them my your our
their not no nor so than too very just also such only own same some any each few more most other both all s t
""".split())

TOKEN_RE = re.compile(r"[a-z0-9]+(?:[-_'][a-z0-9]+)*")


def tokenize(text: str) -> List[str]:
    toks = TOKEN_RE.findall(text.lower())
    out = []
    for t in toks:
        if t in STOPWORDS or len(t) < 2 and not t.isdigit():
            continue
        out.append(t)
        if "-" in t or "_" in t:                       # "kneser-ney" also matches "kneser", "ney"
            out.extend(p for p in re.split(r"[-_]", t) if p and p not in STOPWORDS)
    return out


class BM25:
    def __init__(self, corpus_tokens: Sequence[List[str]], k1: float = 1.5, b: float = 0.75):
        self.k1, self.b = k1, b
        self.n_docs = len(corpus_tokens)
        self.doc_len = np.array([len(d) for d in corpus_tokens], dtype=np.float32)
        self.avgdl = float(self.doc_len.mean()) if self.n_docs else 0.0
        self.tf: List[Counter] = [Counter(d) for d in corpus_tokens]
        df: Dict[str, int] = Counter()
        for d in self.tf:
            df.update(d.keys())
        self.idf = {t: math.log(1 + (self.n_docs - n + 0.5) / (n + 0.5)) for t, n in df.items()}
        # inverted index for speed
        self.postings: Dict[str, List[int]] = {}
        for i, d in enumerate(self.tf):
            for t in d:
                self.postings.setdefault(t, []).append(i)

    def scores(self, query_tokens: Sequence[str]) -> np.ndarray:
        s = np.zeros(self.n_docs, dtype=np.float32)
        if not self.n_docs:
            return s
        for t in set(query_tokens):
            idf = self.idf.get(t)
            if idf is None:
                continue
            for i in self.postings[t]:
                f = self.tf[i][t]
                denom = f + self.k1 * (1 - self.b + self.b * self.doc_len[i] / (self.avgdl or 1.0))
                s[i] += idf * f * (self.k1 + 1) / denom
        return s

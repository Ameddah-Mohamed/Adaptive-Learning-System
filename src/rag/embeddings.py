"""
Embedding backends for the RAG pipeline.

    ollama                -> local Ollama server (default model: qwen3-embedding:4b, multilingual,
                             the model already used by the rest of the project)
    sentence-transformers -> runs in-process with PyTorch (e.g. BAAI/bge-m3, BAAI/bge-base-en-v1.5)
    hashing               -> deterministic bag-of-words vectors, no model download. Only for tests/CI.

All backends return L2-normalised float32 vectors, so cosine similarity == dot product.
Asymmetric models get their query instruction/prefix applied automatically.
"""

from __future__ import annotations

import hashlib
import logging
import re
from typing import List, Optional, Sequence

import numpy as np

logger = logging.getLogger(__name__)

QWEN_TASK = ("Given a student's question about a Natural Language Processing course, "
             "retrieve course passages (lecture slides, textbook sections, lab code) that answer it")


def query_text(model: str, q: str) -> str:
    m = model.lower()
    if "qwen3-embedding" in m or "qwen3_embedding" in m:
        return f"Instruct: {QWEN_TASK}\nQuery:{q}"
    if "bge-" in m and "-en" in m:
        return "Represent this sentence for searching relevant passages: " + q
    if "e5" in m:
        return "query: " + q
    if "nomic-embed" in m:
        return "search_query: " + q
    return q


def document_text(model: str, d: str) -> str:
    m = model.lower()
    if "e5" in m:
        return "passage: " + d
    if "nomic-embed" in m:
        return "search_document: " + d
    return d


def _normalize(mat: np.ndarray) -> np.ndarray:
    mat = np.asarray(mat, dtype=np.float32)
    if mat.ndim == 1:
        mat = mat[None, :]
    norms = np.linalg.norm(mat, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    return mat / norms


class Embedder:
    backend: str = "base"
    model: str = ""

    def embed_documents(self, texts: Sequence[str]) -> np.ndarray:
        raise NotImplementedError

    def embed_query(self, text: str) -> np.ndarray:
        raise NotImplementedError

    @property
    def name(self) -> str:
        return f"{self.backend}:{self.model}"


class OllamaEmbedder(Embedder):
    backend = "ollama"

    def __init__(self, model: str = "qwen3-embedding:4b", host: Optional[str] = None, batch_size: int = 16):
        import ollama  # imported lazily so the backend starts without it
        self.model = model
        self.batch_size = batch_size
        self.client = ollama.Client(host=host) if host else ollama.Client()

    def _embed(self, texts: List[str]) -> np.ndarray:
        try:
            try:
                resp = self.client.embed(model=self.model, input=texts, truncate=True)
            except TypeError:                         # older ollama-python without `truncate`
                resp = self.client.embed(model=self.model, input=texts)
        except Exception as e:                        # connection refused / model not pulled
            msg = str(e)
            if "not found" in msg.lower() or "pull" in msg.lower():
                raise RuntimeError(f"Ollama model '{self.model}' is not installed. Run:  ollama pull {self.model}") from e
            raise RuntimeError(
                f"Could not reach Ollama for embeddings ({msg}). Start it with `ollama serve`, "
                f"or use another backend: set RAG_EMBED_BACKEND=sentence-transformers") from e
        vecs = resp["embeddings"] if isinstance(resp, dict) or hasattr(resp, "__getitem__") else resp.embeddings
        return np.asarray(vecs, dtype=np.float32)

    def embed_documents(self, texts: Sequence[str]) -> np.ndarray:
        out = []
        for i in range(0, len(texts), self.batch_size):
            batch = [document_text(self.model, t) for t in texts[i:i + self.batch_size]]
            out.append(self._embed(batch))
        return _normalize(np.vstack(out)) if out else np.zeros((0, 0), dtype=np.float32)

    def embed_query(self, text: str) -> np.ndarray:
        return _normalize(self._embed([query_text(self.model, text)]))[0]


class SentenceTransformerEmbedder(Embedder):
    backend = "sentence-transformers"

    def __init__(self, model: str = "BAAI/bge-m3", batch_size: int = 16, device: Optional[str] = None):
        from sentence_transformers import SentenceTransformer
        self.model = model
        self.batch_size = batch_size
        self._st = SentenceTransformer(model, device=device)

    def embed_documents(self, texts: Sequence[str]) -> np.ndarray:
        vecs = self._st.encode([document_text(self.model, t) for t in texts], batch_size=self.batch_size,
                               normalize_embeddings=True, show_progress_bar=False, convert_to_numpy=True)
        return _normalize(vecs)

    def embed_query(self, text: str) -> np.ndarray:
        vec = self._st.encode([query_text(self.model, text)], normalize_embeddings=True, convert_to_numpy=True)
        return _normalize(vec)[0]


class HashingEmbedder(Embedder):
    """Deterministic, dependency-free embedding (hashed unigrams + bigrams, sublinear tf).
    Good enough to test the pipeline end-to-end without downloading a model."""
    backend = "hashing"

    def __init__(self, model: str = "hashing-1024", dim: int = 1024):
        self.model = model
        self.dim = dim

    def _vec(self, text: str) -> np.ndarray:
        toks = re.findall(r"[a-z0-9]+", text.lower())
        feats = toks + [f"{a}_{b}" for a, b in zip(toks, toks[1:])]
        v = np.zeros(self.dim, dtype=np.float32)
        for f in feats:
            h = int(hashlib.md5(f.encode()).hexdigest(), 16)
            v[h % self.dim] += 1.0 if (h >> 64) & 1 else -1.0
        v = np.sign(v) * np.log1p(np.abs(v))
        return v

    def embed_documents(self, texts: Sequence[str]) -> np.ndarray:
        return _normalize(np.vstack([self._vec(t) for t in texts])) if texts else np.zeros((0, self.dim))

    def embed_query(self, text: str) -> np.ndarray:
        return _normalize(self._vec(text))[0]


def get_embedder(backend: str, model: str, host: Optional[str] = None, batch_size: int = 16) -> Embedder:
    backend = (backend or "ollama").lower()
    if backend == "ollama":
        return OllamaEmbedder(model=model, host=host, batch_size=batch_size)
    if backend in ("sentence-transformers", "sentence_transformers", "st", "hf"):
        return SentenceTransformerEmbedder(model=model, batch_size=batch_size)
    if backend == "hashing":
        return HashingEmbedder()
    raise ValueError(f"Unknown embedding backend '{backend}' (use ollama, sentence-transformers or hashing)")

"""
Course Retriever: hybrid, hierarchical, threshold-gated retrieval over ChromaDB.

Pipeline for one query
    1. Dense search   – query embedding vs chunk embeddings (cosine, ChromaDB HNSW)
    2. Lexical search – BM25 over the same chunks (exact terms, formulas, code names)
    3. Fusion         – Reciprocal Rank Fusion of both rankings, with a small priority
                        weight per source (slides > labs > past-exam questions)
    4. Gate           – keep only chunks whose cosine similarity >= min_similarity
                        (0.55 by default) → off-syllabus questions get no context and
                        the tutor abstains politely
    5. (optional)     – cross-encoder re-ranking of the surviving candidates

Hierarchical retrieval (what the tutor uses): course collection first (slides, labs),
then the reference collection (textbook, papers) as enrichment.

Safety: `instructor_eval_kb` (exam solutions, lab solutions) can only be searched
with allow_instructor=True, and every student-facing result is re-checked for
visibility == "student" before being returned.
"""

from __future__ import annotations

import json
import logging
import re
import time
from typing import Any, Dict, List, Optional, Sequence

import numpy as np

from src.rag.bm25 import BM25, tokenize
from src.rag.config import (
    EVAL_COLLECTION, LECTURE_COLLECTION, REFERENCE_COLLECTION, STUDENT_COLLECTIONS,
    RAGConfig, get_config,
)
from src.rag.embeddings import Embedder, get_embedder

logger = logging.getLogger(__name__)

__all__ = ["CourseRetriever", "LECTURE_COLLECTION", "REFERENCE_COLLECTION", "EVAL_COLLECTION"]

# Priority of each source inside a collection (multiplies the fused score)
SOURCE_WEIGHTS = {"lectures": 1.0, "labs": 0.9, "exam_questions": 0.7,
                  "textbook": 1.0, "papers": 0.85,
                  "exam_solutions": 1.0, "lab_solutions": 1.0}
CODE_INTENT_RE = re.compile(r"\b(code|implement\w*|python|keras|tensorflow|pytorch|torch|function|lab|notebook|"
                            r"numpy|script|class|def|error|bug|layer)\b", re.I)
DEFAULT_TUTOR_CATEGORIES = ("lectures", "labs")


class _EmptyCollection:
    """Stand-in when the index has not been built yet (keeps the API alive)."""
    def __init__(self, name: str):
        self.name = name

    def count(self) -> int:
        return 0

    def get(self, *a, **k) -> Dict[str, list]:
        return {"ids": [], "documents": [], "metadatas": [], "embeddings": []}

    def query(self, *a, **k) -> Dict[str, list]:
        return {"ids": [[]], "documents": [[]], "metadatas": [[]], "distances": [[]]}


class CourseRetriever:
    def __init__(
        self,
        collection_name: str = LECTURE_COLLECTION,
        persist_dir: Optional[str] = None,
        min_similarity: Optional[float] = None,
        client: Optional[Any] = None,
        embedder: Optional[Embedder] = None,
        config: Optional[RAGConfig] = None,
        default_min_similarity: Optional[float] = None,     # alias kept for older tests/callers
        use_reranker: Optional[bool] = None,
        **_: Any,
    ):
        self.config = config or get_config()
        if persist_dir:
            self.config.chroma_dir = __import__("pathlib").Path(persist_dir)
        self.collection_name = collection_name
        self.persist_dir = str(self.config.chroma_dir)
        thr = min_similarity if min_similarity is not None else default_min_similarity
        self.min_similarity = float(thr if thr is not None else self.config.min_similarity)
        self.use_reranker = self.config.use_reranker if use_reranker is None else use_reranker
        self.manifest = self._load_manifest()
        self._client = client
        self._embedder = embedder
        self._collections: Dict[str, Any] = {}
        self._bm25: Dict[str, Dict[str, Any]] = {}
        self._qcache: Dict[str, np.ndarray] = {}
        self._reranker = None

    # ------------------------------------------------------------------ setup
    def _load_manifest(self) -> Dict[str, Any]:
        try:
            return json.loads(self.config.manifest_path.read_text(encoding="utf-8"))
        except Exception:
            return {}

    @property
    def client(self):
        if self._client is None:
            import chromadb
            from chromadb.config import Settings
            self.config.chroma_dir.mkdir(parents=True, exist_ok=True)
            self._client = chromadb.PersistentClient(path=str(self.config.chroma_dir),
                                                     settings=Settings(anonymized_telemetry=False))
        return self._client

    @property
    def embedder(self) -> Embedder:
        if self._embedder is None:
            backend, model = self.config.embed_backend, self.config.embed_model
            m = self.manifest
            if m and (m.get("embed_backend"), m.get("embed_model")) != (backend, model):
                logger.warning("Index was built with %s:%s but config says %s:%s – using the index's model so "
                               "query and document vectors match.", m.get("embed_backend"), m.get("embed_model"),
                               backend, model)
                backend, model = m.get("embed_backend", backend), m.get("embed_model", model)
            self._embedder = get_embedder(backend, model, host=self.config.ollama_host,
                                          batch_size=self.config.embed_batch_size)
        return self._embedder

    def get_collection(self, name: Optional[str] = None):
        name = name or self.collection_name
        if name not in self._collections:
            try:
                self._collections[name] = self.client.get_collection(name)
            except Exception:
                logger.warning("Collection '%s' not found in %s – build the index with "
                               "`python -m src.rag.index_knowledge_base`.", name, self.persist_dir)
                return _EmptyCollection(name)
        return self._collections[name]

    @property
    def collection(self):
        return self.get_collection(self.collection_name)

    # ------------------------------------------------------------- embeddings
    def embed_query(self, query: str) -> np.ndarray:
        if query not in self._qcache:
            if len(self._qcache) > 512:
                self._qcache.clear()
            self._qcache[query] = self.embedder.embed_query(query)
        return self._qcache[query]

    # ------------------------------------------------------------------ BM25
    def _bm25_index(self, name: str) -> Optional[Dict[str, Any]]:
        coll = self.get_collection(name)
        n = coll.count()
        cached = self._bm25.get(name)
        if cached and cached["count"] == n:
            return cached
        if n == 0:
            return None
        data = coll.get(include=["documents", "metadatas"])
        idx = dict(count=n, ids=data["ids"], docs=data["documents"], metas=data["metadatas"],
                   bm25=BM25([tokenize(d or "") for d in data["documents"]]))
        idx["pos"] = {i: k for k, i in enumerate(idx["ids"])}
        self._bm25[name] = idx
        return idx

    # --------------------------------------------------------------- filters
    @staticmethod
    def _where(conditions: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        clauses = []
        for k, v in conditions.items():
            if v is None:
                continue
            if isinstance(v, (list, tuple, set)):
                v = list(v)
                clauses.append({k: {"$in": v}} if len(v) > 1 else {k: v[0]})
            else:
                clauses.append({k: v})
        if not clauses:
            return None
        return clauses[0] if len(clauses) == 1 else {"$and": clauses}

    @staticmethod
    def _match(meta: Dict[str, Any], conditions: Dict[str, Any]) -> bool:
        for k, v in conditions.items():
            if v is None:
                continue
            allowed = list(v) if isinstance(v, (list, tuple, set)) else [v]
            if meta.get(k) not in allowed:
                return False
        return True

    # -------------------------------------------------------------- searching
    def _search(self, name: str, query: str, top_k: int, conditions: Dict[str, Any], min_sim: float,
                mode: str, rerank: bool) -> List[Dict[str, Any]]:
        coll = self.get_collection(name)
        if coll.count() == 0:
            return []
        qvec = self.embed_query(query)
        pool = max(self.config.candidate_pool, top_k * 3)
        cands: Dict[str, Dict[str, Any]] = {}

        # 1) dense
        try:
            res = coll.query(query_embeddings=[qvec.tolist()], n_results=min(pool, coll.count()),
                             where=self._where(conditions), include=["documents", "metadatas", "distances"])
        except Exception as e:                       # e.g. no document matches the filter
            logger.debug("dense query failed on %s: %s", name, e)
            res = {"ids": [[]], "documents": [[]], "metadatas": [[]], "distances": [[]]}
        for rank, (cid, doc, meta, dist) in enumerate(zip(res["ids"][0], res["documents"][0],
                                                          res["metadatas"][0], res["distances"][0])):
            cands[cid] = dict(id=cid, text=doc, metadata=meta or {}, similarity=1.0 - float(dist),
                              dense_rank=rank + 1, bm25_rank=None)

        # 2) lexical
        if mode == "hybrid":
            idx = self._bm25_index(name)
            if idx:
                scores = idx["bm25"].scores(tokenize(query))
                order = np.argsort(-scores)
                rank = 0
                missing = []
                for i in order:
                    if scores[i] <= 0 or rank >= pool:
                        break
                    if not self._match(idx["metas"][i], conditions):
                        continue
                    rank += 1
                    cid = idx["ids"][i]
                    if cid in cands:
                        cands[cid]["bm25_rank"] = rank
                    else:
                        cands[cid] = dict(id=cid, text=idx["docs"][i], metadata=idx["metas"][i] or {},
                                          similarity=None, dense_rank=None, bm25_rank=rank)
                        missing.append(cid)
                if missing:                           # cosine for lexical-only hits (needed for the gate)
                    got = coll.get(ids=missing, include=["embeddings"])
                    embs = np.asarray(got["embeddings"], dtype=np.float32)
                    for cid, e in zip(got["ids"], embs):
                        n = np.linalg.norm(e) or 1.0
                        cands[cid]["similarity"] = float(np.dot(e / n, qvec))

        # 3) fusion + source priority
        k = self.config.rrf_k
        code_intent = bool(CODE_INTENT_RE.search(query))
        for c in cands.values():
            s = 0.0
            if c["dense_rank"]:
                s += self.config.dense_weight / (k + c["dense_rank"])
            if c["bm25_rank"]:
                s += self.config.bm25_weight / (k + c["bm25_rank"])
            cat = c["metadata"].get("category", "")
            w = SOURCE_WEIGHTS.get(cat, 1.0)
            if cat == "labs" and code_intent:
                w = 1.15
            c["rrf_score"] = s * w

        # 4) gate on cosine similarity
        kept = [c for c in cands.values() if (c["similarity"] or 0.0) >= min_sim]
        kept.sort(key=lambda c: c["rrf_score"], reverse=True)

        # 5) optional cross-encoder re-ranking
        if rerank and kept:
            kept = self._rerank(query, kept[:pool])
        return [self._format(c, name) for c in kept[:top_k]]

    def _rerank(self, query: str, cands: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        try:
            if self._reranker is None:
                from sentence_transformers import CrossEncoder
                self._reranker = CrossEncoder(self.config.reranker_model)
            scores = self._reranker.predict([(query, c["text"][:2000]) for c in cands])
            for c, s in zip(cands, scores):
                c["rerank_score"] = float(1 / (1 + np.exp(-s)))
            return sorted(cands, key=lambda c: c["rerank_score"], reverse=True)
        except Exception as e:
            logger.warning("Re-ranking disabled (%s)", e)
            self.use_reranker = False
            return cands

    @staticmethod
    def _format(c: Dict[str, Any], collection: str) -> Dict[str, Any]:
        m = c["metadata"]
        slide = m.get("slide_num")
        ch = m.get("course_chapter", -1)
        return {
            "id": c["id"],
            "text": c["text"],
            "metadata": m,
            "collection": collection,
            "citation": m.get("citation", m.get("source_file", "")),
            "document": m.get("document", m.get("source_file", "")),
            "source_type": m.get("source_type", ""),
            "category": m.get("category", ""),
            "chapter": ch if isinstance(ch, int) and ch >= 0 else None,
            "slide_num": int(slide) if isinstance(slide, (int, float)) else None,
            "page": m.get("page"),
            "similarity_score": round(float(c["similarity"] or 0.0), 4),
            "rrf_score": round(float(c.get("rrf_score", 0.0)), 6),
            "rerank_score": c.get("rerank_score"),
            "dense_rank": c.get("dense_rank"),
            "bm25_rank": c.get("bm25_rank"),
        }

    # ------------------------------------------------------------ public API
    def retrieve(
        self,
        query: str,
        collection_name: Optional[str] = None,
        top_k: Optional[int] = None,
        chapter: Optional[int] = None,
        chapter_filter: Optional[int] = None,
        category: Optional[Any] = None,
        category_filter: Optional[Any] = None,
        min_similarity: Optional[float] = None,
        mode: str = "hybrid",
        rerank: Optional[bool] = None,
        allow_instructor: bool = False,
        **_: Any,
    ) -> List[Dict[str, Any]]:
        """Search one collection. Returns a list of result dicts sorted by relevance
        (keys: text, citation, document, slide_num, similarity_score, metadata, ...)."""
        name = collection_name or self.collection_name
        if name == EVAL_COLLECTION and not allow_instructor:
            raise PermissionError("instructor_eval_kb holds exam/lab solutions and cannot be searched "
                                  "from student-facing code (pass allow_instructor=True for the grader).")
        if not query or not query.strip():
            return []
        conditions: Dict[str, Any] = {
            "course_chapter": chapter if chapter is not None else chapter_filter,
            "category": category if category is not None else category_filter,
        }
        if name in STUDENT_COLLECTIONS:
            conditions["visibility"] = "student"
        results = self._search(name, query, top_k or self.config.default_top_k, conditions,
                               self.min_similarity if min_similarity is None else min_similarity,
                               mode, self.use_reranker if rerank is None else rerank)
        if name in STUDENT_COLLECTIONS:              # defence in depth: never leak solutions
            results = [r for r in results if r["metadata"].get("visibility") == "student"]
        return results

    def retrieve_hierarchical(
        self,
        query: str,
        primary_k: Optional[int] = None,
        ref_k: Optional[int] = None,
        lecture_top_k: Optional[int] = None,
        reference_top_k: Optional[int] = None,
        chapter: Optional[int] = None,
        categories: Sequence[str] = DEFAULT_TUTOR_CATEGORIES,
        min_similarity: Optional[float] = None,
        mode: str = "hybrid",
        rerank: Optional[bool] = None,
        **_: Any,
    ) -> Dict[str, Any]:
        """Tier 1: course material (slides, labs). Tier 2: textbook & papers.
        instructor_eval_kb is never searched here."""
        t0 = time.time()
        k1 = lecture_top_k or primary_k or 4
        k2 = reference_top_k or ref_k or 2
        primary = self.retrieve(query, LECTURE_COLLECTION, top_k=k1, chapter=chapter,
                                category=list(categories) if categories else None,
                                min_similarity=min_similarity, mode=mode, rerank=rerank)
        reference = self.retrieve(query, REFERENCE_COLLECTION, top_k=k2, chapter=chapter,
                                  min_similarity=min_similarity, mode=mode, rerank=rerank)
        all_results = primary + reference
        return {
            "query": query,
            "primary": primary,
            "reference": reference,
            "all": all_results,
            "citations": [r["citation"] for r in all_results],
            "in_domain": bool(all_results),
            "max_similarity": max((r["similarity_score"] for r in all_results), default=0.0),
            "latency_ms": round((time.time() - t0) * 1000, 1),
        }

    def max_similarity(self, query: str, collections: Sequence[str] = STUDENT_COLLECTIONS) -> float:
        """Best cosine similarity of the query against the student collections (dense only)."""
        best = 0.0
        qvec = self.embed_query(query)
        for name in collections:
            coll = self.get_collection(name)
            if coll.count() == 0:
                continue
            res = coll.query(query_embeddings=[qvec.tolist()], n_results=1,
                             where={"visibility": "student"}, include=["distances"])
            if res["distances"] and res["distances"][0]:
                best = max(best, 1.0 - float(res["distances"][0][0]))
        return best

    def is_in_domain(self, query: str, threshold: Optional[float] = None) -> bool:
        return self.max_similarity(query) >= (self.min_similarity if threshold is None else threshold)

    def build_context(self, chunks: List[Dict[str, Any]], max_chars: Optional[int] = None):
        """Numbered context blocks ("[1] <citation label>\n<text>") within a character budget.
        Returns (context_text, number_of_chunks_used) so citations can be numbered to match."""
        if not chunks:
            return "", 0
        budget = max_chars or self.config.max_context_chars
        parts, used = [], 0
        for i, c in enumerate(chunks, 1):
            body = c["text"].split("\n\n", 1)[1] if c["text"].startswith("[") and "\n\n" in c["text"] else c["text"]
            room = budget - used
            if room < 300:
                break
            if len(body) > room:
                body = body[:room].rsplit("\n", 1)[0] + "\n[…]"
            block = f"[{i}] {c['citation']}\n{body.strip()}"
            parts.append(block)
            used += len(block)
        return "\n\n---\n\n".join(parts), len(parts)

    def format_context_for_prompt(self, chunks: List[Dict[str, Any]], max_chars: Optional[int] = None) -> str:
        return self.build_context(chunks, max_chars)[0]

    def stats(self) -> Dict[str, Any]:
        counts = {n: self.get_collection(n).count() for n in (LECTURE_COLLECTION, REFERENCE_COLLECTION, EVAL_COLLECTION)}
        return {
            "collections": counts,
            "total_chunks": sum(counts.values()),
            "embed_backend": self.manifest.get("embed_backend", self.config.embed_backend),
            "embed_model": self.manifest.get("embed_model", self.config.embed_model),
            "vector_dimension": self.manifest.get("dimension"),
            "built_at": self.manifest.get("built_at"),
            "min_similarity": self.min_similarity,
            "retrieval": "hybrid (dense cosine + BM25, RRF)" + (" + cross-encoder re-rank" if self.use_reranker else ""),
        }

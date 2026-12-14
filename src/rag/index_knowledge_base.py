"""
Build the vector index: chunk every source, embed the chunks and store them in
3 segregated ChromaDB collections.

    nlp_course_kb       slides + student versions of labs + exam questions (no answers)
    reference_kb        Jurafsky & Martin textbook + landmark papers
    instructor_eval_kb  exam solutions with marking schemes + lab solutions (grader only)

Usage (from the project root):
    python -m src.rag.index_knowledge_base                 # full rebuild with the configured model
    python -m src.rag.index_knowledge_base --dry-run       # only chunk + print statistics
    python -m src.rag.index_knowledge_base --backend sentence-transformers --model BAAI/bge-m3

Embeddings are cached on disk (data/chroma_db/embedding_cache/), so an interrupted
run resumes where it stopped and re-indexing after small edits is fast.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

import numpy as np

from src.rag.chunking import Chunk, build_all_chunks, save_chunks
from src.rag.config import EVAL_COLLECTION, LECTURE_COLLECTION, REFERENCE_COLLECTION, RAGConfig, get_config
from src.rag.embeddings import Embedder, get_embedder

ALL_COLLECTIONS = (LECTURE_COLLECTION, REFERENCE_COLLECTION, EVAL_COLLECTION)


class EmbeddingCache:
    """text-hash -> vector, one .npz file per model."""

    def __init__(self, directory: Path, model_name: str):
        safe = "".join(ch if ch.isalnum() else "_" for ch in model_name)
        self.path = directory / f"{safe}.npz"
        self.vectors: Dict[str, np.ndarray] = {}
        if self.path.exists():
            try:
                data = np.load(self.path, allow_pickle=False)
                self.vectors = dict(zip(data["keys"].tolist(), data["vecs"]))
            except Exception:
                self.vectors = {}

    @staticmethod
    def key(text: str) -> str:
        return hashlib.sha1(text.encode("utf-8")).hexdigest()

    def save(self) -> None:
        if not self.vectors:
            return
        self.path.parent.mkdir(parents=True, exist_ok=True)
        keys = np.array(list(self.vectors.keys()))
        vecs = np.vstack(list(self.vectors.values())).astype(np.float32)
        tmp = self.path.with_name(self.path.stem + ".tmp.npz")   # np.savez appends .npz itself
        np.savez(tmp, keys=keys, vecs=vecs)
        tmp.replace(self.path)


def embed_chunks(chunks: Sequence[Chunk], embedder: Embedder, cache: Optional[EmbeddingCache],
                 batch_size: int = 16, verbose: bool = True) -> np.ndarray:
    keys = [EmbeddingCache.key(c.text) for c in chunks]
    todo = [i for i, k in enumerate(keys) if not cache or k not in cache.vectors]
    if verbose:
        print(f"  embedding {len(todo)} new chunks ({len(chunks) - len(todo)} from cache) with {embedder.name}")
    t0 = time.time()
    for n, start in enumerate(range(0, len(todo), batch_size)):
        idx = todo[start:start + batch_size]
        vecs = embedder.embed_documents([chunks[i].text for i in idx])
        for i, v in zip(idx, vecs):
            if cache is not None:
                cache.vectors[keys[i]] = v
            else:
                chunks[i].metadata["_vec"] = v
        if verbose and (n % 10 == 0 or start + batch_size >= len(todo)):
            done = min(start + batch_size, len(todo))
            rate = done / max(time.time() - t0, 1e-6)
            eta = (len(todo) - done) / max(rate, 1e-6)
            print(f"    {done}/{len(todo)}  ({rate:.1f} chunks/s, ~{eta / 60:.1f} min left)", flush=True)
        if cache is not None and n % 20 == 19:
            cache.save()                                  # checkpoint
    if cache is not None:
        cache.save()
        return np.vstack([cache.vectors[k] for k in keys]) if keys else np.zeros((0, 0))
    return np.vstack([c.metadata.pop("_vec") for c in chunks])


def get_client(cfg: RAGConfig):
    import chromadb
    from chromadb.config import Settings
    cfg.chroma_dir.mkdir(parents=True, exist_ok=True)
    return chromadb.PersistentClient(path=str(cfg.chroma_dir), settings=Settings(anonymized_telemetry=False))


def index_all(
    rebuild: bool = True,
    collections: Sequence[str] = ALL_COLLECTIONS,
    cfg: Optional[RAGConfig] = None,
    embedder: Optional[Embedder] = None,
    client: Any = None,
    chunks: Optional[List[Chunk]] = None,
    use_cache: bool = True,
    write_manifest: bool = True,
    verbose: bool = True,
) -> Dict[str, Any]:
    cfg = cfg or get_config()
    t0 = time.time()
    if chunks is None:
        chunks = build_all_chunks(cfg, verbose=verbose)
        save_chunks(chunks, cfg)
    if not chunks:
        raise SystemExit(f"No chunks produced – is the extracted markdown in {cfg.markdown_dir}?")
    embedder = embedder or get_embedder(cfg.embed_backend, cfg.embed_model, host=cfg.ollama_host,
                                        batch_size=cfg.embed_batch_size)
    client = client or get_client(cfg)
    cache = EmbeddingCache(cfg.chroma_dir / "embedding_cache", embedder.name) if use_cache else None

    counts: Dict[str, int] = {}
    dim = None
    for name in collections:
        part = [c for c in chunks if c.collection == name]
        if verbose:
            print(f"\n[{name}] {len(part)} chunks")
        if rebuild:
            try:
                client.delete_collection(name)
            except Exception:
                pass
        coll = client.get_or_create_collection(
            name=name,
            metadata={"hnsw:space": "cosine", "embed_model": embedder.name,
                      "description": {LECTURE_COLLECTION: "slides + student labs + exam questions",
                                      REFERENCE_COLLECTION: "textbook + papers",
                                      EVAL_COLLECTION: "exam & lab solutions (instructor only)"}[name]})
        if not part:
            counts[name] = 0
            continue
        vecs = embed_chunks(part, embedder, cache, batch_size=cfg.embed_batch_size, verbose=verbose)
        dim = int(vecs.shape[1])
        step = 500
        for s in range(0, len(part), step):
            batch = part[s:s + step]
            coll.upsert(ids=[c.id for c in batch], documents=[c.text for c in batch],
                        metadatas=[c.metadata for c in batch], embeddings=vecs[s:s + step].tolist())
        counts[name] = coll.count()
        if verbose:
            print(f"  stored {counts[name]} vectors (dim {dim})")

    if set(collections) != set(ALL_COLLECTIONS) and cfg.manifest_path.exists():   # partial re-index
        try:
            prev = json.loads(cfg.manifest_path.read_text(encoding="utf-8")).get("collections", {})
            counts = {**prev, **counts}
        except Exception:
            pass
    manifest = {
        "embed_backend": embedder.backend,
        "embed_model": embedder.model,
        "dimension": dim,
        "built_at": datetime.now().isoformat(timespec="seconds"),
        "collections": counts,
        "chunking": {"target_chars": cfg.chunk_target_chars, "max_chars": cfg.chunk_max_chars,
                     "overlap_chars": cfg.chunk_overlap_chars},
        "min_similarity": cfg.min_similarity,
        "source_dir": str(cfg.markdown_dir),
    }
    if write_manifest:
        cfg.chroma_dir.mkdir(parents=True, exist_ok=True)
        cfg.manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    if verbose:
        print(f"\nDone in {(time.time() - t0) / 60:.1f} min → {cfg.chroma_dir}")
        print(json.dumps(counts, indent=2))
    return manifest


def main(argv: Optional[List[str]] = None) -> None:
    ap = argparse.ArgumentParser(description="Chunk, embed and index the NLP course knowledge base.")
    ap.add_argument("--dry-run", action="store_true", help="only chunk and print statistics")
    ap.add_argument("--no-rebuild", action="store_true", help="upsert into existing collections")
    ap.add_argument("--only", nargs="+", choices=ALL_COLLECTIONS, help="index only these collections")
    ap.add_argument("--backend", help="ollama | sentence-transformers | hashing")
    ap.add_argument("--model", help="embedding model name")
    ap.add_argument("--no-cache", action="store_true")
    args = ap.parse_args(argv)

    cfg = get_config()
    if args.backend:
        cfg.embed_backend = args.backend
    if args.model:
        cfg.embed_model = args.model
    if args.dry_run:
        chunks = build_all_chunks(cfg)
        paths = save_chunks(chunks, cfg)
        for k, p in paths.items():
            print(f"  wrote {p}")
        return
    try:
        index_all(rebuild=not args.no_rebuild, collections=args.only or ALL_COLLECTIONS, cfg=cfg,
                  use_cache=not args.no_cache)
    except RuntimeError as e:
        print(f"\nERROR: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

"""
Slide chunker (kept for backward compatibility; the logic lives in src/rag/chunking.py).

One chunk per slide with chapter, slide number, title and a ready-made citation.
    python -m src.rag.slide_chunker      → data/processed/chunks/course_chunks.json
"""

import json
from typing import Any, Dict, List

from src.rag.chunking import build_all_chunks
from src.rag.config import LECTURE_COLLECTION, get_config


def chunk_all_slides() -> List[Dict[str, Any]]:
    """All chunks of the student course collection (slides, student labs, exam questions)."""
    cfg = get_config()
    chunks = [c.to_dict() for c in build_all_chunks(cfg, verbose=False) if c.collection == LECTURE_COLLECTION]
    cfg.chunks_dir.mkdir(parents=True, exist_ok=True)
    out = cfg.chunks_dir / "course_chunks.json"
    out.write_text(json.dumps(chunks, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(chunks)} course chunks → {out}")
    return chunks


if __name__ == "__main__":
    chunk_all_slides()

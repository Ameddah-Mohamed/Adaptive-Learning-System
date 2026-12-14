"""
Reference chunker (kept for backward compatibility; the logic lives in src/rag/chunking.py).

Section-aware textbook chunks (chapter, section, page) and paper chunks (section, page).
    python -m src.rag.reference_chunker  → data/processed/chunks/reference_chunks.json
"""

import json
from typing import Any, Dict, List

from src.rag.chunking import build_all_chunks
from src.rag.config import REFERENCE_COLLECTION, get_config


def chunk_reference_materials() -> List[Dict[str, Any]]:
    cfg = get_config()
    chunks = [c.to_dict() for c in build_all_chunks(cfg, verbose=False) if c.collection == REFERENCE_COLLECTION]
    cfg.chunks_dir.mkdir(parents=True, exist_ok=True)
    out = cfg.chunks_dir / "reference_chunks.json"
    out.write_text(json.dumps(chunks, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(chunks)} reference chunks → {out}")
    return chunks


if __name__ == "__main__":
    chunk_reference_materials()

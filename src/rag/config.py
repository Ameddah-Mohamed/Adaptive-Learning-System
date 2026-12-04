"""
Central configuration for the RAG pipeline (chunking, indexing, retrieval).

Every value can be overridden with an environment variable, so the backend,
the CLI tools and the tests all read the same settings:

    RAG_EMBED_BACKEND   ollama | sentence-transformers | hashing   (default: ollama)
    RAG_EMBED_MODEL     e.g. qwen3-embedding:4b, BAAI/bge-m3        (default: qwen3-embedding:4b)
    RAG_MIN_SIMILARITY  cosine threshold for "in syllabus"          (default: 0.55)
    RAG_USE_RERANKER    1 to re-rank candidates with a cross-encoder (default: 0)
    RAG_CHROMA_DIR      where the vector store lives                (default: data/chroma_db)
    OLLAMA_HOST         Ollama server URL                           (default: http://localhost:11434)
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Collection names (kept identical to the rest of the codebase)
LECTURE_COLLECTION = "nlp_course_kb"        # slides + student versions of labs (+ exam questions, no answers)
REFERENCE_COLLECTION = "reference_kb"       # Jurafsky & Martin textbook + landmark papers
EVAL_COLLECTION = "instructor_eval_kb"      # exam solutions/marking + lab solutions: NEVER shown to students

STUDENT_COLLECTIONS = (LECTURE_COLLECTION, REFERENCE_COLLECTION)

# Course chapter numbers follow the team curriculum (frontend/src/lib/curriculum.ts and the
# learner model): 1-11, then 14 (QA, IR & RAG), 18 (constituency parsing), 19 (dependency
# parsing), like the original lecture files. The extracted slide files of those last three decks
# are named "Chapter 12/13/14_...", so slide decks are mapped to the course number by topic
# (works with either file naming). A chat filter on "Chapter 14" must hit the RAG slides.
SLIDE_TOPIC_TO_COURSE_CHAPTER = (
    ("question answering", 14),
    ("context-free grammar", 18),
    ("dependency parsing", 19),
)


def course_chapter_for_slides(number: int, topic: str) -> int:
    """Course chapter of a slide deck from its file number and topic."""
    low = topic.lower()
    for key, chapter in SLIDE_TOPIC_TO_COURSE_CHAPTER:
        if key in low:
            return chapter
    return number


# Course chapter <-> textbook chapter (SLP3, Jan 2026 draft)
COURSE_TO_TEXTBOOK_CHAPTER = {
    1: 1, 2: 2, 3: 3, 5: 4, 6: 5, 7: 6, 8: 13, 9: 8, 10: 7, 11: 9, 14: 11, 18: 18, 19: 19,
}
TEXTBOOK_TO_COURSE_CHAPTER = {v: k for k, v in COURSE_TO_TEXTBOOK_CHAPTER.items()}

# Lab number -> course chapter it practises
LAB_TO_COURSE_CHAPTER = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 8, 8: 9, 9: 10, 10: 14}


def _env_bool(name: str, default: bool) -> bool:
    v = os.environ.get(name)
    return default if v is None else v.strip().lower() in ("1", "true", "yes", "on")


@dataclass
class RAGConfig:
    # --- paths
    project_root: Path = PROJECT_ROOT
    markdown_dir: Path = field(default_factory=lambda: Path(os.environ.get(
        "RAG_MARKDOWN_DIR", PROJECT_ROOT / "data" / "processed" / "markdown")))
    chunks_dir: Path = field(default_factory=lambda: Path(os.environ.get(
        "RAG_CHUNKS_DIR", PROJECT_ROOT / "data" / "processed" / "chunks")))
    chroma_dir: Path = field(default_factory=lambda: Path(os.environ.get(
        "RAG_CHROMA_DIR", PROJECT_ROOT / "data" / "chroma_db")))
    reports_dir: Path = field(default_factory=lambda: Path(os.environ.get(
        "RAG_REPORTS_DIR", PROJECT_ROOT / "reports")))

    # --- embeddings
    embed_backend: str = field(default_factory=lambda: os.environ.get("RAG_EMBED_BACKEND", "ollama"))
    embed_model: str = field(default_factory=lambda: os.environ.get("RAG_EMBED_MODEL", "qwen3-embedding:4b"))
    embed_batch_size: int = field(default_factory=lambda: int(os.environ.get("RAG_EMBED_BATCH", "16")))
    ollama_host: str = field(default_factory=lambda: os.environ.get("OLLAMA_HOST", "http://localhost:11434"))

    # --- chunking (characters; ~4 chars per token)
    chunk_target_chars: int = 1200
    chunk_max_chars: int = 2000
    chunk_overlap_chars: int = 200

    # --- retrieval
    min_similarity: float = field(default_factory=lambda: float(os.environ.get("RAG_MIN_SIMILARITY", "0.55")))
    # 0.55 comes from reports/rag_evaluation.md: in-syllabus questions score >= 0.70, the hardest
    # off-syllabus ("near-miss") questions score <= 0.53, and any threshold in 0.54-0.69 separates them.
    default_top_k: int = 5
    candidate_pool: int = 30          # candidates taken from each retriever before fusion
    rrf_k: int = 60                   # Reciprocal Rank Fusion constant
    dense_weight: float = 1.0
    bm25_weight: float = 0.7
    use_reranker: bool = field(default_factory=lambda: _env_bool("RAG_USE_RERANKER", False))
    reranker_model: str = field(default_factory=lambda: os.environ.get(
        "RAG_RERANKER_MODEL", "BAAI/bge-reranker-base"))
    max_context_chars: int = 7000     # budget for the context given to the LLM

    @property
    def manifest_path(self) -> Path:
        return self.chroma_dir / "rag_manifest.json"


def get_config() -> RAGConfig:
    return RAGConfig()

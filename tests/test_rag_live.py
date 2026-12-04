"""
Live tests against the REAL index (data/chroma_db) with the real embedding model.
Skipped automatically until you have built the index:

    python -m src.rag.index_knowledge_base
    pytest tests/test_rag_live.py -v
"""

import pytest

from src.rag.config import EVAL_COLLECTION, LECTURE_COLLECTION, get_config

cfg = get_config()
pytestmark = pytest.mark.skipif(not cfg.manifest_path.exists(),
                                reason="index not built (run python -m src.rag.index_knowledge_base)")


@pytest.fixture(scope="module")
def retriever():
    from src.rag.retriever import CourseRetriever
    r = CourseRetriever()
    try:
        r.embed_query("test")
    except Exception as e:                      # e.g. Ollama not running
        pytest.skip(f"embedding model unavailable: {e}")
    return r


def test_collections_are_populated(retriever):
    st = retriever.stats()["collections"]
    assert st[LECTURE_COLLECTION] > 500 and st[EVAL_COLLECTION] > 100


@pytest.mark.parametrize("question,chapter", [
    ("Why is the dot product divided by the square root of d_k in attention?", 9),
    ("Explain add-one (Laplace) smoothing for bigram probabilities.", 3),
    ("How does the BPE token learner build its vocabulary?", 2),
    ("How does the CKY algorithm parse a sentence?", 18),
])
def test_in_syllabus_questions_hit_the_right_chapter(retriever, question, chapter):
    h = retriever.retrieve_hierarchical(question, lecture_top_k=3, reference_top_k=2)
    assert h["in_domain"], f"gate rejected an in-syllabus question (best {h['max_similarity']:.3f})"
    assert any(r["chapter"] == chapter for r in h["all"][:3]), [r["citation"] for r in h["all"]]


@pytest.mark.parametrize("question", [
    "What is the capital city of Australia?",
    "Give me a recipe for chocolate chip cookies.",
    "Who won the 2022 FIFA World Cup?",
])
def test_off_syllabus_questions_abstain(retriever, question):
    assert retriever.retrieve_hierarchical(question)["all"] == []


def test_no_solution_leak_on_exam_like_question(retriever):
    h = retriever.retrieve_hierarchical("Compute the add-one smoothed bigram probability for the exam corpus",
                                        min_similarity=0.0)
    assert all(r["metadata"]["visibility"] == "student" for r in h["all"])
    assert all(r["collection"] != EVAL_COLLECTION for r in h["all"])

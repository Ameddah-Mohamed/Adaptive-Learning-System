"""
Offline tests for the RAG pipeline (no Ollama, no model download).

They build a tiny corpus that mimics the real extracted files, index it in a temporary
ChromaDB with the deterministic HashingEmbedder, and check chunking, metadata,
hybrid retrieval, the similarity gate, collection segregation (no solution leaks)
and the tutor agent with a fake LLM.

    pytest tests/test_rag_pipeline.py -v
"""

import json
from pathlib import Path

import pytest

from src.rag.chunking import build_all_chunks, chunk_exam, chunk_lab, chunk_slides, chunk_textbook
from src.rag.config import EVAL_COLLECTION, LECTURE_COLLECTION, REFERENCE_COLLECTION, RAGConfig
from src.rag.embeddings import HashingEmbedder

chromadb = pytest.importorskip("chromadb")

# ---------------------------------------------------------------- mini corpus
SLIDES_LM = """---
Chapter: 03
Topic: Chapter 03 Language Modeling
Source_Type: Lecture_Slides
Linked_File: Chapter 03_Language Modeling.pdf
---

<!-- Page 1 -->

# **Natural Language Processing**

Chapter 3

<!-- Page 2 -->

# Add-one estimation (Laplace smoothing)

- Pretend we saw each word one more time than we did: add one to all the bigram counts.
- MLE estimate: $P_{MLE}(w_i|w_{i-1}) = \\frac{c(w_{i-1},w_i)}{c(w_{i-1})}$
- Add-1 estimate: $P_{Add-1}(w_i|w_{i-1}) = \\frac{c(w_{i-1},w_i)+1}{c(w_{i-1})+V}$

<!-- Page 3 -->

# Perplexity

- Perplexity is the inverse probability of the test set, normalized by the number of words.
- Minimizing perplexity is the same as maximizing probability of the test set.
"""

SLIDES_TR = """---
Chapter: 09
Linked_File: Chapter 09_The Transformer.pdf
---

<!-- Page 1 -->

# Attention definition

- Each token is projected into a query, a key and a value vector.
- The score between a query and a key is their dot product divided by the square root of d_k.
- A softmax over the scores gives the attention weights used to sum the value vectors.

<!-- Page 2 -->

# Positional embeddings

- Self-attention has no notion of word order, so we add a position embedding to each token embedding.
"""

TEXTBOOK = """---
Title: TEXTBOOK
---

<!-- Page 9 -->

# Volume I

<!-- Page 40 -->

# N-gram Language Models

## 3.1 N-Grams

An n-gram is a sequence of n words. A bigram model approximates the probability of a word given all the
previous words by using only the conditional probability of the preceding word. This is the Markov assumption.

<!-- Page 55 -->

### 3.6.1 Laplace Smoothing

The simplest way to do smoothing is to add one to all the n-gram counts, before we normalize them into
probabilities. All the counts that used to be zero will now have a count of 1. This algorithm is called
Laplace smoothing. Laplace smoothing does not perform well enough to be used in modern n-gram models.

## Bibliography

Zipf, G. K. 1949. Human Behavior and the Principle of Least Effort.
"""

LAB = {
    "metadata": {"Lab": "03", "Title": "Lab: N-gram Language Models", "Notebook": "03/Lab3_NLP.ipynb"},
    "student_sections": [{
        "lab": "03", "section": "Exercise 2: Laplace smoothing", "cells": [4],
        "text": "## Exercise 2: Laplace smoothing\n\nImplement add-one smoothing for a bigram model.\n\n"
                "<!-- cell 4 | code -->\n```python\ndef laplace_bigram(counts, unigram, V):\n"
                "    # ... your code here\n```"}],
    "instructor_sections": [{
        "lab": "03", "section": "Exercise 2: Laplace smoothing", "cells": [4],
        "text": "## Exercise 2: Laplace smoothing\n\nImplement add-one smoothing for a bigram model.\n\n"
                "<!-- cell 4 | code -->\n```python\ndef laplace_bigram(counts, unigram, V):\n"
                "    return {bg: (c + 1) / (unigram[bg[0]] + V) for bg, c in counts.items()}  # SECRET_SOLUTION\n```"}],
}

EXAM = {
    "metadata": {"Title": "NLP Midterm 2025-2026", "Exam_Type": "Midterm", "Academic_Year": "2025-2026",
                 "Linked_File": "midterm.pdf"},
    "items": [
        {"item_id": "ex1", "level": "exercise", "label": "Exercise 1", "points": 4.0, "rubric": [],
         "question_md": "**Exercise 1** You are given the corpus: <s> I am Sam </s> <s> Sam I am </s>.", "answer_md": ""},
        {"item_id": "ex1/q1", "level": "question", "label": "Exercise 1 › Question 1", "points": 1.0,
         "rubric": [{"text": "1 pt for the correct fraction", "points": 1.0}],
         "question_md": "1. Compute the add-one smoothed bigram probability P(am | I) for this corpus.",
         "answer_md": "P(am|I) = (2+1)/(2+V) = 3/7  EXAM_ANSWER_KEY"},
    ],
}


@pytest.fixture(scope="module")
def corpus(tmp_path_factory):
    root = tmp_path_factory.mktemp("rag")
    md = root / "markdown"
    (md / "Data_Extracted_Slides").mkdir(parents=True)
    (md / "Data_Extracted_Textbook").mkdir()
    (md / "Data_Extracted_Labs").mkdir()
    (md / "Data_Extracted_Exams").mkdir()
    (md / "Data_Extracted_Slides" / "Chapter 03_Language Modeling_extracted.md").write_text(SLIDES_LM, encoding="utf-8")
    (md / "Data_Extracted_Slides" / "Chapter 09_The Transformer_extracted.md").write_text(SLIDES_TR, encoding="utf-8")
    (md / "Data_Extracted_Textbook" / "TEXTBOOK_extracted.md").write_text(TEXTBOOK, encoding="utf-8")
    (md / "Data_Extracted_Labs" / "Lab03_NLP_structured.json").write_text(json.dumps(LAB), encoding="utf-8")
    (md / "Data_Extracted_Exams" / "midterm_structured.json").write_text(json.dumps(EXAM), encoding="utf-8")
    cfg = RAGConfig(markdown_dir=md, chunks_dir=root / "chunks", chroma_dir=root / "chroma",
                    reports_dir=root / "reports", embed_backend="hashing", embed_model="hashing-1024",
                    min_similarity=0.10)
    return cfg


@pytest.fixture(scope="module")
def index(corpus):
    from src.rag.index_knowledge_base import index_all
    from chromadb.config import Settings
    client = chromadb.PersistentClient(path=str(corpus.chroma_dir), settings=Settings(anonymized_telemetry=False))
    manifest = index_all(cfg=corpus, client=client, embedder=HashingEmbedder(), verbose=False)
    return corpus, client, manifest


@pytest.fixture(scope="module")
def retriever(index):
    from src.rag.retriever import CourseRetriever
    cfg, client, _ = index
    return CourseRetriever(config=cfg, client=client, embedder=HashingEmbedder())


# ------------------------------------------------------------------ chunking
def test_slide_chunks_have_slide_metadata(corpus):
    chunks = chunk_slides(corpus.markdown_dir / "Data_Extracted_Slides" / "Chapter 03_Language Modeling_extracted.md", corpus)
    assert chunks, "no slide chunks"
    for c in chunks:
        assert c.collection == LECTURE_COLLECTION
        assert c.metadata["chapter"] == 3 and c.metadata["visibility"] == "student"
        assert "<!-- Page" not in c.text
        assert c.metadata["citation"].startswith("Chapter 03")
    # the tiny title slide is merged into the next slide instead of becoming its own chunk
    assert chunks[0].metadata["slide_num"] == 1 and chunks[0].metadata["slide_end"] == 2
    assert any("\\frac" in c.text for c in chunks), "LaTeX must be preserved"


def test_textbook_sections_pages_and_bibliography(corpus):
    chunks = chunk_textbook(corpus.markdown_dir / "Data_Extracted_Textbook" / "TEXTBOOK_extracted.md", corpus)
    assert chunks and all(c.collection == REFERENCE_COLLECTION for c in chunks)
    secs = {c.metadata["section"] for c in chunks}
    assert "3.6.1" in secs or "3.1" in secs
    assert all(c.metadata["textbook_chapter"] == 3 for c in chunks)
    assert all(c.metadata["course_chapter"] == 3 for c in chunks)       # textbook ch.3 ↔ course ch.3
    assert not any("Zipf" in c.text for c in chunks), "bibliography must not be indexed"
    laplace = [c for c in chunks if "Laplace" in c.text]
    assert laplace and laplace[0].metadata["page"] == 55


def test_lab_student_and_solution_are_segregated(corpus):
    chunks = chunk_lab(corpus.markdown_dir / "Data_Extracted_Labs" / "Lab03_NLP_structured.json", corpus)
    student = [c for c in chunks if c.collection == LECTURE_COLLECTION]
    solution = [c for c in chunks if c.collection == EVAL_COLLECTION]
    assert student and solution
    assert not any("SECRET_SOLUTION" in c.text for c in student)
    assert any("SECRET_SOLUTION" in c.text for c in solution)
    assert all(c.metadata["visibility"] == "student" for c in student)
    assert all(c.metadata["visibility"] == "instructor" for c in solution)
    assert student[0].metadata["course_chapter"] == 3 and "cell 4" in student[0].metadata["citation"]


def test_exam_answers_only_in_instructor_collection(corpus):
    chunks = chunk_exam(corpus.markdown_dir / "Data_Extracted_Exams" / "midterm_structured.json", corpus)
    student = [c for c in chunks if c.collection == LECTURE_COLLECTION]
    instructor = [c for c in chunks if c.collection == EVAL_COLLECTION]
    assert student and instructor
    assert not any("EXAM_ANSWER_KEY" in c.text for c in student)
    assert any("EXAM_ANSWER_KEY" in c.text and "Marking scheme" in c.text for c in instructor)
    assert any("I am Sam" in c.text for c in student), "question keeps its exercise statement as context"


# ----------------------------------------------------------------- retrieval
def test_index_counts_and_manifest(index):
    cfg, client, manifest = index
    assert manifest["collections"][LECTURE_COLLECTION] > 0
    assert manifest["collections"][REFERENCE_COLLECTION] > 0
    assert manifest["collections"][EVAL_COLLECTION] > 0
    assert manifest["embed_backend"] == "hashing" and manifest["dimension"] == 1024
    assert cfg.manifest_path.exists()
    assert (cfg.chunks_dir / f"{LECTURE_COLLECTION}.jsonl").exists()


def test_retrieves_the_right_slide(retriever):
    res = retriever.retrieve("add one Laplace smoothing bigram counts", top_k=3)
    assert res, "expected results"
    assert res[0]["chapter"] == 3 and res[0]["slide_num"] is not None
    assert res[0]["similarity_score"] >= retriever.min_similarity
    for key in ("text", "citation", "document", "slide_num", "similarity_score", "metadata"):
        assert key in res[0]


def test_chapter_filter(retriever):
    res = retriever.retrieve("query key value dot product softmax", top_k=5, chapter=9)
    assert res and all(r["chapter"] == 9 for r in res)


def test_hierarchical_slides_first_then_textbook(retriever):
    h = retriever.retrieve_hierarchical("Laplace smoothing add one to the counts", lecture_top_k=3, reference_top_k=2)
    assert h["in_domain"] and h["primary"] and h["reference"]
    assert all(r["collection"] == LECTURE_COLLECTION for r in h["primary"])
    assert all(r["collection"] == REFERENCE_COLLECTION for r in h["reference"])
    assert h["all"] == h["primary"] + h["reference"]


def test_off_syllabus_question_is_rejected(retriever):
    q = "chocolate chip cookie recipe with butter and vanilla"
    assert retriever.retrieve_hierarchical(q, min_similarity=0.35)["all"] == []
    assert retriever.is_in_domain(q, threshold=0.35) is False


def test_student_search_never_returns_solutions(retriever):
    for q in ("EXAM_ANSWER_KEY add-one smoothed P(am | I)", "laplace_bigram SECRET_SOLUTION return"):
        h = retriever.retrieve_hierarchical(q, min_similarity=0.0)
        assert all(r["metadata"]["visibility"] == "student" for r in h["all"])
        assert not any("EXAM_ANSWER_KEY" in r["text"] or "SECRET_SOLUTION" in r["text"] for r in h["all"])
    with pytest.raises(PermissionError):
        retriever.retrieve("anything", collection_name=EVAL_COLLECTION)
    graded = retriever.retrieve("add-one smoothed P(am | I)", collection_name=EVAL_COLLECTION,
                                allow_instructor=True, min_similarity=0.0)
    assert any("EXAM_ANSWER_KEY" in r["text"] for r in graded)


def test_dense_only_mode_and_context_formatting(retriever):
    res = retriever.retrieve("positional embeddings word order", top_k=2, mode="dense")
    assert res and all(r["bm25_rank"] is None for r in res)
    ctx = retriever.format_context_for_prompt(res)
    assert "[1] " + res[0]["citation"] in ctx


# ---------------------------------------------------------------- tutor agent
class FakeLLM:
    def __init__(self):
        self.calls = []

    def chat(self, model, messages, stream=False, options=None, **kw):
        self.calls.append(messages)
        text = "Laplace smoothing adds one to every count [1]. As Source [2] shows, it also avoids zeros."
        if stream:
            return iter([{"message": {"content": w + " "}} for w in text.split()])
        return {"message": {"content": "<think>hidden</think>" + text}}


def test_tutor_answers_with_citations(retriever):
    from src.models.tutor_agent import NLPTutorAgent
    llm = FakeLLM()
    agent = NLPTutorAgent(retriever=retriever, llm_client=llm)
    out = agent.answer_question("What is add-one Laplace smoothing for bigrams?")
    assert not out["abstained"] and out["citations"]
    assert "<think>" not in out["answer"]
    sys_prompt, user_prompt = llm.calls[0][0]["content"], llm.calls[0][-1]["content"]
    assert "cite" in sys_prompt.lower()
    assert not any(c["collection"] == EVAL_COLLECTION for c in out["citations"])
    # citations are numbered exactly like the blocks the LLM saw
    assert [c["index"] for c in out["citations"]] == list(range(1, len(out["citations"]) + 1))
    for c in out["citations"]:
        assert f"[{c['index']}] {c['citation']}" in user_prompt
    # "Source [2]" is normalised to "[2]"
    assert "Source [" not in out["answer"] and "[2]" in out["answer"]


def test_clean_answer_normalises_references():
    from src.models.tutor_agent import clean_answer
    assert clean_answer("See Source [3] and [Source 4].") == "See [3] and [4]."
    assert clean_answer("Sources [2] and [5] agree.") == "[2] and [5] agree."
    assert clean_answer("An open-source [7] model") == "An open-source [7] model"
    assert clean_answer("<think>x</think> Done [1]") == "Done [1]"


def test_tutor_abstains_off_syllabus_without_calling_llm(retriever):
    from src.models.tutor_agent import NLPTutorAgent
    retriever.min_similarity = 0.35
    try:
        llm = FakeLLM()
        agent = NLPTutorAgent(retriever=retriever, llm_client=llm)
        out = agent.answer_question("chocolate chip cookie recipe with butter and vanilla")
        assert out["abstained"] and out["citations"] == [] and llm.calls == []
        events = list(agent.stream_answer("chocolate chip cookie recipe with butter and vanilla"))
        assert events[0]["type"] == "citations" and events[0]["abstained"] is True
        assert events[-1]["type"] == "done"
    finally:
        retriever.min_similarity = 0.10


def test_tutor_streaming_and_follow_up_query(retriever):
    from src.models.tutor_agent import NLPTutorAgent
    agent = NLPTutorAgent(retriever=retriever, llm_client=FakeLLM())
    history = [{"role": "user", "content": "What is Laplace smoothing?"},
               {"role": "assistant", "content": "It adds one to every count."}]
    assert "Laplace" in agent.build_retrieval_query("why is it needed?", history)
    events = list(agent.stream_answer("why is it needed?", history=history))
    assert events[0]["type"] == "citations" and events[0]["citations"]
    assert "".join(e["token"] for e in events if e["type"] == "token").strip()


# ------------------------------------------------------- real extracted corpus
REAL_MD = Path(__file__).resolve().parents[1] / "data" / "processed" / "markdown"


@pytest.mark.skipif(not (REAL_MD / "Data_Extracted_Slides").exists(), reason="extracted markdown not present")
def test_real_corpus_chunking():
    cfg = RAGConfig(markdown_dir=REAL_MD)
    chunks = build_all_chunks(cfg, verbose=False)
    by = {}
    for c in chunks:
        by.setdefault(c.metadata["category"], []).append(c)
        assert c.metadata.get("citation") and c.metadata.get("visibility") in ("student", "instructor")
        if c.collection in (LECTURE_COLLECTION, REFERENCE_COLLECTION):
            assert c.metadata["visibility"] == "student"
        else:
            assert c.metadata["visibility"] == "instructor"
    assert len(by.get("lectures", [])) > 300
    assert len(by.get("textbook", [])) > 500
    assert by.get("labs") and by.get("lab_solutions")
    assert not any("Solution:\n" in c.text for c in by.get("exam_questions", []))
    assert len({c.id for c in chunks}) == len(chunks), "chunk ids must be unique"


def test_exam_question_switches_to_guided_mode(retriever):
    """Asking the tutor to solve an exam exercise → guided mode (method, not the answer)."""
    from src.models.tutor_agent import NLPTutorAgent
    llm = FakeLLM()
    agent = NLPTutorAgent(retriever=retriever, llm_client=llm, exam_match_threshold=0.30)
    q = "Compute the add-one smoothed bigram probability P(am | I) for the corpus I am Sam"
    m = agent.match_exam_question(q)
    assert m and m["guided"], m
    out = agent.answer_question(q)
    assert out["guided"] is True and not out["abstained"]
    user_prompt = llm.calls[-1][-1]["content"]
    assert "graded exercise" in user_prompt and "Do NOT solve it" in user_prompt
    assert "EXAM_ANSWER_KEY" not in user_prompt          # the answer key is never in the prompt


def test_concept_question_stays_in_normal_mode(retriever):
    from src.models.tutor_agent import NLPTutorAgent
    llm = FakeLLM()
    agent = NLPTutorAgent(retriever=retriever, llm_client=llm, exam_match_threshold=0.70)
    out = agent.answer_question("Why does the transformer need positional embeddings?")
    assert out["guided"] is False
    assert "graded exercise" not in llm.calls[-1][-1]["content"]


def test_slide_decks_use_the_curriculum_chapter_numbers():
    """The chat page's chapter filter uses 14/18/19 for the last three decks (curriculum.ts)."""
    from src.rag.config import course_chapter_for_slides
    assert course_chapter_for_slides(12, "Question Answering, Information Retrievak and RAG") == 14
    assert course_chapter_for_slides(13, "Context-Free Grammars and Constituency Parsing") == 18
    assert course_chapter_for_slides(14, "Dependency Parsing") == 19
    assert course_chapter_for_slides(14, "Question Answering, Information Retrieval and RAG") == 14
    assert course_chapter_for_slides(9, "The Transformer") == 9


def test_new_off_topic_question_is_not_merged_with_the_previous_one(retriever):
    """Regression: "what is the best pizza recipe" right after a Laplace question was searched
    together with it, passed the gate and got a Laplace answer instead of an abstention."""
    from src.models.tutor_agent import NLPTutorAgent
    history = [{"role": "user", "content": "What is Laplace smoothing?"},
               {"role": "assistant", "content": "It adds one to every count."}]
    q = "what is the best pizza recipe"
    assert NLPTutorAgent.build_retrieval_query(q, history) == q
    assert "Laplace" in NLPTutorAgent.build_retrieval_query("and why?", history)
    assert "Laplace" in NLPTutorAgent.build_retrieval_query("can you give an example?", history)

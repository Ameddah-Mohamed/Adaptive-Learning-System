# RAG system: course retrieval and the AI tutor

Owner: Malak. Code: `src/rag/` and `src/models/tutor_agent.py`. Wired into `backend/app/api/tutor.py` and `backend/app/api/knowledge.py`.

Evaluation results and discussion: `docs/RAG_REPORT.md`.

## 1. What it does

A student asks a question. The tutor finds the most relevant passages in our own course material (slides first, then labs, then the Jurafsky & Martin textbook and the papers). It then asks the LLM to answer **only from those passages**, citing them, e.g. `[Chapter 09 – The Transformer, Slide 29]`. If nothing in the course is similar enough, it says the topic isn't covered instead of guessing. Exam and lab solutions are kept in a separate collection that the tutor can never search.

```
question ──► follow-up rewriting (uses the previous question for "it/this/why…")
         ──► hybrid retrieval in nlp_course_kb (slides, student labs)       ─┐
         ──► hybrid retrieval in reference_kb  (textbook, papers)           ─┤ similarity gate (0.55)
                                                                              ▼
           nothing above threshold → polite "not covered" message (no LLM call)
           otherwise → numbered sources + citation labels → Ollama LLM → streamed answer + citations
```

## 2. Knowledge base: 3 segregated ChromaDB collections

| Collection | Contents | Who can search it |
|---|---|---|
| `nlp_course_kb` | 14 slide decks (1 chunk per slide), **student** versions of the 21 lab notebooks, past-exam **questions** (no answers) | tutor, knowledge explorer |
| `reference_kb` | Jurafsky & Martin SLP3 (section-aware chunks, no bibliography/index), 4 landmark papers | tutor (as enrichment), knowledge explorer |
| `instructor_eval_kb` | exam questions **with solutions and marking schemes**, lab **solution** notebooks | grader only: `retrieve(..., allow_instructor=True)` |

There are three layers of protection against leaking solutions:
1. The data is physically in a different collection.
2. `retrieve()` raises `PermissionError` for `instructor_eval_kb` unless `allow_instructor=True`, and `/api/knowledge/search` returns 403 for it.
3. Every chunk has `visibility = student | instructor`. Student searches filter on it, and the results are checked again before they are returned.

## 3. Design choices (and why)

| Choice | Why |
|---|---|
| **Structure-aware chunking** (`chunking.py`) | One chunk per **slide** gives exact slide citations. Textbook chunks follow **sections** (~1,200 chars, one-paragraph overlap) and carry chapter, section and page. Labs keep a markdown cell **together with its code**. Exam chunks are one per **question**, with the exercise statement as context. `$$…$$` math, code fences and tables are never cut. |
| **Contextual chunk headers** | Each chunk starts with e.g. `[Lecture slides] Chapter 09 – The Transformer \| Slide 29: …`. This improves retrieval for short slides and tells the LLM where the text comes from. |
| **Embeddings: `qwen3-embedding:4b` via Ollama** (default) | It's the model the team already uses, it ranks near the top of the MTEB benchmarks, it's **multilingual** (students may ask in French), and it's instruction-aware: the query gets a retrieval instruction, the documents don't. Alternative backends: `sentence-transformers` (`BAAI/bge-m3`), or `hashing` for tests. |
| **Hybrid retrieval: dense + BM25, fused with RRF** | Dense vectors capture meaning. BM25 catches exact terms that embeddings blur ("Kneser-Ney", "CKY", `d_k`, function names in lab code). Reciprocal Rank Fusion (k = 60) combines the two rankings without needing to calibrate their scores against each other. |
| **Source priority** | Slides weigh 1.0, labs 0.9 (1.15 when the question is about code), exam questions 0.7, textbook 1.0, papers 0.85. This implements "slides first". |
| **Similarity gate (0.55)** | A chunk is used only if its cosine similarity is ≥ the threshold. Off-syllabus questions get no context, so the tutor abstains **deterministically**, without calling the LLM. The plan started at 0.50; the evaluation showed two technical off-syllabus questions (k-means, GANs) scoring 0.52–0.53 against the textbook's speech chapters, while every in-syllabus question scored ≥ 0.70, so the default was raised to 0.55. |
| **Guided mode for exam questions** | Before answering, the tutor compares the question with the exam questions in `nlp_course_kb` (questions only). If it is close to one (≥ 0.78) and asks for a solution, or is a near-copy (≥ 0.84), the model is told to explain the method and let the student work instead of solving it. Thresholds: `TUTOR_EXAM_MATCH`, `TUTOR_EXAM_MATCH_STRONG`. |
| **Course chapter numbers** | Slide decks use the curriculum numbers of the rest of the app (`frontend/src/lib/curriculum.ts`): 1–11, 14 (QA, IR & RAG), 18 (constituency parsing), 19 (dependency parsing). The extracted files of the last three decks are named 12/13/14, so `course_chapter_for_slides()` maps them by topic. |
| **Optional cross-encoder re-ranking** | `RAG_USE_RERANKER=1` re-scores the candidates with `BAAI/bge-reranker-base`. It's off by default for latency on a laptop CPU, and the evaluation shows whether it helps. |
| **Embedding cache + manifest** | Embeddings are cached per model, so an interrupted indexing run resumes where it stopped. `rag_manifest.json` records the model the index was built with, and the retriever always embeds queries with that same model. Mixing models silently breaks retrieval. |

## Voice questions (speech-to-text)

Students can ask the tutor by voice. The mic button in the chat box records the question in the browser (up to 60 s; Esc cancels) and sends the raw audio to `POST /api/tutor/transcribe`. The backend transcribes it locally with **faster-whisper** (`src/speech/transcriber.py`):

- The course vocabulary (BPE, perplexity, Kneser-Ney, CKY, word2vec…) is given to Whisper as an initial prompt, so technical terms are spelled the way the slides spell them. That matters for retrieval, especially for the BM25 keyword search.
- Silence is trimmed (VAD), segments that are not speech are dropped, and an empty or echoed transcript returns a clear "I couldn't hear a question" error.
- The language is detected automatically (English or French), and the multilingual embeddings handle both.

The text is put in the chat box for the student to check, then sent like a typed question. It goes through the same follow-up handling, retrieval, similarity gate, guided mode and tutor model (`settings.DEFAULT_LLM`, or the model chosen in the app). `GET /api/tutor/voice/status` tells the frontend whether voice input is set up.

| Variable | Default | Meaning |
|---|---|---|
| `WHISPER_MODEL` | `small` | `tiny`, `base`, `small`, `medium`, `large-v3`, `distil-large-v3` |
| `WHISPER_DEVICE` | `cpu` | `cpu` or `cuda` |
| `WHISPER_COMPUTE` | `int8` | `int8` on CPU, `float16` on a GPU |
| `WHISPER_LANGUAGE` | auto | force a language, e.g. `en` or `fr` |

```bash
pip install faster-whisper
python -m src.speech.transcriber --download     # download the model once (~460 MB for "small")
python -m src.speech.transcriber question.wav   # transcribe a file from the terminal
```

## 4. How to run it

```bash
pip install -r requirements.txt
ollama pull qwen3-embedding:4b      # embedding model
ollama pull qwen3.5:latest          # tutor LLM (settings.DEFAULT_LLM)

# 1) build the index (chunks → data/processed/chunks/*.jsonl, vectors → data/chroma_db/)
python -m src.rag.index_knowledge_base
python -m src.rag.index_knowledge_base --dry-run        # just chunk + statistics, no embeddings

# 2) look at what the retriever finds (no LLM needed)
python -m src.rag.query "Why do we divide by sqrt(d_k) in attention?"
python -m src.rag.query "Laplace smoothing" --chapter 3 --show-text

# 3) ask the tutor end-to-end in the terminal (streams the answer)
python -m src.models.tutor_agent "What is Laplace smoothing and why do we need it?"

# 4) run the app
python -m uvicorn backend.app.main:app --port 8000      # POST /api/tutor/chat, /api/tutor/chat/stream
```

No GPU, or Ollama is too slow for indexing? Use in-process embeddings instead (remember the same model is then used for queries):
```bash
python -m src.rag.index_knowledge_base --backend sentence-transformers --model BAAI/bge-m3
```

## 5. How to test it

| What | Command | Needs |
|---|---|---|
| Unit + integration tests (tiny corpus, temporary ChromaDB, fake LLM) | `pytest tests/test_rag_pipeline.py -v` | nothing (no model download) |
| Tests on the real index (right chapter, abstention, no solution leaks) | `pytest tests/test_rag_live.py -v` | index built + Ollama running |
| **Retrieval evaluation** (30 questions + 10 off-syllabus + 12 near-miss) | `python -m src.rag.evaluate` (add `--rerank` to compare) | index built |
| Manual inspection | `python -m src.rag.query "…"` | index built |

The evaluation writes `reports/rag_evaluation.md` and `.json` with:
- Hit@1/3/5 and MRR, for dense-only vs hybrid
- the answer rate (in-syllabus questions that pass the gate)
- abstention accuracy (off-syllabus questions rejected)
- near-miss abstention: technical but off-syllabus questions (CNNs, reinforcement learning, SQL, ...), the hardest case for the gate, with each one's score and closest course chunk
- latency
- a recommended threshold and the range of thresholds that work equally well (the safety margin)
- the **failure examples**

This is the material for the report section. The questions are in `data/eval/rag_eval_questions.json`, so add your own there.

## 6. Configuration (environment variables)

| Variable | Default | Meaning |
|---|---|---|
| `RAG_EMBED_BACKEND` | `ollama` | `ollama`, `sentence-transformers` or `hashing` |
| `RAG_EMBED_MODEL` | `qwen3-embedding:4b` | embedding model |
| `RAG_MIN_SIMILARITY` | `0.55` | similarity gate (set it from the evaluation's recommendation) |
| `RAG_USE_RERANKER` | `0` | `1` = cross-encoder re-ranking |
| `RAG_CHROMA_DIR` | `data/chroma_db` | vector store location |
| `OLLAMA_HOST` | `http://localhost:11434` | Ollama server |
| `TUTOR_LLM` | `qwen3.5:latest` | tutor model when used outside the backend |

## 7. Files

```
src/rag/config.py                paths, collection names, chapter mappings, thresholds
src/rag/chunking.py              chunkers for slides, textbook, papers, labs, exams
src/rag/embeddings.py            Ollama / sentence-transformers / hashing embedders
src/rag/bm25.py                  lexical index for hybrid search
src/rag/index_knowledge_base.py  build the 3 collections (+ cache, manifest)
src/rag/retriever.py             CourseRetriever: hybrid, hierarchical, gated, leak-proof
src/rag/evaluate.py              metrics, failure analysis, threshold calibration
src/rag/query.py                 CLI to inspect retrieval
src/models/tutor_agent.py        NLPTutorAgent: grounded answers, streaming, abstention
data/eval/rag_eval_questions.json
tests/test_rag_pipeline.py, tests/test_rag_live.py
```

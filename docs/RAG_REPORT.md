# RAG and the AI tutor: design and results

Owner: Malak Meliani. Code: `src/rag/` and `src/models/tutor_agent.py`, served by `backend/app/api/tutor.py` and `backend/app/api/knowledge.py`. The full technical description is in `docs/RAG_SYSTEM.md`; the raw evaluation output is in `reports/rag_evaluation.md` and `reports/rag_evaluation.json`.

## Summary

The tutor answers students from our own course material and cites the slide or textbook section behind each statement. If a question is outside the syllabus, it says so instead of guessing, and it never calls the language model in that case. Exam and lab solutions live in a separate collection that student-facing code cannot search, and when a student asks the tutor to solve an exam exercise, it explains the method instead of giving the answer.

On a 52-question evaluation set, the right chapter was among the top 5 results for all 30 in-syllabus questions (Hit@1 90%, MRR 0.936). At the chosen similarity threshold of 0.55, the tutor answered all 30 in-syllabus questions and rejected all 22 off-syllabus ones, including 12 technical "near-miss" questions from other areas of AI and computer science.

## 1. Knowledge base

### Sources and extraction

| Source | What was extracted |
|---|---|
| 14 lecture slide decks | One section per slide, formulas in LaTeX |
| Jurafsky & Martin, *Speech and Language Processing* (3rd ed. draft) | Full text with chapter, section and page numbers; bibliography and index removed |
| 4 papers (word2vec, Transformer, BERT, LoRA) | Paragraphs with page numbers; reference lists removed |
| 21 lab notebooks | Markdown and code cells, split into a student version and a solution version |
| 4 past exams and 1 quiz | One item per question with its marks; questions, answers and marking schemes separated |

The PDFs were converted with marker-pdf using LLM-assisted OCR so that formulas come out as LaTeX. For exams, the text colour was used to separate questions (black), answers (blue) and marks (red).

### Three segregated collections

| Collection | Contents | Chunks | Who can search it |
|---|---|---:|---|
| `nlp_course_kb` | Slides (829), student versions of the labs (362), exam **questions** without answers (191) | 1,382 | Tutor, knowledge explorer |
| `reference_kb` | Textbook (1,299), papers (101) | 1,400 | Tutor, knowledge explorer |
| `instructor_eval_kb` | Exam questions **with** solutions and marking schemes (248), lab solutions (487) | 735 | Grader only |
| **Total** | | **3,517** | |

Chunks are embedded with `qwen3-embedding:4b` (2,560 dimensions, multilingual) through Ollama and stored in ChromaDB with cosine distance. Building the full index took 22.9 minutes on a laptop. Embeddings are cached, so later rebuilds only embed changed chunks: the rebuild after the chapter renumbering re-embedded 141 slide chunks and took 0.8 minutes.

### Chunking

Chunks follow the structure of each source rather than a fixed length, so every chunk can be cited precisely:

- **Slides:** one chunk per slide. Very short title or divider slides are merged into the next slide.
- **Textbook:** chunks follow sections (about 1,200 characters, with one paragraph of overlap) and keep the chapter, section and page.
- **Labs:** each markdown cell stays together with the code that follows it.
- **Exams:** one chunk per question, with the exercise statement added as context.
- Display math, code blocks and tables are never cut in the middle.
- Every chunk starts with a short header, for example `[Lecture slides] Chapter 09 – The Transformer | Slide 29: …`. This helps retrieval for short slides and tells the model where the text comes from.

## 2. Retrieval

For each question, the retriever:

1. **Rewrites follow-ups.** Short questions or questions with "it", "this", "why"… are searched together with the student's previous question.
2. **Searches two ways.** A dense search (embeddings) finds passages with the same meaning; a BM25 keyword search catches exact terms that embeddings blur, such as "CKY", `d_k` or function names in lab code. The two rankings are combined with Reciprocal Rank Fusion (k = 60).
3. **Prefers slides.** Source weights put the slides first, then labs (weighted up when the question is about code), then the textbook and papers. The tutor receives up to 4 chunks from `nlp_course_kb` and 2 from `reference_kb`.
4. **Applies the similarity gate.** A chunk is used only if its cosine similarity with the question is at least 0.55. If no chunk passes, the question is treated as off-syllabus.

Slide chapters are numbered as in the course curriculum used by the rest of the app (1–11, 14 QA and RAG, 18 constituency parsing, 19 dependency parsing), so the chat page's chapter filter and the citations use the same numbers.

## 3. Tutor agent

- **Model:** `qwen3.5:latest` through Ollama, temperature 0.2, with an 8,192-token context window and a 1,500-token answer limit.
- **Grounding and citations:** the model receives the chunks numbered `[1]`, `[2]`… and must answer only from them, citing those numbers. The app turns each number into a clickable source showing the slide or textbook section.
- **Answer style:** concise by default (about 120–300 words), intuition before formulas, all maths in LaTeX, code in Python blocks. The model is told not to show scratch work or self-corrections.
- **Abstention:** if retrieval returns nothing above the threshold, the tutor replies with a fixed "not covered in the course" message without calling the model.
- **Streaming:** `/api/tutor/chat/stream` sends the sources first, then the answer token by token, then an end event. Each exchange is saved, and the last 6 messages are used for follow-up questions.
- **Protecting exam solutions:**
  1. Solutions are stored only in `instructor_eval_kb`.
  2. Searching that collection without `allow_instructor=True` raises an error, and the knowledge-search API refuses it (HTTP 403).
  3. Every chunk is tagged `student` or `instructor`, and student searches are filtered and re-checked on that tag.
  4. **Guided mode:** before answering, the tutor compares the question with the exam questions in the index (questions only, never answers). If it is close to one (similarity ≥ 0.78) and asks for a solution ("give me", "compute", "top 5"…), or is a near-copy (≥ 0.84), the tutor explains the method, walks through a worked example from the slides if one exists, computes nothing on the student's data, and asks the student to try the first step.

## 4. Evaluation

### Setup

- **30 in-syllabus questions** covering 13 of the 14 chapters plus one lab question. A result counts as relevant if it belongs to an expected chapter: its slides, the matching textbook chapter, or the matching lab.
- **10 clearly off-syllabus questions** (cooking, sport, geography…).
- **12 near-miss questions**: technical but outside the course (CNN pooling, YOLO, GANs, diffusion models, Q-learning, k-means, random forests, SVM kernels, SQL joins, ARIMA, Kubernetes, processes vs threads).

Metrics:

- **Hit@k:** the share of questions with a relevant chunk in the top k.
- **MRR:** the mean reciprocal rank of the first relevant chunk.
- **Answer rate:** the share of in-syllabus questions that pass the gate.
- **Abstention rate:** the share of off-syllabus questions that the gate rejects.

Ranking is measured without the gate, so that it is not hidden by abstention. The evaluation compares dense-only retrieval with hybrid retrieval.

### Results (run of 4 December 2026)

| Retrieval | Hit@1 | Hit@3 | Hit@5 | MRR | Answer rate | Abstention (clear) | Abstention (near-miss) | Mean latency |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Dense only | 90% | 97% | 100% | 0.934 | 100% | 100% | 100% | 477 ms |
| **Hybrid (used)** | 90% | 97% | 100% | **0.936** | 100% | 100% | 100% | **75 ms** |

Hybrid retrieval is as accurate as dense retrieval, with a slightly better MRR. Its lower latency mostly reflects the run order: dense ran first, while the embedding model was still warming up. The accuracy figures are identical to an earlier run on 29 November, made before the chapter renumbering.

### Choosing the threshold

- The best match of every in-syllabus question scored at least **0.698** (median 0.805).
- The best match of every off-syllabus question, clear or near-miss, scored at most **0.532** (median 0.416).
- Any threshold from **0.54 to 0.69** separates the two groups perfectly on this set.

The project plan started with 0.50. At 0.50, two near-miss questions passed the gate:

- the **k-means** question (0.532), which matched a k-means section in the textbook's speech recognition chapter;
- the **GAN** question (0.522), which matched the audio-generation section of the text-to-speech chapter.

Neither chapter is part of the course. The threshold was raised to **0.55**: just above the hardest off-syllabus question, while leaving about 0.15 of margin for real student questions, which are usually shorter and vaguer than our test questions and score lower.

### Failure examples

No in-syllabus question failed at Hit@5. Three questions had the right chapter in the top 5 but not first:

| Question | Expected | Ranked first instead | Rank of expected | Diagnosis |
|---|---|---|---:|---|
| How is perplexity computed and why is a lower perplexity better? | Ch. 3 (n-grams) | Textbook Ch. 7 §7.6.1 *Perplexity* (LLMs) | 3 | Correct content; perplexity is taught for both n-gram models and LLMs. A labelling limitation, not an error. |
| How are precision, recall and the F1 score defined? | Ch. 4 / Ch. 14 | Textbook Ch. 4 §4.9 *Precision, Recall, F-measure* | 2 | Correct content; in this textbook edition the topic sits in the logistic regression chapter. A labelling limitation. |
| What is binary multinomial naive Bayes and why is it used for sentiment analysis? | Ch. 4 | Logistic regression sections (similarity 0.59) | 4 | A real ranking weakness: the keyword search matched "multinomial" in "multinomial logistic regression" and pushed those chunks above the right one (similarity 0.80). |

### End-to-end tutor checks

| Question | Observed behaviour |
|---|---|
| "What is Laplace smoothing?" | Correct, concise answer with the MLE and add-one formulas in LaTeX, citing slides from Chapter 3 and textbook §3.6.1. |
| "What is the best pizza recipe?" | Fixed "not covered" message, no sources, no model call. |
| "Give me the top 5 BPE merges for the corpus *low low lower new lower*" (an exam question) | Matched the 2025–26 midterm question at 0.86, so guided mode: the method with citations and an invitation to do the first merge, without computing any merges. |
| "How does the BPE token learner build its vocabulary?" | Closest exam question at 0.68, so normal mode: a full explanation of the algorithm. |
| "How do I compute Laplace smoothing for bigrams?" | Closest exam question at 0.77, so normal mode despite the word "compute": formula, explanation and a short Python function. |
| Streaming: "Why do we divide by sqrt(d_k) in attention?" | Sources arrived first, then the answer token by token, then the end event. LaTeX survived token splitting. |
| `/api/tutor/chat`: "And what about multi-head attention?" | Grounded answer with 5 sources from the Chapter 9 slides and the textbook. |

Before guided mode existed, the tutor tried to solve the BPE exam question outright. It produced counting errors, visible self-corrections ("Wait…") and a reply cut off by the default context window. This led to three changes: guided mode, the no-scratch-work rule, and the larger context window.

Automated tests cover chunking, collection segregation, the similarity gate, citations, streaming, follow-up questions, guided mode and solution leaks. They run offline on a small synthetic corpus (`tests/test_rag_pipeline.py`) and against the real index (`tests/test_rag_live.py`).

## 5. Limitations and future work

- **Coarse relevance labels.** Questions are labelled by chapter, and several topics are taught in more than one chapter, which understates Hit@1. Passage-level labels would give a finer measure.
- **Clean test questions.** We wrote the 52 questions ourselves; real student questions will be shorter, vaguer and sometimes in French. The answer rate should be re-measured on logged student questions.
- **Answer quality was checked by hand only.** There is no automatic faithfulness metric yet (for example, checking that every cited source supports its sentence).
- **The local model is weak at arithmetic** and sometimes words things loosely (for example, calling saturated softmax a "vanishing gradient problem"). Guided mode avoids arithmetic on exam data, but worked examples elsewhere can still contain mistakes.
- **Keyword bias.** BM25 can over-reward a shared word, as in the naive Bayes question. A cross-encoder re-ranker is implemented (`RAG_USE_RERANKER=1`) but was not evaluated, to keep latency low on a laptop.
- **Guided-mode thresholds come from a few examples** (exam question 0.86, concept questions 0.68–0.77), and the check only recognises exam questions that are in the index.
- **The threshold depends on the embedding model.** If the model changes, `python -m src.rag.evaluate` must be re-run to find the new safe range.
- **Latency.** Warm retrieval is fast (75 ms on average for hybrid retrieval in the last run), but the first question after start-up took about 4.7 s while the models loaded; answer generation time is dominated by the language model.

## 6. How to reproduce

```bash
ollama pull qwen3-embedding:4b
ollama pull qwen3.5:latest
python -m src.rag.index_knowledge_base           # chunks + vectors
python -m src.rag.evaluate                       # writes reports/rag_evaluation.md and .json
python -m pytest tests/test_rag_pipeline.py tests/test_rag_live.py -v
python -m src.models.tutor_agent "What is Laplace smoothing?"
```

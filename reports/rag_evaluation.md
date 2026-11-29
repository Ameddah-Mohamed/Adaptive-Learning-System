# RAG retrieval evaluation (2026-11-29T21:15:15)

- Embeddings: `ollama:qwen3-embedding:4b` (dim 2560)
- Index: {'nlp_course_kb': 1382, 'reference_kb': 1400, 'instructor_eval_kb': 735}
- Similarity threshold (gate): **0.55**

| Retrieval | Hit@1 | Hit@3 | Hit@5 | MRR | Answer rate (in-syllabus) | Abstention (off-syllabus) | Abstention (near-miss) | Latency |
|---|---|---|---|---|---|---|---|---|
| dense | 90% | 97% | 100% | 0.934 | 100% | 100% | 100% | 611 ms |
| hybrid | 90% | 97% | 100% | 0.936 | 100% | 100% | 100% | 276 ms |

## Threshold calibration
- In-syllabus top similarity: min 0.698, median 0.805
- Off-syllabus top similarity (clear + near-miss): median 0.416, max 0.532
- Lowest best threshold: **0.54** (balanced accuracy 100%). Set it with `RAG_MIN_SIMILARITY`.
- Every threshold from **0.54 to 0.69** gives the same accuracy (safety margin).

## Near-miss questions (hybrid, gate 0.55)

12 of 12 correctly rejected.

| id | Topic | Top similarity | Decision | Closest course chunk |
|---|---|---|---|---|
| nm04 | unsupervised learning | 0.532 | abstain ✅ | Jurafsky & Martin (SLP3), Ch. 15 Automatic Speech Recognition, §15.4.3 K-means clustering, p. 362 |
| nm07 | generative vision models | 0.522 | abstain ✅ | Jurafsky & Martin (SLP3), Ch. 16 Text-to-Speech, §16.2.4 Training the ENCODEC model of audio tokens, p. 380 |
| nm01 | computer vision | 0.493 | abstain ✅ | Chapter 07 – Neural Networks, Slide 44 |
| nm05 | classical ML | 0.450 | abstain ✅ | Jurafsky & Martin (SLP3), Ch. 4 Logistic Regression, Historical Notes, p. 103 |
| nm10 | classical ML | 0.436 | abstain ✅ | Chapter 07 – Neural Networks, Slides 19-20 |
| nm02 | reinforcement learning | 0.420 | abstain ✅ | Jurafsky & Martin (SLP3), Ch. 10 Post-training: Instruction Tuning, Alignment, and Test-Time Compute, §10.3 LLM Alignment via Preference-Based Learning, p. 236 |
| nm08 | generative vision models | 0.412 | abstain ✅ | Jurafsky & Martin (SLP3), Ch. 9 Masked Language Models, §9.2 Training Bidirectional Encoders, p. 210 |
| nm06 | computer vision | 0.385 | abstain ✅ | Chapter 07 – Neural Networks, Slide 7 |
| nm12 | operating systems | 0.372 | abstain ✅ | Chapter 10 – Large Language Models, Slide 35 |
| nm09 | time series | 0.354 | abstain ✅ | Jurafsky & Martin (SLP3), Ch. 4 Logistic Regression, §4.6.2 The Stochastic Gradient Descent Algorithm, p. 84 |
| nm11 | DevOps | 0.331 | abstain ✅ | Chapter 10 – Large Language Models, Slide 23 |
| nm03 | databases | 0.323 | abstain ✅ | Jurafsky & Martin (SLP3), Ch. 20 Information Extraction: Relations, Events, and Time, Information Extraction: Relations, Events, and Time, p. 463 |

## Failure examples (hybrid, no relevant chunk in top 5)

None 🎉
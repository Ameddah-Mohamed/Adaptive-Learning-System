id: v3-amani-CONCEPT-LLM-28
answer_sha256: 4416b324b19f2816ab6781d32be639ccd91fd090fd68afbb0c46e4cd17c40741
reviewer: malak
date: 2026-12-27
decision: fix
checked_pages: ch10 p62, ch12 p4,5,6
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Restored falsehoods as on p62; training cutoff distinguished from release; no universal claim about hedging.

# Question and answer: shown/v3-amani-CONCEPT-LLM-28.txt

=== corrected_answer ===
**Definition.** An LLM hallucinates when it produces text that is fluent and confident but false, such as invented facts or policies.

**Examples from the slides:**

- Air Canada lost a court case after its chatbot invented fake policies for a customer. The airline argued that the chatbot itself was liable; the court disagreed.
- Headlines warn that chatbots may hallucinate more often than many people realise, and that people have little protection when an AI creates and spreads falsehoods about them.

**Why it happens.** The slides on harms don't analyse the causes, but the question-answering chapter of the course gives the main reasons:

1. When an LLM is simply prompted with a question, it answers from what is encoded in its parameters, and it can make up an answer that sounds reasonable. Nothing checks the answer against a source.
2. LLMs aren't well calibrated: their confidence does not reliably match the chance of being right, so a hallucinated answer can sound just as sure as a correct one. Confidence is not a reliable warning sign.
3. A static LLM knows nothing from after its **training cutoff**, the date when its training data was collected, which comes before the model is released. Questions about events after the cutoff are especially risky.

**How often?** On questions about legal cases, Dahl et al. (2024) found that LLMs hallucinated 69% to 88% of the time.

**Mitigation.** Retrieval-augmented generation (RAG), covered in the question-answering chapter: the system retrieves relevant documents and conditions the answer on them. The answer is then grounded in a curated collection, and the system can show the passage it came from, so users can check it.

**Summary:** hallucination is fluent but false output; it comes from answering without a source and without calibrated confidence, and RAG is the main mitigation in the course.

id: v3-amani-CONCEPT-QA-36
answer_sha256: 2510861b3e3d9301d2dd9624fe84529f0530e62d25b8d44a6d2651232ee10b1d
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch12 p30,31,44,45
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: The averaging over queries was missing for both measures; added both formulas and a two-query worked example.

# Question and answer: shown/v3-amani-CONCEPT-QA-36.txt

=== corrected_answer ===
Both measures evaluate ranked results, and both are means: a score for each query, averaged over all the queries.

**Mean average precision (MAP).**

1. For one query, go down the ranked list and note the precision at each rank where a relevant document appears.
2. Average these precisions: $AP = \frac{1}{|R_r|} \sum_{d \in R_r} \text{Precision}_r(d)$, where $R_r$ is the set of relevant documents at or above the cutoff r.
3. Average AP over the queries: $MAP = \frac{1}{|Q|} \sum_{q \in Q} AP(q)$.

Every relevant document that is found counts.

**Mean reciprocal rank (MRR).**

1. For one question, find the rank of the first correct answer. The score is 1 / rank, or 0 if there is no correct answer.
2. Average over the questions: $MRR = \frac{1}{|Q|} \sum_{i=1}^{|Q|} \frac{1}{rank_i}$. Some versions ignore the questions with a score of 0.

Only the first correct answer counts.

**Worked example with two queries.**

- Query 1: relevant items at ranks 2 and 3.
- Query 2: relevant items at ranks 1 and 4.

AP of query 1: the precision is $1/2$ at rank 2 and $2/3$ at rank 3. Sum: $1/2 + 2/3 \approx 1.167$. AP $\approx 1.167 / 2 \approx 0.583$.

AP of query 2: the precision is $1/1 = 1$ at rank 1 and $2/4 = 0.5$ at rank 4. Sum: $1 + 0.5 = 1.5$. AP $= 1.5 / 2 = 0.75$.

MAP: $0.583 + 0.75 = 1.333$, then $1.333 / 2 \approx 0.667$.

Reciprocal rank of query 1: the first correct item is at rank 2, so $1/2 = 0.5$. Query 2: rank 1, so $1/1 = 1$.

MRR: $0.5 + 1 = 1.5$, then $1.5 / 2 = 0.75$.

Check: both values lie between 0 and 1. MRR is higher here because it ignores the relevant item that query 2 placed at rank 4, while MAP is pulled down by it.

**When to use which.**

- **MAP** for ranked retrieval where the user needs all the relevant documents, since every relevant document affects the score.
- **MRR** for systems that return a short ranked list of answers or passages for each question, as in QA, where what matters is how high the first correct answer is.

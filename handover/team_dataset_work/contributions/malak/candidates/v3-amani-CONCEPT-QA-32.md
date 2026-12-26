id: v3-amani-CONCEPT-QA-32
answer_sha256: d7b8fdad2bd07a74e6665defbd673abeebde944e3410e54c76ea02b409ab4f7d
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch12 p42,44
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Token F1 described but never computed; added a fully worked example; unsupported normalisation remark removed.

# Question and answer: shown/v3-amani-CONCEPT-QA-32.txt

=== corrected_answer ===
The slides give the rule: the choice depends on the **type of question**.

**Exact match (EM), for multiple-choice questions.**

- EM is the percentage of predicted answers that match the gold answer exactly.
- With a fixed set of options (A, B, C, D), as in MMLU, an answer is simply right or wrong, so all-or-nothing scoring fits.

**Token F1, for free-text answers**, as in Natural Questions.

- Treat the prediction and the gold answer as bags of tokens.
- Precision = shared tokens / tokens in the prediction; recall = shared tokens / tokens in the gold answer.
- Compute F1 for each question, then average over all the questions.
- This roughly measures the partial overlap, so an answer that is nearly right gets partial credit.

**Worked example.** Gold answer: *Charles Darwin*. Prediction: *Charles Darwin in 1859*.

- Exact match: the strings differ, so EM = 0 for this question.
- Shared tokens: *Charles* and *Darwin*, so 2.
- Precision: 2 shared out of 4 predicted tokens, $2 / 4 = 0.5$.
- Recall: 2 shared out of 2 gold tokens, $2 / 2 = 1$.
- $F_1 = \frac{2PR}{P + R} = \frac{2 \times 0.5 \times 1}{0.5 + 1}$
- Numerator: $2 \times 0.5 \times 1 = 1$. Denominator: $0.5 + 1 = 1.5$.
- $F_1 = 1 / 1.5 \approx 0.667$

Check: F1 lies between precision and recall, as expected. EM gives no credit for this answer, while token F1 gives it 0.667.

**Third technique:** when the system returns a ranked list of answers, mean reciprocal rank (MRR) is used.

| | Exact match | Token F1 |
|---|---|---|
| Credit | all or nothing | partial |
| Used for | multiple-choice questions | free-text answers |

id: v3-amani-CONCEPT-TXT-10
answer_sha256: 2eea6ebfd0442a47f7387456040d2a7e939badcfb83cd692c473b2a4198590c6
reviewer: malak
date: 2026-12-27
decision: fix
checked_pages: ch02 p12,13,14, ch04 p56
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Precision now defined as TP/(TP+FP), distinct from accuracy; trade-off qualified with a pattern that improves both; worked example added.

# Question and answer: shown/v3-amani-CONCEPT-TXT-10.txt

=== corrected_answer ===
The slides call these **two antagonistic efforts** that a pattern-writer has to balance. Both are defined from two kinds of error.

**Recall: did we find everything we should?** Raising recall means **minimising false negatives**, the strings we should have matched but missed.

- `[tT]he` has higher recall than `the`, because it also finds *The* at the start of a sentence.

**Precision: is what we matched correct?** Raising precision means **minimising false positives**, the strings we matched but should not have.

- `\W[tT]he\W` has higher precision than `[tT]he`, because it no longer matches the *the* inside *other* or *there*.

**As formulas**, with TP the correct matches, FP the false positives and FN the false negatives:

- precision = TP / (TP + FP)
- recall = TP / (TP + FN)

Precision is not the same as accuracy: it only looks at what the pattern matched, and ignores everything the pattern correctly left alone.

**Why they often pull against each other.** Making a pattern more general usually catches more true cases but also more wrong ones, so recall rises while precision may fall. Making it more specific usually removes wrong matches but may lose true ones. For example, `\W[tT]he\W` misses a *the* at the very start or end of a line, where no non-letter character surrounds it.

**But not always.** A better pattern can improve both at once. Compared with `the`, the pattern `(^|\W)[tT]he(\W|$)` finds *The*, which raises recall, and no longer matches *other* or *there*, which raises precision. So the trade-off is a tendency to watch for, not a law.

**Worked example.** A text contains 10 real occurrences of *the*, and a pattern returns 12 matches, of which 9 are real.

- TP = 9, FP = 12 − 9 = 3, FN = 10 − 9 = 1
- precision = 9 / (9 + 3) = 9 / 12 = 0.75
- recall = 9 / (9 + 1) = 9 / 10 = 0.9

Check: both lie between 0 and 1, and recall is higher because only 1 real occurrence was missed, while 3 matches were wrong.

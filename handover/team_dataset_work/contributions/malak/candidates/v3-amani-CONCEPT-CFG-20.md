id: v3-amani-CONCEPT-CFG-20
answer_sha256: 99860cc701738de6c48bbe0e43647ca5c8afdcf100883db3d463fb16765b371c
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch13 p37,52
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Exponential growth claim is not on the slides and the CKY sentence contradicted p52, which says CKY enumerates all parses; both corrected.

# Question and answer: shown/v3-amani-CONCEPT-CFG-20.txt

=== corrected_answer ===
**Definition.** Coordination ambiguity arises when phrases are conjoined by a conjunction like *and*, and it is unclear which constituents are being coordinated.

**Example: *old men and women*.** There are two bracketings:

1. **[old [men and women]]**: *old* applies to the coordinated phrase *men and women*, so both the men and the women are old.
2. **[old men] and [women]**: *old* applies only to *men*, and nothing is said about the women's age.

**How to see it.** Ask what *and* joins. In 1, it joins *men* and *women*, and the adjective sits outside the coordination. In 2, it joins *old men* and *women*.

**Why it matters for parsing.** Both bracketings are grammatical, so the grammar assigns two parses and cannot choose. More generally, naturally occurring sentences have many grammatically correct but semantically unreasonable parses, a challenging problem that affects all parsers.

**How the course handles it:**

- The CKY algorithm is designed to handle structural ambiguities efficiently. It finds all the possible parses, but it does not say which one is correct.
- Neural extensions of CKY then score the constituents to choose a single parse: this is syntactic disambiguation.

**Summary:** the conjunction can join different constituents, which gives different trees and different meanings. CKY finds all the trees, and a neural model chooses one.

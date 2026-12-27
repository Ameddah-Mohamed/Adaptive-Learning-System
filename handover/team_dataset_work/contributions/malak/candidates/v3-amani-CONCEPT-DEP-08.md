id: v3-amani-CONCEPT-DEP-08
answer_sha256: c181e411fd7a2c8dbf0186745534915e3ebca6dbde84ead84a37e647259f749c
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch14 p7,8
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: The proper-tree justification was wrong reasoning and is removed; conj and cc example matches p8.

# Question and answer: shown/v3-amani-CONCEPT-DEP-08.txt

=== corrected_answer ===
**The two relations**, from Universal Dependencies:

- **conj** (conjunct) links the coordinated elements;
- **cc** (coordinating conjunction) attaches the conjunction word.

**Example from the slides: *We flew to Denver and drove to Steamboat*.**

- *flew* → *drove* (**conj**): the second conjunct depends on the first, so the first conjunct is the head of the coordination.
- *drove* → *and* (**cc**): the conjunction attaches to the conjunct that follows it.

**The rest of the sentence**, in the same analysis:

- the shared subject attaches to the first conjunct: *flew* → *We* (nsubj);
- each verb keeps its own modifiers: *flew* → *Denver* and *drove* → *Steamboat*, each with *to* attached by **case**.

**Noun coordination works the same way:** in *flights to Denver and Boston*, *Denver* → *Boston* (conj) and *Boston* → *and* (cc).

**A limitation:** in *old men and women*, if *old* is attached to *men*, the tree alone does not show whether *old* also applies to *women*. This is the coordination ambiguity also seen in constituency parsing.

**Summary:** the first conjunct is the head, later conjuncts hang from it with conj, and each conjunction hangs from the conjunct after it with cc.

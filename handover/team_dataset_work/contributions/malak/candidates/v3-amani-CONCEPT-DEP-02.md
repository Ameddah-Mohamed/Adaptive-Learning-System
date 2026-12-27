id: v3-amani-CONCEPT-DEP-02
answer_sha256: a193c6e2db548f69f2fc86db1a8651078534afabcff2602976db86451921665b
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch14 p2
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Third reason and language list are not in the course; kept and explained the two reasons given on p2.

# Question and answer: shown/v3-amani-CONCEPT-DEP-02.txt

=== corrected_answer ===
The slides give **two reasons**.

**1. Relations are a good proxy for meaning.** A dependency arc links a word directly to the words that depend on it, labelled with their grammatical function. In *United canceled the flight*, the arcs canceled → United (nsubj) and canceled → flight (obj) say directly who canceled what. In a constituency tree, the same information is only implicit in where each NP sits in the tree.

**2. They can deal with relatively free word order.** In languages where words can appear in many orders, the phrases of a constituency analysis appear in different orders too. A dependency analysis records the same arc, for example from the verb to its subject, wherever the subject appears: the relation does not depend on the position.

**Summary:** dependency structures show who did what to whom directly, and they stay the same when the word order changes. These are the two reasons the slides give for dependency grammars being more common than constituency grammars in NLP today.

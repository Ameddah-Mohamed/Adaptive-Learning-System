id: v3-amani-CONCEPT-CFG-30
answer_sha256: 16f48dca57cc291ef59044f2647d2f488dd504630fea166dd7d88f422dd9f184
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch13 p38,52
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Unsupported state-of-the-art claim and treebank training claim removed; rest matches p52.

# Question and answer: shown/v3-amani-CONCEPT-CFG-30.txt

=== corrected_answer ===
**The limitation of CKY.** CKY enumerates all the possible parse trees of a sentence, but it does not tell which one is correct: it does not disambiguate. *I shot an elephant in my pyjamas* gets both of its trees, with no preference.

**Neural CKY**, or span-based constituency parsing, is a simple neural extension that adds this choice, in two steps:

1. **Score the constituents.** Train a neural classifier to assign a score to each constituent: each span of words with each possible label.
2. **Combine the scores.** Use a modified version of CKY to combine these scores and find the best-scoring parse tree.

**What it shares with CKY:**

- the parser maps spans of words to constituents;
- it hierarchically combines larger and larger spans to build the tree bottom-up.

**What is different:**

- it does not use a hand-written grammar to constrain which constituents can combine;
- instead, it relies on learned neural representations of spans to encode which combinations are likely.

**Why it is needed.** A classical grammar only says which trees are possible. The neural scores say which possible tree is most plausible, so the parser can return a single tree.

**Summary:** neural CKY combines a classifier that scores labelled spans with a CKY-style search for the highest-scoring tree, using learned representations in place of the grammar.

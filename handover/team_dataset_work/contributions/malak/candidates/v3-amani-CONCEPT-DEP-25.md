id: v3-amani-CONCEPT-DEP-25
answer_sha256: ae5f8288e475e6ca976c8e728d2f280b4508e6223383907b31f760fb4b055cd4
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch14 p26,27,28
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Unsupported 40,000-sentence figure removed; the 2n count is now explained and checked on the p26 trace.

# Question and answer: shown/v3-amani-CONCEPT-DEP-25.txt

=== corrected_answer ===
**What the oracle needs.** The oracle that greedily selects the next transition is trained by supervised machine learning. Its training examples have the form configuration → correct transition.

**The problem.** Treebanks pair entire sentences with their trees, not configurations with transitions: nobody wrote down "in this configuration, do SHIFT".

**The solution: simulate the parser.**

1. Take each training sentence together with its reference parse from the treebank.
2. Run the parsing algorithm from the initial configuration $\{[\text{ROOT}], [w_1, \dots, w_n], []\}$.
3. At each configuration, a **training oracle**, which can see the reference parse, gives the correct transition.
4. Record the (configuration, transition) pair as a training instance, apply the transition, and continue until the parse is finished.

**How many instances does a sentence give?** With these transitions, every word is shifted onto the stack once, which makes n SHIFTs, and every word receives its head once, which makes n arcs. So a sentence of n words gives $n + n = 2n$ instances. For example, *Book me the morning flight* has 5 words and gives 10 instances: the 10 transitions of the slides' trace.

**Then:** train a classifier on these instances. At test time there is no reference parse, so the trained classifier takes the place of the training oracle and predicts each transition from the configuration alone.

**Summary:** the training data is created by replaying the treebank's trees through the parser.

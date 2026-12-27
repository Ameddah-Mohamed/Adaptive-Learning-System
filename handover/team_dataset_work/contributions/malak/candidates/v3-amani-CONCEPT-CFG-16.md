id: v3-amani-CONCEPT-CFG-16
answer_sha256: 1c87e6170539c7cdab1db909cdbb76c8e5f88651bc260aca4fba1150746c0597
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch13 p30,31,32,59
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Slide says a widely used treebank, not the most widely used; unsupported uses removed; uses now cite p32 and p59.

# Question and answer: shown/v3-amani-CONCEPT-CFG-16.txt

=== corrected_answer ===
A **treebank** is a corpus in which each sentence is paired with its parse tree, presumably the correct one.

**How a treebank is built**, in two steps:

1. Parse the whole collection with an automatic parser.
2. Have human annotators correct each parse where necessary.

To keep the annotators consistent, this needs **detailed annotation guidelines**: a POS tagset, a grammar, and instructions for handling particular grammatical constructions.

**Example: the Penn Treebank.** It is a widely used treebank. Its best-known part is the Wall Street Journal section: about 1 million words from the 1987-1989 WSJ. Trees are stored in bracketed form, as in this excerpt of the tree shown in the slides:

```
(S-TPC-2
  (NP-SBJ-1 (PRP We))
  (VP (MD would)
    (VP (VB have) ...)))
```

The labels carry more than the category: `NP-SBJ` marks a subject, `SBAR-TMP` a temporal clause, and `-NONE-` marks an empty element such as `*T*-2`, a constituent that has been moved or is understood.

**What treebanks are used for in the course:**

- **Treebank grammars:** the local rules of all the trees form a grammar.
- **Evaluating parsers:** PARSEVAL compares the constituents of a parser's tree with a gold reference parse, usually drawn from a treebank like the Penn Treebank.

**Summary:** sentences paired with corrected trees, built by automatic parsing followed by human correction under detailed guidelines.

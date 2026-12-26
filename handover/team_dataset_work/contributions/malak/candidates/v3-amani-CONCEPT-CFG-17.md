id: v3-amani-CONCEPT-CFG-17
answer_sha256: 9112951ad30f38cf1cd74f8b8a404e81283bdd3165c3e6420357d62d91186458
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch13 p32,33
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: The VBN PP ADVP PP rule and the listed consequences are not on the slides; replaced with the slide's VBD PP rules and an explained comparison.

# Question and answer: shown/v3-amani-CONCEPT-CFG-17.txt

=== corrected_answer ===
**Definition.** A treebank implicitly defines a grammar for the language it covers: take the local rules that make up the subtrees of all the trees in the collection, and you have a grammar.

**How a rule is read off.** Each node together with its children gives one rule. For example, a subtree `(VP (VBD flew) (PP ...) (PP ...))` gives the rule VP → VBD PP PP.

**Coverage.** The grammar is not complete: constructions that never occur in the treebank have no rules. But with a decent-size corpus, it has decent coverage.

**Main characteristic: very flat rules.** Treebank grammars tend to avoid recursion, to ease the annotators' burden: attaching every PP of a verb directly under one VP is simpler than building nested VPs. As a result, the Penn Treebank has 4,500 different rules for VPs, among them:

```
VP → VBD PP
VP → VBD PP PP
VP → VBD PP PP PP
VP → VBD PP PP PP PP
```

**Comparison with a recursive grammar.** Two rules cover all four:

```
VP → VP PP
VP → VBD PP
```

Start with VP → VBD PP, then each use of VP → VP PP adds one more PP. So these two rules generate a VBD followed by any number of PPs, where the flat grammar needs a separate rule for each number.

**Summary:** a treebank grammar is read off the trees themselves; its coverage is decent but incomplete, and its flat, non-recursive rules make it very large.

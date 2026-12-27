id: v3-amani-CONCEPT-CFG-19
answer_sha256: 9b4afd1b80a6dac152190f882cb1862dc750de56c24a256f6554738f734def02
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch13 p35,36
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Both bracketings differed from the trees drawn on p35; rewritten with Nominal -> Nominal PP and VP -> VP PP; joke and growth claim removed.

# Question and answer: shown/v3-amani-CONCEPT-CFG-19.txt

=== corrected_answer ===
**Definition.** A sentence has an **attachment ambiguity** if a particular constituent can be attached to the parse tree at more than one place.

**Example: *I shot an elephant in my pyjamas*.** The prepositional phrase *in my pyjamas* can attach in two places. The slides draw both trees:

1. **Inside the noun phrase**, with the rule Nominal → Nominal PP:
`[S [NP [Pronoun I]] [VP [Verb shot] [NP [Det an] [Nominal [Nominal [Noun elephant]] [PP in my pyjamas]]]]]`
Meaning: the elephant was in my pyjamas.

2. **On the verb phrase**, with the rule VP → VP PP:
`[S [NP [Pronoun I]] [VP [VP [Verb shot] [NP [Det an] [Nominal [Noun elephant]]]] [PP in my pyjamas]]]`
Meaning: I was in my pyjamas when I shot the elephant.

**How to see the difference.** In tree 1, the PP is a sister of *elephant* inside the NP. In tree 2, it is a sister of the whole VP *shot an elephant*.

**Both trees are grammatical.** The grammar accepts both, so it cannot choose between them. Only meaning and world knowledge tell us that the second reading is the intended one.

**Other attachment ambiguities** involve adverbial phrases, for example the gerundive VP in *We saw the Eiffel Tower flying to Paris*. It can attach to the VP, so that we were flying to Paris, or to the NP *the Eiffel Tower*, so that the tower was flying.

**Summary:** one constituent, two possible attachment points, two valid trees.

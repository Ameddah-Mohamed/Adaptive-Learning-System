id: team-malak-ext-064
slot: MAL-E64
record_type: extension
task_type: tutoring_dialogue
chapter: 13
lo_ids: ["13.1"]
topic: Constituency and CFGs: rules, derivations, generativity, L0 grammar
structure: tutoring_dialogue:follow_up, what a CFG is, then a derivation with L0, then an ungrammatical variant
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: a CFG has rules with one non-terminal on the left and a lexicon; with L0, I prefer a morning flight is derived through S, NP VP, Verb NP, Det Nominal and Nominal Noun; I prefer morning a flight cannot be derived because no L0 rule starts an NP with a noun, so it is ungrammatical in that language
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch13", "pdf_pages": [5, 6, 9, 10, 11, 12, 13]}]
dialogue.student_state: follow_up
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Turn 2 asks to see the generating direction described in answer 1; turn 3 tries the derivation of answer 2 on a reordered string, and answer 3 refers back to answer 1.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: 

=== user ===
the slides call L0 a context-free grammar. what does that mean exactly?

=== assistant ===
It means L0 is written in a formal system, the **context-free grammar (CFG)**, which describes how words group into constituents. A CFG has:

- **terminals:** the words;
- **non-terminals:** the constituents, like NP (noun phrase), VP (verb phrase) and S (sentence), plus parts of speech like Noun or Verb;
- **rules:** each has one non-terminal on the left and any sequence of terminals and non-terminals on the right, like `S → NP VP`;
- a **lexicon**, which says which words belong to each part of speech, like `Noun → flight | morning`.

A CFG can be used in two directions: to **generate** sentences, or to **analyse** a sentence by assigning it a tree. So it can generate the strings of the language, reject strings outside it, and give structure to strings inside it.

=== user ===
can you show the first direction with the L0 grammar on "I prefer a morning flight"?

=== assistant ===
Sure. A **derivation** applies one rule at a time, starting from S, until only the words are left:

1. S → NP VP
2. NP → Pronoun, and Pronoun → *I*
3. VP → Verb NP, and Verb → *prefer*
4. NP → Det Nominal, and Det → *a*
5. Nominal → Nominal Noun
6. Nominal → Noun, and Noun → *morning*
7. Noun → *flight*

In bracketed notation, the tree is:

[S [NP [Pro I]] [VP [V prefer] [NP [Det a] [Nom [Nom [N morning]] [N flight]]]]]

The derivation covers every word of the string and only those words. So the sentence is in the language of L0: it is **grammatical** for this grammar.

=== user ===
so what about "I prefer morning a flight"? is that one in the language too?

=== assistant ===
No. Try the same derivation: steps 1 to 3 still work, so we need an NP for *morning a flight*. In L0 an NP can only be a Pronoun, a Proper-Noun, or `Det Nominal`, which starts with a determiner. None of them can start with the noun *morning*, and no other rule can produce *morning* followed by *a*.

Since no derivation exists, the string is not in the language defined by L0: it is **ungrammatical** for this grammar. This is the "reject strings not in the language" side of a CFG from my first answer.

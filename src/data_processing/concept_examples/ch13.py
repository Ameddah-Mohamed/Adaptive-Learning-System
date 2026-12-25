"""Chapter 13 (Context-free grammars and constituency parsing) concept examples."""

CHAPTER = 13
PREFIX = "CONCEPT-CFG"
SOURCE = "Chapter 13_Context-Free Grammars and Constituency Parsing (slides)"

TRAIN = [
("e", "Syntax and syntactic parsing", "cfg/syntax-parsing", "2",
 "What is syntax, and what is syntactic parsing used for?",
 r"""**Syntax** (from the Greek *sýntaxis*, "setting out together, arrangement") refers to **the way words are arranged together** into larger units: phrases, clauses, sentences.

**Context-free grammars (CFGs)** are the backbone of many formal models of the syntax of natural language, and also of **computer languages** (programming languages are defined with CFGs).

**Syntactic parsing** is the task of **assigning a syntactic structure, a parse tree, to a sentence**. For example, in "I prefer a morning flight", the parser finds that *a morning flight* is a noun phrase, that it is the object of *prefer*, and that *I* is the subject.

**Applications:**
- **grammar checking:** a sentence that cannot be parsed may be ungrammatical,
- an intermediate representation for **semantic analysis**: who did what to whom,
- information extraction, question answering, and machine translation, where structure helps decide how parts of a sentence relate.

**This chapter covers:** CFGs, how to write grammars for English (agreement, subcategorisation, features), treebanks, ambiguity, the **CKY** algorithm, **neural span-based parsing**, and the **PARSEVAL** evaluation metric."""),

("e", "Syntactic constituency", "cfg/constituency", "3-4",
 "What is syntactic constituency?",
 r"""**Constituency** is the idea that **groups of words within a sentence can act as single units**, called **constituents**.

In a given language, these units form **coherent classes** that behave in similar ways:
- **internally:** they have a typical internal structure, made of words from particular **lexical categories** (nouns, verbs, adjectives, determiners...);
- **externally:** they behave alike with respect to other units of the language. For example, noun phrases can come **before verbs**, and they take part in **agreement**, such as subject-verb agreement.

Constituents can range from a **single word** to **long phrases**.

**Example:** all of these are **noun phrases (NPs)** in English:
- *Harry the Horse*
- *the Broadway coppers*
- *they*
- *a high-class spot such as Mindy's*
- *the reason he comes into the Hot Box*
- *three parties from Brooklyn*

**Evidence:** they can all appear **before a verb** ("*three parties from Brooklyn* arrive..."). This is **external evidence**; the individual words inside them can't do this (*from arrive...* is not English).

Part of developing a grammar is building an **inventory of the constituents** of the language."""),

("e", "Context-free grammars", "cfg/cfg-intro", "5-6",
 "What is a context-free grammar made of?",
 r"""A **context-free grammar (CFG)** is the most widely used formal system for modelling **constituent structure** in natural language. It is also known as a **phrase structure grammar** or, in computer science, **Backus-Naur form (BNF)**.

**A CFG consists of:**
- a set of **rules** (productions), each expressing how symbols of the language can be **grouped and ordered** together,
- a **lexicon** of words and symbols.

**Kinds of symbols:**
- **Terminals:** the words themselves (*flight*, *the*, *prefer*).
- **Non-terminals:** the constituents of the language, such as **NP** (noun phrase), **VP** (verb phrase) and **S** (sentence). The non-terminal directly above each word is its **lexical category** or part of speech (Noun, Verb, Det...).

**Rules** have **a single non-terminal on the left** and **any sequence of terminals and non-terminals on the right**:

```
S  -> NP VP
NP -> Det Nominal
Det -> the | a
```

**Why "context-free":** a rule $A \rightarrow \beta$ can be applied wherever $A$ appears, **regardless of the surrounding symbols** (its context). This makes CFGs simple enough for efficient parsing, but too weak to express some constraints, like agreement, without extra machinery."""),

("e", "Rules for noun phrases", "cfg/np-rules", "7",
 "What do the rules NP -> Det Nominal, NP -> ProperNoun and Nominal -> Noun | Nominal Noun express?",
 r"""```
NP      -> Det Nominal
NP      -> ProperNoun
Nominal -> Noun | Nominal Noun
```

**The first two rules describe two kinds of NPs:**
- a **determiner followed by a nominal**: *a flight*, *the morning flight*,
- a **proper name**: *Algiers*, *United*.

**The third rule illustrates two important things:**

1. **Explicit disjunction** (`|`): there are **two kinds of nominals**: a single noun, or a nominal followed by a noun. It is shorthand for two rules, `Nominal -> Noun` and `Nominal -> Nominal Noun`.

2. **Recursion:** the **same non-terminal appears on both sides** (`Nominal -> Nominal Noun`). This lets a finite grammar describe **unboundedly long** phrases:
   - *flight* (Nominal → Noun)
   - *morning flight* (Nominal → Nominal Noun)
   - *Tuesday morning flight*
   - *Tuesday morning cargo flight*...

**Derivation of "the morning flight":**
NP → Det Nominal → *the* Nominal → *the* Nominal Noun → *the* Noun Noun → *the morning flight*.

Recursion is what gives natural language grammars their generative power."""),

("e", "Formal definition of a CFG", "cfg/formal-definition", "8",
 "What is the formal definition of a context-free grammar, and what is parsing in these terms?",
 r"""A CFG is a 4-tuple $G = (N, \Sigma, R, S)$:

- $N$: a set of **non-terminal symbols** (or **variables**): S, NP, VP, Nominal, Det...
- $\Sigma$: a set of **terminal symbols**, **disjoint from $N$**: the words.
- $R$: a set of **rules** or productions, each of the form

$$A \rightarrow \beta$$

  where $A$ is a non-terminal and $\beta$ is a string of symbols from the infinite set of strings $(\Sigma \cup N)^*$ (any sequence of terminals and non-terminals, possibly empty).
- $S$: a designated **start symbol**, a member of $N$.

**The language of $G$:** all strings of terminals that can be **derived from $S$** by repeatedly rewriting non-terminals with rules.

**Parsing:** taking a **string** and a **grammar** and returning **a parse tree** (or **several**, if the sentence is ambiguous) for that string. If no tree exists, the string is not in the language.

**Example fragment:**
- $N = \{S, NP, VP, Pronoun, Verb\}$
- $\Sigma = \{I, \textit{sleep}\}$
- $R = \{S \rightarrow NP\ VP,\ NP \rightarrow Pronoun,\ VP \rightarrow Verb,\ Pronoun \rightarrow I,\ Verb \rightarrow \textit{sleep}\}$
- start symbol $S$; the language is {"I sleep"}."""),

("e", "The L0 grammar", "cfg/l0-grammar", "9-10",
 "What does the small English grammar L0 from the slides contain?",
 r"""**L0** is a simplified grammar for English sentences in an air-travel domain.

**Rules (with examples):**

| Rule | Example |
|---|---|
| S → NP VP | *I* + *want a morning flight* |
| NP → Pronoun | *I* |
| NP → Proper-Noun | *Los Angeles* |
| NP → Det Nominal | *a* + *flight* |
| Nominal → Nominal Noun | *morning* + *flight* |
| Nominal → Noun | *flights* |
| VP → Verb | *do* |
| VP → Verb NP | *want* + *a flight* |
| VP → Verb NP PP | *leave* + *Boston* + *in the morning* |
| VP → Verb PP | *leaving* + *on Thursday* |
| PP → Preposition NP | *from* + *Los Angeles* |

**Partial lexicon:**
- Noun → flights | flight | breeze | trip | morning
- Verb → is | prefer | like | need | want | fly | do
- Adjective → cheapest | non-stop | first | latest | other | direct
- Pronoun → me | I | you | it
- Proper-Noun → Alaska | Baltimore | Los Angeles | Chicago | United | American
- Determiner → the | a | an | this | these | that
- Preposition → from | to | on | near | in
- Conjunction → and | or | but

The **rules** describe phrase structure; the **lexicon** connects words to their parts of speech. Even this tiny grammar generates infinitely many sentences, thanks to the recursive Nominal rule."""),

("e", "Generation and analysis with a CFG", "cfg/generativity", "11",
 "In what two ways can a context-free grammar be used?",
 r"""A CFG can be thought of in two ways:

**1. As a device for generating sentences (synthesis).**
Start from $S$ and repeatedly rewrite non-terminals using the rules until only words remain:

S → NP VP → Pronoun VP → *I* VP → *I* Verb NP → *I prefer* NP → *I prefer* Det Nominal → ... → *I prefer a morning flight*

Every string produced this way is in the language of the grammar.

**2. As a device for assigning a structure to a given sentence (analysis).**
Given a sentence, find how it could have been generated: this is **parsing**, and the result is a **parse tree**.

**So a CFG allows us to:**
- **generate** strings in the language,
- **reject** strings not in the language (no derivation exists): *\*flight a prefer I*,
- **impose structures** (trees) on strings in the language.

**In NLP**, the second use matters most: the tree tells us which words form constituents and how they relate (subject, object, modifiers). Generation is mostly used to understand and test what a grammar allows, for instance to find that it **overgenerates**."""),

("e", "Derivations and parse trees", "cfg/derivations", "12-13",
 "What is a derivation, and how is a parse tree written in bracketed notation?",
 r"""A **derivation** is a sequence of rule applications that **accounts for a string**: it must cover **all** the elements of the string, and **only** those elements.

A **parse tree** represents the derivation graphically: the root is $S$, each internal node is a non-terminal expanded by a rule, its children are the right-hand side of that rule, and the leaves are the words.

**Example:** "I prefer a morning flight" with L0:
- S → NP VP
- NP → Pro → *I*
- VP → V NP; V → *prefer*
- NP → Det Nom; Det → *a*
- Nom → Nom N; Nom → N → *morning*; N → *flight*

**Bracketed notation** writes the same tree compactly: each constituent is enclosed in brackets labelled with its category:

```
[S [NP [Pro I]]
   [VP [V prefer]
       [NP [Det a]
           [Nom [Nom [N morning]] [N flight]]]]]
```

(The slide's version omits the inner Nom node above *morning*.)

Bracketed notation is how **treebanks** like the Penn Treebank store their trees, using round brackets: `(S (NP (PRP I)) (VP ...))`."""),

("e", "Grammatical and ungrammatical sentences", "cfg/grammaticality", "13",
 "What does it mean for a sentence to be grammatical with respect to a CFG?",
 r"""A CFG like L0 defines a **formal language**: the set of all strings of words it can derive from the start symbol $S$.

- Sentences that **can be derived** by the grammar are in the language it defines and are called **grammatical**.
- Sentences that **cannot be derived** by the grammar are not in its language and are called **ungrammatical**.

**Examples with L0:**
- *I prefer a morning flight*: derivable (S → NP VP ...), so grammatical.
- *flight morning a prefer I*: no derivation exists, so ungrammatical.

**Important nuance:** grammaticality here is **relative to the grammar**, not to English itself. A formal grammar is only a **model** of the language, and it can be wrong in two directions:
- **undergeneration:** it rejects real English sentences it doesn't cover (L0 has no rule for questions like *Does this flight serve dinner?*),
- **overgeneration:** it accepts strings that are not good English (*\*these flight*, *\*John sneezed the book*).

Much of grammar writing consists of fixing these two problems: adding rules for missing constructions while adding constraints (agreement, subcategorisation) to block bad strings."""),

("e", "Agreement", "cfg/agreement", "14-15, 24",
 "What is agreement in syntax, and why do simple CFG rules fail to handle it?",
 r"""**Agreement:** constraints that must hold **between constituents** taking part in a rule or set of rules.

**Examples in English:**
- **Determiner-noun agreement in number** within an NP:
  - *this flight*, *those flights*
  - *\*this flights*, *\*those flight*
- **Subject-verb agreement:**
  - *the dog runs*, *the dogs run*
  - *\*the dog run*, *\*the dogs runs*

**The problem:** the rule

```
NP -> Det Nominal
```

accepts, and assigns correct structures to, grammatical examples like *this flight*. But it is **equally happy with incorrect examples** such as *\*these flight*, since *these* is a Det and *flight* a Nominal. Likewise `S -> NP VP` accepts *\*the dogs runs*.

Such a rule is said to **overgenerate**: it produces strings that are not in the language.

**Why:** in a plain CFG, a category like Det or NP carries **no information about number**, so the rule can't check that the parts match. Two fixes are discussed in the slides: **splitting categories** (SgNP, PlNP...) or adding **features** (NP[NUM=sg])."""),

("e", "Verb phrases and arguments", "cfg/verb-phrases", "16",
 "How are English verb phrases structured?",
 r"""An English **VP** consists of a **head verb** together with **zero or more following constituents**, called its **arguments**.

**Rules and examples:**

| Rule | Example |
|---|---|
| VP → Verb | *disappear* |
| VP → Verb NP | *prefer* [*a morning flight*] |
| VP → Verb NP PP | *leave* [*Boston*] [*in the morning*] |
| VP → Verb PP | *leaving* [*on Thursday*] |

Other argument types include sentential complements (*said* [*that the flight was late*]) and infinitival VPs (*want* [*to leave*]).

**The head:** the verb determines the essential properties of the VP: what it means and what arguments it can take.

**The problem with these rules:** as written, **any verb can combine with any of these patterns**. The grammar therefore accepts *\*John sneezed the book* (VP → Verb NP with *sneezed*) or *\*I disappeared Boston*. The rules **overgenerate**.

**The fix:** **subcategorisation**, i.e. classifying verbs by the argument patterns they allow, so that each verb only combines with the frames it accepts."""),

("e", "Subcategorisation", "cfg/subcategorization", "17-19, 21",
 "What is verb subcategorisation?",
 r"""Although there are many valid VP rules in English, **not every verb can appear in every VP rule**. We can **subcategorise** verbs according to the **sets of VP rules (argument frames)** they take part in.

**Examples from the slides:**

| Verb | Frame | Example |
|---|---|---|
| sneeze | no arguments | *John sneezed* |
| find | NP | *Please find* [*a flight to NY*]$_{NP}$ |
| give | NP NP | *Give* [*me*]$_{NP}$ [*a cheaper fare*]$_{NP}$ |
| help | NP PP | *Can you help* [*me*]$_{NP}$ [*with a flight*]$_{PP}$ |
| prefer | TO-VP | *I prefer* [*to leave earlier*]$_{TO\text{-}VP}$ |
| told | S | *I was told* [*United has a flight*]$_S$ |

**Violations:**
- *\*John sneezed the book*
- *\*I prefer United has a flight*
- *\*Give with a flight*

**Why it matters for grammars:** the generic rule `VP -> V NP` makes *sneezed the book* a VP, since *sneeze* is a verb and *the book* a valid NP. Without subcategorisation, the grammar **overgenerates**.

**Scale:** modern grammars may distinguish **hundreds** of such verb classes. As with agreement, a formal mechanism is needed, e.g. features such as IV (intransitive) and TV (transitive) verbs."""),

("e", "The category-splitting solution", "cfg/category-splitting", "22-24",
 "How can a plain CFG handle agreement by splitting categories, and what is wrong with that approach?",
 r"""**Idea:** create **separate non-terminals** for singular and plural, and write rules that only combine matching ones:

```
SgS  -> SgNP SgVP
PlS  -> PlNP PlVP
SgNP -> SgDet SgNom
PlNP -> PlDet PlNom
SgVP -> SgV NP
PlVP -> PlV NP
```

Now *these flight* can't be built: *these* is a PlDet and *flight* a SgNom, and no rule combines them. The same trick can be used for **verb subcategorisation** classes.

**Advantages:**
- **It works.**
- It **stays within the power of CFGs**, so standard CFG parsers can be used.

**Problems:**
- **It is ugly:** the same structural fact (an NP is a Det plus a Nominal) is written several times.
- **It doesn't scale:** every additional distinction multiplies the rules. Number (2) × person (3) × case × verb subcategorisation class (hundreds)... The grammar **explodes** in size, and is hard to write and maintain.
- Generalisations are lost: the grammar no longer says that singular and plural NPs have the same structure.

**Better approach:** go beyond the plain CFG formalism and give non-terminals **arguments (syntactic features)**, similar to predicates in first-order logic: NP[NUM=sg]."""),

("e", "Syntactic features", "cfg/features", "25-27",
 "How do syntactic features and variables handle agreement in a grammar?",
 r"""**Features** attach attribute-value pairs to categories, for example `N[NUM=pl]`.

**Lexicon with features:**

```
Det[NUM=sg] -> 'this'
Det[NUM=pl] -> 'these'
N[NUM=sg]   -> 'dog'
N[NUM=pl]   -> 'dogs'
V[NUM=sg]   -> 'runs'
V[NUM=pl]   -> 'run'
```

**Rules with variables:** `?n` stands for "the same value everywhere it appears in this rule":

```
S          -> NP[NUM=?n] VP[NUM=?n]
NP[NUM=?n] -> Det[NUM=?n] N[NUM=?n]
VP[NUM=?n] -> V[NUM=?n]
```

**How it works:**
- *these dogs*: Det[NUM=pl] and N[NUM=pl], so `?n = pl` and the NP is NP[NUM=pl].
- *these dog*: Det requires `?n = pl`, N requires `?n = sg`: the values **conflict**, so the rule doesn't apply.
- The NP's number is **passed up** and must match the VP's in the S rule: *\*the dogs runs* fails.

**Underspecification:** some words don't fix a value. *the*, *some* can be singular or plural: `Det[NUM=?] -> 'the' | 'some'`, compatible with both.

**Advantage:** **one rule per structure** instead of one per combination of values. The grammar stays compact while expressing the constraints. NLTK supports such feature-based grammars (`.fcfg` files)."""),

("e", "A feature grammar with tense and verb type", "cfg/feature-grammar-example", "28-29",
 "How does the NLTK feature grammar feat0.fcfg handle number, tense and transitivity?",
 r"""**Phrase rules:**

```
S -> NP[NUM=?n] VP[NUM=?n]
NP[NUM=sg] -> N[NUM=sg]
NP[NUM=?n] -> PropN[NUM=?n]
NP[NUM=?n] -> Det[NUM=?n] N[NUM=?n]
NP[NUM=pl] -> N[NUM=pl]
VP[TENSE=?t, NUM=?n] -> IV[TENSE=?t, NUM=?n]
VP[TENSE=?t, NUM=?n] -> TV[TENSE=?t, NUM=?n] NP
```

**Lexicon (extract):**
- `Det[NUM=sg]`: *this, every*; `Det[NUM=pl]`: *these, all*; `Det[NUM=?]`: *the, some, several*
- `IV[TENSE=pres, NUM=sg]`: *disappears, walks*; `IV[TENSE=pres, NUM=pl]`: *disappear, walk*
- `TV[TENSE=pres, NUM=sg]`: *sees, likes*; `TV[TENSE=pres, NUM=pl]`: *see, like*
- `IV[TENSE=past]`: *disappeared, walked*; `TV[TENSE=past]`: *saw, liked* (no NUM: past forms are the same for singular and plural)

**What it captures:**
- **Number agreement** between subject and verb (*Kim walks*, *\*Kim walk*) and inside NPs.
- **Subcategorisation:** **IV** (intransitive) verbs take no object; **TV** (transitive) verbs need an NP. So *\*Kim disappears the dog* is rejected.
- **Tense** is passed from the verb up to the VP.
- **Bare plurals:** NP[NUM=pl] → N[NUM=pl] allows *dogs bark*, but singular nouns need a determiner unless the rule NP[NUM=sg] → N[NUM=sg] is used."""),

("e", "Treebanks", "cfg/treebanks", "30-31",
 "What is a treebank and how is one built?",
 r"""A **treebank** is a corpus in which **each sentence is paired with its parse tree**, presumably the correct one.

**How treebanks are created:**
1. **Automatically parse** the collection with an existing parser.
2. Have **human annotators correct** each parse as necessary.

This requires **detailed annotation guidelines**: a POS tagset, a grammar, and instructions for handling particular grammatical constructions, so that different annotators make consistent decisions.

**The Penn Treebank** is the most widely used. Its best-known part is the **Wall Street Journal** section: about **1 million words** from the 1987-1989 WSJ. Trees are stored in bracketed form:

```
(S (NP-SBJ (PRP We))
   (VP (MD would)
       (VP (VB have) ...)))
```

Labels include function tags (`NP-SBJ` for subject, `SBAR-TMP` for a temporal clause) and **empty elements** (`-NONE- *T*-2`) marking moved or understood constituents.

**Uses:**
- **training** statistical and neural parsers,
- **evaluating** parsers (gold-standard trees for PARSEVAL),
- extracting **treebank grammars**,
- linguistic research on how constructions are actually used."""),

("e", "Treebank grammars", "cfg/treebank-grammars", "32-33",
 "What is a treebank grammar and what are its characteristics?",
 r"""**Treebanks implicitly define a grammar** for the language they cover: simply take the **local rules** that make up the subtrees of all the trees in the collection.

For example, the subtree `(VP (VB have) (NP ...) (PP ...))` yields the rule VP → VB NP PP.

**Coverage:** the grammar is **not complete**, since constructions never seen in the treebank are missing, but with a decent-size corpus it has **decent coverage**.

**Characteristic: very flat rules.** Treebank grammars tend to avoid recursion, to **ease the annotators' burden**: it is simpler to attach all the modifiers of a verb directly under one VP than to build nested structures. As a result, the Penn Treebank has about **4,500 different rules for VPs**, such as long sequences like VP → VBD PP PP PP PP or VP → VBN PP ADVP PP.

Compare a more compact, recursive grammar that would generate the same strings with:

```
VP -> VP PP
VP -> VBD PP
```

**Consequences:**
- huge rule sets, many seen only once,
- each rule is very specific, so probabilities estimated from counts are sparse,
- parsers often need to binarise (e.g. CNF conversion) or smooth these rules."""),

("c", "POS ambiguity vs structural ambiguity", "cfg/pos-vs-structural-ambiguity", "34",
 "What is the difference between part-of-speech ambiguity and structural ambiguity?",
 r"""**Ambiguity** is the most serious problem faced by syntactic parsers. It comes in two kinds.

**Part-of-speech ambiguity** (word level)
- A word can have **more than one possible POS**.
- *book* can be a **verb** (*book that flight*) or a **noun** (*hand me that book*).
- *that* can be a **determiner** (*Does that flight serve dinner?*) or a **complementiser** (*I thought that your flight was earlier*).
- Resolved by **POS tagging**: choosing the right tag for the context.

**Structural ambiguity** (sentence level)
- The **grammar can assign more than one parse tree** to a sentence, even when every word's POS is known.
- Two common types:
  - **attachment ambiguity:** *I shot an elephant in my pyjamas* (whose pyjamas?),
  - **coordination ambiguity:** *old men and women* (are the women old?).
- Resolved by **syntactic disambiguation**: choosing the most plausible tree, e.g. with a neural scoring model.

| | POS ambiguity | Structural ambiguity |
|---|---|---|
| Unit | word | sentence structure |
| Example | *book* (N or V) | PP attachment |
| Resolved by | POS tagger | parser + disambiguation |

POS ambiguity also **causes** structural ambiguity: whether *book* is a verb or a noun changes the whole tree."""),

("e", "Attachment ambiguity", "cfg/attachment-ambiguity", "35-36",
 "What is attachment ambiguity? Explain with 'I shot an elephant in my pyjamas'.",
 r"""A sentence has an **attachment ambiguity** if a particular constituent can be **attached to the parse tree at more than one place**.

**PP-attachment example:** *I shot an elephant in my pyjamas*

**Parse 1: PP attached to the VP**
```
[S [NP I] [VP [V shot] [NP an elephant] [PP in my pyjamas]]]
```
*In my pyjamas* modifies the **shooting**: I was wearing my pyjamas when I shot the elephant. (The sensible reading.)

**Parse 2: PP attached to the NP**
```
[S [NP I] [VP [V shot] [NP an elephant [PP in my pyjamas]]]]
```
*In my pyjamas* modifies **the elephant**: the elephant was wearing my pyjamas. (Grammatical, but absurd: the source of Groucho Marx's joke "How he got into my pyjamas I'll never know".)

**Other attachment ambiguities** involve **adverbial phrases**, e.g. the gerundive VP in *We saw the Eiffel Tower flying to Paris*: were **we** flying to Paris, or was **the Eiffel Tower**?

**Why it's hard:** both trees are perfectly valid according to the grammar. Choosing between them requires **semantic and world knowledge** (elephants don't wear pyjamas), which a CFG alone doesn't have. Real sentences often have many PPs, and the number of possible attachments grows very fast."""),

("e", "Coordination ambiguity", "cfg/coordination-ambiguity", "37",
 "What is coordination ambiguity?",
 r"""**Coordination ambiguity** arises when phrases are **conjoined** by a conjunction like *and* or *or*, and it is unclear **which constituents are being coordinated**.

**Example:** *old men and women* can be bracketed as:
1. **[old [men and women]]**: *old* modifies the whole coordination, so both the men and the women are old.
2. **[[old men] and [women]]**: only the men are old; the women may be of any age.

**More examples:**
- *French wine and cheese*: is the cheese French too?
- *I saw the student with the book and the teacher*: did the student have the teacher with them, or did I see the teacher?

**Why it matters:** the two readings mean different things. In a search query or an information extraction system, "[old men] and women" vs "old [men and women]" changes which people are selected.

**General problem:** naturally occurring sentences have **many grammatically correct but semantically unreasonable parses**, a challenge affecting all parsers. The number of parses can grow exponentially with sentence length.

**How parsing handles it:**
- the **CKY** algorithm efficiently represents **all** possible parses in its table, without enumerating them separately;
- **neural** extensions of CKY then **score** constituents to pick a single most plausible parse (**syntactic disambiguation**)."""),

("e", "Dynamic programming for parsing", "cfg/dynamic-programming", "38",
 "Why is dynamic programming used for syntactic parsing?",
 r"""**Dynamic programming** systematically **fills in a table of solutions to subproblems**. When the table is complete, it contains the solutions to all the subproblems needed to solve the problem as a whole.

**In syntactic parsing**, the subproblems are **parse trees for all the constituents** detected in the input: for each span of words, which non-terminals can cover it.

**Why it works for CFGs:** the advantage comes from the **context-free nature of the rules**. Once a constituent has been found for a segment of the input (say, *the flight* is an NP spanning words 1-3), we can **record it** and reuse it in **any larger constituent** that needs an NP there, whatever the context.

**The efficiency gain:**
- Without dynamic programming, a parser exploring alternatives (e.g. backtracking) re-analyses the same sub-phrases again and again for each alternative structure.
- With a table, each subtree is built **once** and then **looked up**, saving time and storage.

**Handling ambiguity:** a sentence may have exponentially many parse trees, but they share subtrees. The table stores each shared constituent once, so all the parses are represented compactly.

The standard dynamic programming parser for CFGs is the **CKY algorithm** (Cocke-Kasami-Younger), which requires the grammar to be in Chomsky Normal Form."""),

("e", "Chomsky Normal Form", "cfg/cnf", "39, 42",
 "What is Chomsky Normal Form and how is a grammar converted to it?",
 r"""A grammar is in **Chomsky Normal Form (CNF)** if every rule has one of two forms:
- $A \rightarrow B\ C$, where $B$ and $C$ are **non-terminals** (exactly two),
- $A \rightarrow w$, where $w$ is a **terminal** (a single word).

**Why:** CKY needs every constituent above the POS level to have **exactly two children**, so that it can be split at a single point $k$.

**Three situations must be fixed in a general grammar:**
1. **Rules mixing terminals and non-terminals** on the right: *INF-VP → to VP*.
2. **Unit productions**: a single non-terminal on the right: *NP → Pronoun*.
3. **Right-hand sides longer than 2**: *S → Aux NP VP*.

**Conversion procedure:**
1. **Copy** all conforming rules to the new grammar unchanged.
2. **Convert terminals within rules** to dummy non-terminals.
3. **Convert unit productions** by replacing them with what they ultimately lead to.
4. **Make all rules binary** by introducing new non-terminals, and add them to the new grammar.

**Key property:** any CFG (without empty rules) can be converted to a CNF grammar that generates **the same language**, so this is no loss in theory. The trees, however, look different from the original grammar's trees."""),

("e", "CNF conversion: terminals and unit productions", "cfg/cnf-terminals-units", "39-40",
 "When converting to CNF, how are rules with terminals mixed in, and unit productions, handled?",
 r"""**Case 1: terminals mixed with non-terminals on the right-hand side.**
Introduce a **new dummy non-terminal** that covers only the original terminal.

*INF-VP → to VP* becomes:
- INF-VP → TO VP
- TO → *to*

**Case 2: unit productions** (a single non-terminal on the right), e.g. *NP → Pronoun*, *S → VP*.

They are eliminated by **rewriting the right-hand side** with the right-hand sides of **all the non-unit rules they ultimately lead to**. Formally: if $A \overset{*}{\Rightarrow} B$ by a chain of one or more unit productions, and $B \rightarrow \gamma$ is a non-unit production, add

$$A \rightarrow \gamma$$

for each such rule, and remove the unit productions.

**Examples from L1:**
- NP → Pronoun, with Pronoun → I | she | me, becomes **NP → I | she | me**.
- Nominal → Noun becomes **Nominal → book | flight | meal | money**.
- S → VP becomes S → *book* | *include* | *prefer*, **S → Verb NP**, **S → X2 PP**, **S → Verb PP**, **S → VP PP**: S inherits every non-unit expansion of VP.

**Effect:** this can **flatten** the grammar substantially, and **promotes terminals** to fairly high levels in the resulting trees (a word can now be directly under S)."""),

("e", "CNF conversion: long rules", "cfg/cnf-binarization", "41, 44",
 "How are rules with more than two symbols on the right-hand side converted to CNF?",
 r"""Rules with a right-hand side **longer than 2** are normalised by introducing **new non-terminals** that spread the long sequence over several binary rules.

**Method:** for a rule like $A \rightarrow B\ C\ \gamma$, **replace the leftmost pair** of non-terminals with a new non-terminal and add a production for it:

$$A \rightarrow X1\ \gamma \qquad X1 \rightarrow B\ C$$

For even longer right-hand sides, **iterate** until all rules have length 2.

**Examples from L1:**
- *S → Aux NP VP* becomes
  - S → X1 VP
  - X1 → Aux NP
- *VP → Verb NP PP* becomes
  - VP → X2 PP
  - X2 → Verb NP

**Longer example:** *VP → Verb NP PP PP* becomes VP → X3 PP, X3 → X2 PP, X2 → Verb NP.

**What the new symbols mean:** X1, X2... are **artificial**: they don't correspond to real linguistic constituents (*Aux NP*, e.g. "does the flight", is not a traditional phrase). This is why trees produced with a CNF grammar must often be **converted back** to the original grammar's form after parsing.

**Result:** every rule is binary or lexical, as CKY requires."""),

("e", "The CKY parse table", "cfg/cky-table", "45-46",
 "How is the CKY parse table organised?",
 r"""**Indexing positions:** the gaps between words are numbered 0 to $n$ (fenceposts). In *0 Book 1 the 2 flight 3 through 4 Houston 5*, span [1,3] is *the flight*.

**The table:** for a sentence of length $n$, use the **upper-triangular** part of an $(n+1) \times (n+1)$ matrix.

**Each cell [i, j]** contains the **set of non-terminals** that can represent constituents **spanning positions $i$ to $j$** of the input.
- Cells [i, i+1] (just above the diagonal) hold the word's POS categories and lexical rules.
- The cell for the **whole sentence** is **[0, n]**. If it contains $S$, the sentence is grammatical.

**How a cell is built:** with a CNF grammar, every constituent over [i, j] has exactly two children, split at some position $k$ with $i < k < j$:
- the left part [i, k] lies **to the left** of [i, j], along **row i**,
- the right part [k, j] lies **beneath** it, along **column j**.

If $B \in [i,k]$, $C \in [k,j]$ and $A \rightarrow B\ C$ is a rule, add $A$ to [i, j].

**Order of filling:** columns **from left to right**, and within each column **bottom-up** (from $i = j-1$ up to 0). So when a cell is filled, all the cells to its left and below it, which it depends on, are already complete."""),

("e", "The CKY algorithm", "cfg/cky-algorithm", "48",
 "Explain the CKY algorithm's pseudocode step by step.",
 r"""```
function CKY-Parse(words, grammar) returns table
  for j <- 1 to Length(words) do
    for all {A | A -> words[j] in grammar}
      table[j-1, j] <- table[j-1, j] ∪ A
    for i <- j-2 down to 0 do
      for k <- i+1 to j-1 do
        for all {A | A -> B C in grammar,
                     B in table[i, k], C in table[k, j]}
          table[i, j] <- table[i, j] ∪ A
```

**Outer loop over $j$:** process the sentence **one column at a time, left to right**. Column $j$ holds all spans ending at position $j$.

**Lexical step:** fill the diagonal cell [j-1, j] with every non-terminal $A$ that has a rule $A \rightarrow$ *words[j]*.

**Loop over $i$ (bottom-up):** fill the cells [i, j] for longer and longer spans ending at $j$, from the shortest ($i = j-2$, two words) up to the longest ($i = 0$).

**Loop over $k$:** try **every split point** between $i$ and $j$. For each rule $A \rightarrow B\ C$ with $B$ in [i, k] and $C$ in [k, j], add $A$ to [i, j].

**Result:** the sentence is grammatical if $S \in$ table[0, n].

**Complexity:** three nested loops over positions ($j$, $i$, $k$) give $O(n^3)$ steps, each multiplied by the number of grammar rules: $O(n^3 |G|)$."""),

("c", "Recogniser vs parser", "cfg/recognizer-vs-parser", "49",
 "Why is the basic CKY algorithm only a recogniser, and how is it turned into a parser?",
 r"""**Recogniser:** answers the yes/no question "**is this sentence in the language?**". The basic CKY algorithm does exactly this: a valid parse exists if and only if **$S$ is in cell [0, n]**.

**Parser:** also returns the **derivation**, i.e. the parse tree(s), which is the actual task of parsing. Basic CKY can't do this: a cell only records **which** non-terminals span it, not **how** they were built.

**Two simple changes turn CKY into a parser:**
1. **Pair each non-terminal with backpointers** to the table entries it was derived from: e.g. "S in [0,5] built from Verb in [0,1] and NP in [1,5]".
2. **Allow multiple versions of the same non-terminal** in a cell, one per different way of building it. In *Book the flight through Houston*, cell [0,5] gets two S entries: one with the PP attached inside the NP, one with it attached to the VP.

**Retrieving the trees:** choose an $S$ in [0, n] and **recursively follow its backpointers** to its component constituents, down to the words.

| | Recogniser | Parser |
|---|---|---|
| Output | yes / no | parse tree(s) |
| Cell content | set of non-terminals | non-terminals + backpointers |
| Duplicates | no | yes, one per derivation |

Returning **all** parses can be exponential in number; a probabilistic or neural version keeps only the **best** entry per label instead."""),

("e", "CKY in practice", "cfg/cky-practice", "51",
 "What practical problems does the restriction to Chomsky Normal Form cause for CKY parsing?",
 r"""**In theory** the restriction to CNF is no problem: every CFG can be converted to an equivalent CNF grammar generating the same language.

**In practice** it causes non-trivial problems:

1. **The returned trees don't match the original grammar.** The parser outputs CNF trees containing artificial non-terminals (X1, X2...), binarised structures and flattened unit productions. These are **not consistent with the grammar written by the grammar developers**, and linguists or downstream tools expect the original structures.
   - Example: *S → Aux NP VP* becomes S → X1 VP with X1 → Aux NP, but "Aux NP" is not a real constituent.

2. **Semantic analysis gets harder.** Any **syntax-driven approach to semantics** attaches meaning-building rules to the grammar's rules. With a different, transformed grammar, those rules no longer line up with the tree.

**The workaround:** during conversion, **keep enough information** to transform the trees **back to the original grammar** as a **post-processing step** after parsing:
- remove the artificial X nodes by splicing their children into the parent,
- restore the unit-production chains that were collapsed (e.g. re-insert NP → Pronoun above *I*).

The slides leave the details as an exercise."""),

("e", "CKY worked example", "cfg/cky-example", "44-49",
 "Run CKY with the L1 grammar in CNF on 'Book the flight through Houston'.",
 r"""Positions: *0 Book 1 the 2 flight 3 through 4 Houston 5*.

**Lexical cells:**
- [0,1] *Book*: S, VP, Verb, Nominal, Noun
- [1,2] *the*: Det
- [2,3] *flight*: Nominal, Noun
- [3,4] *through*: Prep
- [4,5] *Houston*: NP, Proper-Noun

**Length 2:**
- [1,3]: Det + Nominal → **NP** (*the flight*)
- [3,5]: Prep + NP → **PP** (*through Houston*)
- [0,2] and [2,4]: no rule applies, so empty.

**Length 3:**
- [0,3]: Verb [0,1] + NP [1,3] → **S, VP, X2** (S → Verb NP, VP → Verb NP, X2 → Verb NP)
- [2,5]: Nominal [2,3] + PP [3,5] → **Nominal** (Nominal → Nominal PP)
- [1,4]: empty.

**Length 4:**
- [1,5]: Det [1,2] + Nominal [2,5] → **NP** (*the flight through Houston*)
- [0,4]: empty.

**Length 5, cell [0,5]:**
- $k = 1$: Verb + NP [1,5] → **S**, VP, X2
- $k = 3$: X2 or VP [0,3] + PP [3,5] → **S**, VP (S → X2 PP, S → VP PP, VP → X2 PP, VP → VP PP)

**Result:** $S \in [0,5]$, so the sentence is grammatical, and $S$ is built in **more than one way**: the PP attaches to *flight* (split at 1) or to the booking (split at 3). This is the attachment ambiguity in table form."""),

("e", "Span-based neural constituency parsing", "cfg/neural-cky", "52",
 "What is span-based neural constituency parsing (neural CKY), and why is it needed?",
 r"""**The limitation of CKY:** it finds **all possible parse trees** for a sentence, but it **doesn't tell which one is correct**: it **doesn't disambiguate**. *I shot an elephant in my pyjamas* gets both trees with no preference.

**Neural CKY** (span-based constituency parsing) is a simple neural extension:
1. **Train a neural classifier** to assign a **score to each constituent**: each span of words with each possible label.
2. Use a **modified CKY** to **combine these scores** and find the **best-scoring parse tree**.

**Like CKY:**
- the parser maps **spans of words to constituents**,
- it **hierarchically combines** larger and larger spans to build the tree **bottom-up**, with dynamic programming.

**Unlike CKY:**
- it **doesn't use a hand-written grammar** to constrain which constituents can combine,
- instead it relies on **learned neural representations of spans** to encode which combinations are likely.

**How it's trained:** on a **treebank**: the classifier learns to give high scores to the labelled spans of gold trees and low scores to others.

The classical grammar's role, constraining combinations, is taken over by what the network learns about contexts. This approach, with BERT inputs, gives state-of-the-art constituency parsers."""),

("e", "Span representations with fenceposts", "cfg/span-representation", "53-56",
 "How does a neural constituency parser build a representation for a span like 'the flight'?",
 r"""**Goal:** a score $s(i, j, l)$ for the span from fencepost $i$ to $j$ with label $l$, e.g. span (1,3) *the flight* with label NP.

**1. Encode the words.**
- Embed the tokens with a pretrained LM such as **BERT**.
- BERT works on **subwords**, so convert to word representations, typically by using **the first subword** of each word.
- Pass these through some post-processing layers (e.g. 8 transformer layers), giving an output $\mathbf{y}_t$ per word.

**2. From words to fenceposts.** Spans start and end at **fenceposts** (between words). An endpoint to the **right** of a word carries different information from one to its **left**, so each $\mathbf{y}_t$ is **split into two halves**:
- $\overrightarrow{\mathbf{y}_t}$: for spans **ending** at this fencepost,
- $\overleftarrow{\mathbf{y}_t}$: for spans **beginning** there.

**3. Span vector:** the traditional way is to take the **difference** between the embeddings at the end and the start. Here, the differences of both halves are **concatenated**:

$$\mathbf{v}(i,j) = [\overrightarrow{\mathbf{y}_j} - \overrightarrow{\mathbf{y}_i};\ \overleftarrow{\mathbf{y}_{j+1}} - \overleftarrow{\mathbf{y}_{i+1}}]$$

(The minus signs are lost in the slide extraction.)

**Why differences:** they capture what the words **inside** the span contribute, independently of the context before it."""),

("e", "The span classifier", "cfg/span-classifier", "56",
 "How does the neural parser turn a span vector into label scores?",
 r"""The span vector $\mathbf{v}(i,j)$ is passed through an **MLP span classifier**:
- **two fully connected layers** ($W_1$, $W_2$),
- with **layer normalisation** and **one ReLU** activation in between,
- the output dimensionality equals the **number of possible non-terminal labels**.

$$s(i, j, \cdot) = W_2\, \text{ReLU}(\text{LayerNorm}(W_1\, \mathbf{v}(i,j)))$$

**Output:** a vector of **scores**, one for each possible non-terminal: $s(i,j,\text{NP})$, $s(i,j,\text{VP})$, $s(i,j,\text{PP})$...

**Example:** for span (1,3) *the flight*, a well-trained classifier gives NP a high score and VP, PP, S low ones. For a span that isn't a constituent at all, like *flight through*, all real labels should get low scores; parsers often include an "empty" label $\varnothing$ for non-constituents.

**Training:** on a **treebank**, so the spans and labels of gold trees get high scores.

**Note:** these are **scores**, not probabilities: there is no softmax here, because the scores are **added** across the spans of a tree and the best tree is chosen by the total."""),

("e", "Scoring a whole parse tree", "cfg/tree-scoring", "57-58",
 "How does a span-based parser combine span scores into the best parse tree?",
 r"""**A tree as a set of labelled spans:**

$$T = \{(i_t, j_t, l_t) : t = 1, \dots, |T|\}$$

**Tree score:** the **sum** of the scores of its spans:

$$s(T) = \sum_{(i,j,l) \in T} s(i,j,l)$$

**Best tree:**

$$\hat{T} = \operatorname{argmax}_T\ s(T)$$

There are exponentially many trees, so they are not enumerated. A **variant of CKY** finds the best one with dynamic programming. Define $s_{best}(i,j)$ as the score of the **best subtree spanning $(i, j)$**.

**Spans of length 1:** choose the best label:

$$s_{best}(i, i+1) = \max_l\ s(i, i+1, l)$$

**Longer spans:**

$$s_{best}(i,j) = \max_l\ s(i,j,l) + \max_k\ [s_{best}(i,k) + s_{best}(k,j)]$$

i.e. the best label for this span, plus the best way to split it into two best sub-trees.

**Result:** $s_{best}(0, n)$, with backpointers recording the chosen labels and splits, gives $\hat{T}$.

**Role of the grammar:** in classical parsing, the grammar constrains which constituents can combine. Here the split and label choices are **independent**: the neural model learns these contextual constraints in its mapping from spans to labels."""),

("c", "Classical CKY vs neural CKY", "cfg/classical-vs-neural-cky", "38-58",
 "Compare the classical CKY algorithm with span-based neural CKY parsing.",
 r"""**Classical CKY**
- **Input:** a sentence and a **hand-written CFG** in CNF.
- **Cell content:** the **set** of non-terminals that can span $[i, j]$, allowed by the grammar rules.
- **Combination:** $A \rightarrow B\ C$ rules decide what may combine.
- **Output:** **all** possible parses (as a recogniser: just yes or no).
- **Ambiguity:** represented, **not resolved**.

**Neural CKY (span-based)**
- **Input:** a sentence, encoded with **BERT** + transformer layers.
- **Cell content:** a **score** $s(i,j,l)$ for every label, and the best subtree score $s_{best}(i,j)$.
- **Combination:** **any** two adjacent spans can combine; no grammar rules. The learned span scores encode which structures are likely.
- **Output:** the **single best-scoring tree**.
- **Ambiguity:** **resolved**, by choosing the highest-scoring tree.

| | Classical | Neural |
|---|---|---|
| Knowledge source | grammar rules | treebank training |
| Disambiguates | no | yes |
| Dynamic programming | yes, $O(n^3)$ | yes, $O(n^3)$ |
| Needs CNF | yes | no (binary splits only) |

**Common core:** both build the tree **bottom-up over spans** with the same table structure: the neural model replaces boolean rule checks with learned scores and max operations."""),

("e", "PARSEVAL", "cfg/parseval", "59-60",
 "How are constituency parsers evaluated with the PARSEVAL metric?",
 r"""**PARSEVAL** is the standard tool for evaluating parsers that output a **single parse tree** per sentence. It measures how much the **constituents of the hypothesis parse** look like those of a **hand-labelled reference parse**.

**Requirements:** a human-labelled **gold-standard tree** for each test sentence, usually from a **treebank** like the Penn Treebank.

**Correct constituent:** a constituent in the hypothesis parse $C_h$ is **correct** if the reference parse $C_r$ contains a constituent with the **same starting point, same ending point and same non-terminal label**.

**Metrics** for a sentence $s$:

$$\text{labelled recall} = \frac{\#\text{ correct constituents in the hypothesis parse of } s}{\#\text{ constituents in the reference parse of } s}$$

$$\text{labelled precision} = \frac{\#\text{ correct constituents in the hypothesis parse of } s}{\#\text{ constituents in the hypothesis parse of } s}$$

$$F_1 = \frac{2PR}{P + R}$$

**Why constituent-level:** comparing whole trees would give no credit to a parse that is almost right. Counting matching labelled spans rewards **partial** correctness: getting the NPs right but misattaching one PP costs only the few affected constituents.

Results are usually reported as F1 over the whole test set."""),

("c", "Agreement vs subcategorisation", "cfg/agreement-vs-subcat", "14-25",
 "Agreement and subcategorisation both make simple CFG rules overgenerate. How are the two phenomena different?",
 r"""**Agreement**
- A constraint that **feature values must match** between constituents in a rule.
- Examples: determiner-noun number (*this flight* vs *\*these flight*); subject-verb number (*the dog runs* vs *\*the dog run*).
- Involves **properties** of words (number, person, gender, case) that are **passed up** to phrases and compared.
- Handled with **feature variables**: NP[NUM=?n] → Det[NUM=?n] N[NUM=?n], and S → NP[NUM=?n] VP[NUM=?n].

**Subcategorisation**
- A constraint on **which arguments a head word takes**: how many complements and of what type.
- Examples: *sneeze* takes none (*\*John sneezed the book*); *find* takes an NP; *give* takes NP NP; *prefer* takes a TO-VP; *told* takes an S.
- Involves the **combinatorial frame** of the verb, i.e. which VP rules it can appear in.
- Handled with **verb classes** (IV vs TV in the NLTK grammar), or a SUBCAT feature listing the required arguments.

| | Agreement | Subcategorisation |
|---|---|---|
| Concerns | matching feature values | number and type of arguments |
| Typical words | Det, N, V (inflection) | verbs (also some nouns, adjectives) |
| Example error | *\*these flight* | *\*sneezed the book* |
| Fix | shared feature variables | verb classes / SUBCAT feature |

**Common ground:** plain CFG rules can't express either without **splitting categories**, which explodes the number of rules. Features solve both while keeping one rule per structure."""),

]

EVAL = [
("e", "CKY on a short sentence", "cfg/cky-short-example", "45-48",
 "Using the L1 grammar in CNF, fill the CKY table for 'I prefer a flight'. Is the sentence grammatical?",
 r"""Positions: *0 I 1 prefer 2 a 3 flight 4*.

**Lexical cells** (after CNF conversion, unit rules give words higher categories):
- [0,1] *I*: **NP**, Pronoun (NP → I)
- [1,2] *prefer*: **Verb, VP, S** (VP → prefer, S → prefer)
- [2,3] *a*: **Det**
- [3,4] *flight*: **Nominal, Noun**

**Length 2:**
- [0,2]: NP + VP → **S** (S → NP VP: "I prefer")
- [1,3]: Verb/VP/S + Det: no rule → empty
- [2,4]: Det + Nominal → **NP** ("a flight")

**Length 3:**
- [0,3]: split 1: NP + [1,3] (empty); split 2: S + Det: no rule → empty
- [1,4]: split 2: Verb + NP → **VP, S, X2** (VP → Verb NP, S → Verb NP, X2 → Verb NP); split 3: [1,3] empty

**Length 4, cell [0,4]:**
- split 1: NP [0,1] + VP [1,4] → **S** (S → NP VP)
- split 2: S [0,2] + NP [2,4]: no rule
- split 3: [0,3] empty

**Result:** $S \in [0,4]$, so the sentence is **grammatical**, with **one** derivation:

[S [NP I] [VP [Verb prefer] [NP [Det a] [Nominal flight]]]]

Note that [0,2] contains S ("I prefer" alone is a sentence), but CKY only accepts the whole input if S is in [0, n]."""),

("e", "Converting a grammar fragment to CNF", "cfg/cnf-exercise", "39-42",
 "Convert these rules to Chomsky Normal Form: NP -> Det Adj Noun, VP -> Verb 'up' NP, NP -> Pronoun (with Pronoun -> I | you).",
 r"""**1. NP → Det Adj Noun** (right-hand side longer than 2)
Replace the leftmost pair with a new non-terminal:
- NP → X1 Noun
- X1 → Det Adj

**2. VP → Verb 'up' NP** (terminal mixed with non-terminals, and length 3)
First replace the terminal with a dummy non-terminal:
- VP → Verb UP NP
- UP → *up*

Then binarise:
- VP → X2 NP
- X2 → Verb UP

**3. NP → Pronoun** (unit production)
Replace it with the right-hand sides of the non-unit rules that Pronoun leads to:
- NP → *I* | *you*

(Pronoun → I | you can be kept for other rules that use Pronoun.)

**Final CNF fragment:**

```
NP -> X1 Noun
X1 -> Det Adj
VP -> X2 NP
X2 -> Verb UP
UP -> up
NP -> I | you
```

**Check:** every rule is now either $A \rightarrow B\ C$ (two non-terminals) or $A \rightarrow w$ (one word). The language is unchanged: *the big dog*, *pick up the book* and *you* are still derivable, but the trees contain artificial nodes X1, X2 and UP, which would be removed when converting trees back to the original grammar."""),

("e", "Computing PARSEVAL scores", "cfg/parseval-numeric", "59-60",
 "A reference parse has 8 labelled constituents. The parser's hypothesis has 7, of which 6 match a reference constituent exactly. Compute labelled precision, recall and F1.",
 r"""A hypothesis constituent counts as **correct** if the reference has a constituent with the **same start, same end and same label**. Here 6 are correct.

$$\text{Labelled precision} = \frac{6}{7} \approx 0.857$$

$$\text{Labelled recall} = \frac{6}{8} = 0.75$$

$$F_1 = \frac{2 \times 0.857 \times 0.75}{0.857 + 0.75} = \frac{1.286}{1.607} = 0.80$$

(Equivalently, $F_1 = \frac{2 \times 6}{7 + 8} = \frac{12}{15} = 0.8$.)

**Interpretation:**
- One of the parser's constituents is **wrong** (precision < 1): e.g. a PP attached to the wrong phrase produces a span or label not in the reference.
- Two reference constituents are **missing** (recall < 1): the hypothesis tree is flatter or structured differently.

**Typical cause:** a single attachment error changes several constituents at once. If the PP *in my pyjamas* is attached inside the NP instead of the VP, the NP span becomes longer (wrong), and the reference's shorter NP is missing. PARSEVAL gives partial credit, so the rest of the tree still counts."""),

("e", "Checking agreement with features", "cfg/feature-unification-check", "25-28",
 "With the rules S -> NP[NUM=?n] VP[NUM=?n] and NP[NUM=?n] -> Det[NUM=?n] N[NUM=?n], which of 'these dogs run', 'these dog runs' and 'the dog runs' are accepted?",
 r"""Lexicon: *these* = Det[NUM=pl]; *the* = Det[NUM=?] (unspecified); *dog* = N[NUM=sg]; *dogs* = N[NUM=pl]; *runs* = V[NUM=sg]; *run* = V[NUM=pl]; and VP[NUM=?n] → V[NUM=?n].

**"these dogs run"**
- NP rule: Det requires ?n = pl, N requires ?n = pl → consistent, so the result is **NP[NUM=pl]**.
- VP: *run* is V[NUM=pl], so **VP[NUM=pl]**.
- S rule: NP and VP both have NUM=pl. **Accepted.**

**"these dog runs"**
- NP rule: Det requires ?n = **pl**, N requires ?n = **sg** → the same variable would need two different values: **conflict**. No NP can be built.
- **Rejected** (the NP fails before subject-verb agreement is even checked).

**"the dog runs"**
- NP rule: *the* has an unspecified number, so it is compatible with anything; N fixes ?n = sg, giving **NP[NUM=sg]**.
- VP: *runs* is V[NUM=sg], so VP[NUM=sg].
- S rule: both singular. **Accepted.**

**Point:** the same two rules handle all combinations. With plain category splitting, we would need separate SgNP/PlNP rules and two lexical entries for *the*."""),

("e", "Extracting rules from a treebank tree", "cfg/treebank-rule-extraction", "32",
 "Extract the grammar rules from the tree (S (NP (PRP She)) (VP (VBD booked) (NP (DT a) (NN flight)) (PP (IN to) (NNP Oran)))).",
 r"""A treebank grammar is obtained by taking the **local rule** at each internal node: the node's label on the left, its children's labels on the right.

**Phrase rules:**
- S → NP VP
- NP → PRP
- VP → VBD NP PP
- NP → DT NN
- PP → IN NNP

**Lexical rules:**
- PRP → *She*
- VBD → *booked*
- DT → *a*
- NN → *flight*
- IN → *to*
- NNP → *Oran*

**Observations:**
- The VP rule is **flat**: the verb, its object and the PP are all children of the same VP, rather than a nested VP → VP PP. This is typical of treebank grammars, which avoid recursion to make annotation easier, and is why the Penn Treebank ends up with about 4,500 distinct VP rules.
- Here the PP is attached **to the VP** (booking to Oran). Another tree for the same words could attach it inside the NP (*a flight to Oran*), which would produce different rules: NP → NP PP.
- Counting how often each rule occurs over the whole treebank also gives the basis for estimating rule **probabilities**.

For CKY, the 3-child VP rule would need to be binarised: VP → X1 PP, X1 → VBD NP."""),

("e", "Identifying types of ambiguity", "cfg/ambiguity-identification", "34-37",
 "What kind of ambiguity is in each: 'Time flies like an arrow', 'She saw the man with the telescope', 'I bought fresh bread and milk'?",
 r"""**1. "Time flies like an arrow": part-of-speech ambiguity** (which in turn creates different structures).
- Usual reading: *time* = noun, *flies* = verb, *like* = preposition ("time passes quickly").
- Other readings: *time* = verb (imperative: "measure the speed of flies the way an arrow would"), or *time flies* = noun compound and *like* = verb ("a kind of fly that likes arrows").
- Resolving the **POS tags** largely decides the tree.

**2. "She saw the man with the telescope": attachment ambiguity** (PP attachment).
- [VP saw [NP the man] [PP with the telescope]]: she **used** the telescope to see him.
- [VP saw [NP the man [PP with the telescope]]]: the man **had** the telescope.
- Every word has the same POS in both readings; only the **attachment point** of the PP differs.

**3. "I bought fresh bread and milk": coordination ambiguity.**
- [fresh [bread and milk]]: both are fresh.
- [[fresh bread] and [milk]]: only the bread is described as fresh.

**How a parser handles these:** CKY represents all the readings in its table; a neural span-based parser (or a probabilistic one) **scores** them and picks the most plausible, using context and knowledge learned from treebanks."""),

("e", "Subcategorisation frames", "cfg/subcat-frames", "17-19",
 "Give the subcategorisation frames of 'sleep', 'put' and 'tell', and explain which strings a grammar without subcategorisation would wrongly accept.",
 r"""**Frames (which arguments follow the verb):**

| Verb | Frame | Example |
|---|---|---|
| sleep | ∅ (intransitive) | *The baby slept.* |
| put | NP PP | *Put* [*the book*]$_{NP}$ [*on the shelf*]$_{PP}$ |
| tell | NP S | *Tell* [*me*]$_{NP}$ [*the flight is late*]$_S$ |
| tell | NP NP | *Tell* [*me*]$_{NP}$ [*a story*]$_{NP}$ |

A verb can have **several frames** (*tell*), and a verb class is defined by its **set** of frames.

**Without subcategorisation**, generic rules like VP → Verb, VP → Verb NP, VP → Verb NP PP apply to **any** verb, so the grammar overgenerates:
- *\*The baby slept the bed* (VP → Verb NP with *sleep*)
- *\*Put the book* (VP → Verb NP: missing the required location)
- *\*Put* (VP → Verb)
- *\*Tell on the shelf* (VP → Verb PP)

**Fixes:**
- **Split verb categories**: Verb-intrans, Verb-NP-PP, Verb-NP-S... with rules like VP → Verb-NP-PP NP PP. This works in a plain CFG but multiplies the rules.
- **Features**: e.g. IV vs TV as in NLTK's grammar, or a SUBCAT feature listing the required arguments, keeping the grammar compact.

Modern grammars distinguish **hundreds** of such verb classes."""),

("e", "Choosing the best tree from span scores", "cfg/span-scores-numeric", "57-58",
 "A span-based parser gives the scores s(0,2,NP)=4, s(2,3,VP)=1, s(0,3,S)=3 for Tree A = {(0,2,NP),(2,3,VP),(0,3,S)} and s(0,1,NP)=2, s(1,3,VP)=1.5, s(0,3,S)=3 for Tree B = {(0,1,NP),(1,3,VP),(0,3,S)}. Ignoring word-level spans, which tree is chosen?",
 r"""**Tree score:** the **sum** of the scores of its labelled spans:

$$s(T) = \sum_{(i,j,l)\in T} s(i,j,l)$$

**Tree A:** split after word 2.

$$s(A) = s(0,2,\text{NP}) + s(2,3,\text{VP}) + s(0,3,\text{S}) = 4 + 1 + 3 = 8$$

**Tree B:** split after word 1.

$$s(B) = s(0,1,\text{NP}) + s(1,3,\text{VP}) + s(0,3,\text{S}) = 2 + 1.5 + 3 = 6.5$$

**Chosen:** $\hat{T} = \operatorname{argmax}_T s(T) = $ **Tree A** (8 > 6.5).

**As the CKY recursion:** for span (0,3),

$$s_{best}(0,3) = \max_l s(0,3,l) + \max_k [s_{best}(0,k) + s_{best}(k,3)]$$

The label part is the same (S, 3) for both; the split part compares $k = 2$ ($4 + 1 = 5$) with $k = 1$ ($2 + 1.5 = 3.5$), so $k = 2$ wins.

**Interpretation:** for a sentence like *the flight left*, the classifier is very confident that *the flight* (0,2) is an NP, which makes the split after word 2 more attractive than treating *the* alone as an NP."""),

("c", "Hand-written grammars vs treebank grammars", "cfg/handwritten-vs-treebank", "9, 22-33",
 "Compare hand-written grammars like L0 with grammars extracted from a treebank.",
 r"""**Hand-written grammars** (L0, L1, feature grammars)
- Written by linguists or engineers rule by rule.
- **Compact** and **recursive** (Nominal → Nominal Noun, VP → VP PP).
- Can encode **constraints** explicitly: agreement, subcategorisation, through features.
- Coverage is **limited**: hard to anticipate every construction of real text, so they **undergenerate** on real data and often **overgenerate** too.
- No information about **which** rules are common.

**Treebank grammars** (e.g. from the Penn Treebank)
- **Extracted automatically**: take the local rule at every node of every tree.
- **Very flat**, with little recursion, and **huge**: about 4,500 VP rules in the Penn Treebank.
- **Broad coverage** of real text (1M words of WSJ), though still not complete.
- Rule **frequencies** are available, so probabilities can be estimated.
- No explicit features: agreement is not checked.

| | Hand-written | Treebank |
|---|---|---|
| Size | small | thousands of rules |
| Structure | recursive | flat |
| Coverage | narrow | broad |
| Constraints | explicit (features) | implicit (frequencies) |
| Effort | expert writing | annotation of a corpus |

**Today:** neural parsers trained on treebanks go further and drop explicit rules entirely, learning span scores instead."""),

("e", "Why CKY runs in cubic time", "cfg/cky-complexity", "38, 48",
 "What is the time complexity of the CKY algorithm, and why is it so much better than enumerating parse trees?",
 r"""**From the pseudocode:**

```
for j <- 1 to n                   # end of span
  for i <- j-2 down to 0          # start of span
    for k <- i+1 to j-1           # split point
      for each rule A -> B C ...  # grammar rules
```

- There are $O(n^2)$ cells $[i, j]$ (pairs of positions).
- For each cell, there are $O(n)$ possible split points $k$.
- For each split, the grammar rules are checked: a factor $|G|$.

**Total:** $O(n^3 \cdot |G|)$, **cubic** in sentence length.

**Example:** a 20-word sentence needs on the order of $20^3 / 6 \approx 1{,}300$ (cell, split) combinations, each checking the rules.

**Why enumerating trees is hopeless:** the number of possible binary trees over $n$ words grows **exponentially** (the Catalan numbers: about 1.8 billion trees for $n = 20$). Real sentences with several PPs and coordinations can have thousands of valid parses.

**Why CKY avoids this:** **dynamic programming**. Thanks to the **context-free** property, a constituent found once in $[i, k]$ can be reused in every larger constituent containing it, without re-analysis. Shared subtrees are stored once, so all parses are represented in polynomial space.

**Caveat:** *listing* all parses at the end can still be exponential; finding the **best** parse (neural or probabilistic CKY) stays $O(n^3)$."""),

("c", "CFGs for programming languages vs natural language", "cfg/programming-vs-natural", "2, 5, 34-37",
 "Context-free grammars are used for both programming languages and natural language. How do the two uses differ?",
 r"""**Shared foundation:** both use CFGs (also called **Backus-Naur form** in computer science) with terminals, non-terminals, rules and a start symbol, and both produce parse trees.

**Programming languages**
- The grammar **is** the language: it is designed first, and a program is valid exactly when the grammar derives it.
- Designed to be **unambiguous** (or ambiguity is resolved by fixed rules like operator precedence), so each program has **one** parse tree.
- Usually restricted to grammar classes that allow **fast, linear-time** parsing (LL, LR parsers).
- Syntax errors are rejected outright.

**Natural language**
- The grammar is a **model** of a language that existed first; it may **overgenerate** or **undergenerate**.
- **Massively ambiguous**: POS ambiguity, attachment and coordination ambiguity; long sentences can have thousands of parses.
- Needs general algorithms like **CKY** ($O(n^3)$) that handle any CFG, plus **disambiguation** by scoring (neural span-based parsing).
- Constraints like **agreement** and **subcategorisation** need extra mechanisms (features).
- Real input contains errors and novel constructions, so robustness matters more than strict rejection.

| | Programming | Natural |
|---|---|---|
| Grammar status | definition | approximation |
| Ambiguity | avoided | pervasive |
| Parsing | linear time | cubic (CKY) + scoring |
| Invalid input | rejected | must still be handled |"""),

("e", "Writing feature rules for subcategorisation", "cfg/feature-subcat-rules", "28-29",
 "How does a feature grammar like NLTK's feat0 use IV and TV categories to reject 'Kim disappears the dog' and 'the girls likes'?",
 r"""**Relevant rules:**

```
S -> NP[NUM=?n] VP[NUM=?n]
VP[TENSE=?t, NUM=?n] -> IV[TENSE=?t, NUM=?n]
VP[TENSE=?t, NUM=?n] -> TV[TENSE=?t, NUM=?n] NP
```

**Lexicon:** *disappears* = IV[TENSE=pres, NUM=sg]; *likes* = TV[TENSE=pres, NUM=sg]; *Kim* = PropN[NUM=sg]; *girls* = N[NUM=pl]; *the* = Det[NUM=?].

**"Kim disappears the dog": subcategorisation violation.**
- *disappears* is an **IV** (intransitive verb).
- The only VP rule taking an object NP requires a **TV**.
- The IV rule allows no following NP, so *disappears the dog* can't be a VP. **Rejected.**
- (*Kim disappears* alone is accepted.)

**"the girls likes": two problems.**
- *likes* is a **TV**, so it needs an object NP: VP → TV NP can't apply with nothing after it.
- Even with an object (*the girls likes Kim*), agreement fails: the NP is NUM=pl (from *girls*), the VP is NUM=sg (from *likes*), and the S rule requires the same ?n. **Rejected.**
- *the girls like Kim* is accepted: TV[NUM=pl], VP[NUM=pl], matching NP[NUM=pl].

**Point:** separating **IV** and **TV** is category splitting for subcategorisation, while number and tense are handled with feature **variables**, so a few rules capture many constraints."""),

("e", "Deriving a sentence with L0", "cfg/l0-derivation", "9-13",
 "Give a derivation and bracketed parse of 'I want a flight from Los Angeles' using the L0 grammar.",
 r"""**Relevant L0 rules:** S → NP VP; NP → Pronoun | Proper-Noun | Det Nominal; Nominal → Noun; VP → Verb NP PP; PP → Preposition NP.

**Derivation** (rewriting the leftmost non-terminal at each step):
1. S
2. → NP VP
3. → Pronoun VP
4. → *I* VP
5. → *I* Verb NP PP
6. → *I want* NP PP
7. → *I want* Det Nominal PP
8. → *I want a* Nominal PP
9. → *I want a* Noun PP
10. → *I want a flight* PP
11. → *I want a flight* Preposition NP
12. → *I want a flight from* NP
13. → *I want a flight from* Proper-Noun
14. → *I want a flight from Los Angeles*

**Bracketed parse:**

```
[S [NP [Pronoun I]]
   [VP [Verb want]
       [NP [Det a] [Nominal [Noun flight]]]
       [PP [Preposition from] [NP [Proper-Noun Los Angeles]]]]]
```

**Remark:** L0 has no rule NP → NP PP or Nominal → Nominal PP, so the PP can only attach to the **VP**, as an argument of *want*. Semantically, *from Los Angeles* describes the flight, so a better grammar (like L1, which has Nominal → Nominal PP) would also allow the NP attachment, and then the sentence would be ambiguous."""),
]

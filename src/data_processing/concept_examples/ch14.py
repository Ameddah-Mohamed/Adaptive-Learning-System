"""Chapter 14 (Dependency parsing) concept examples."""

CHAPTER = 14
PREFIX = "CONCEPT-DEP"
SOURCE = "Chapter 14_Dependency Parsing (slides)"

TRAIN = [
("e", "Dependency grammars", "dep/dependency-grammar", "2-3",
 "What is a dependency grammar?",
 r"""**Dependency grammars** are an important family of grammar formalisms in which the syntactic structure of a sentence is described **solely in terms of directed binary grammatical relations between the words**.

**Key properties:**
- Relations are drawn as **directed, labelled arcs** from **heads** to **dependents**.
- There are **no phrasal constituents** (no NP, VP nodes): only words and the links between them.
- A special **root** node marks the root of the tree, i.e. the **head of the entire structure**, usually the main verb.
- A dependency is a **binary, asymmetrical** relation between two tokens: one is the head, the other depends on it.

**Example:** *United canceled the morning flights to Houston*
- root → *canceled*
- *canceled* → *United* (nsubj)
- *canceled* → *flights* (obj)
- *flights* → *the* (det), *flights* → *morning* (compound), *flights* → *Houston* (nmod)
- *Houston* → *to* (case)

**Why they are popular in NLP:**
- the relations are a **good proxy for semantic relationships** between words (who did what to whom),
- they handle languages with **relatively free word order** well."""),

("e", "Why dependency grammars are widely used", "dep/why-dependency", "2",
 "Why are dependency grammars currently more common than constituency grammars in NLP?",
 r"""**1. Relations approximate meaning.** A dependency arc directly links a predicate to its arguments and modifiers: *canceled* → *United* (subject), *canceled* → *flights* (object). This is close to a **predicate-argument structure**, cancel(United, flights), which is what applications like information extraction and question answering need. In a constituency tree, the same information is implicit in the tree configuration and must be worked out.

**2. Free word order.** In languages with **relatively free word order** (e.g. Czech, Russian, Turkish, and Arabic to some extent), the same relation can appear in many orders: subject before or after the verb, object fronted, and so on.
- A constituency grammar would need a **separate rule for each order**: S → NP VP, S → VP NP, ...
- A dependency analysis just records **an arc from the verb to its subject**, whatever its position. One relation type abstracts away from word order.

**3. Simpler structures.** A dependency tree has exactly one node per word: no intermediate phrase nodes, no artificial categories. This makes trees easier to annotate consistently across languages (as in Universal Dependencies) and parsers fast (transition-based parsing is linear in sentence length)."""),

("c", "Dependency vs constituency structure", "dep/dependency-vs-constituency", "2, 12-14",
 "How does a dependency tree differ from a constituency (phrase-structure) tree?",
 r"""**Constituency tree**
- Nodes are **phrases** (S, NP, VP, PP) and words.
- Shows how words **group** into nested constituents.
- Grammatical functions (subject, object) are **implicit**: the subject is "the NP directly under S".
- Produced with a CFG, e.g. by CKY ($O(n^3)$).

**Dependency tree**
- Nodes are **only the words** (plus ROOT).
- **Directed, labelled arcs** from **heads** to **dependents**.
- Grammatical functions are **explicit labels**: nsubj, obj, det, nmod.
- Often produced by **transition-based** parsers in linear time.

**Example:** *United canceled the flight*

Constituency:
```
[S [NP United] [VP [V canceled] [NP [Det the] [N flight]]]]
```

Dependency:
```
root -> canceled
canceled -nsubj-> United
canceled -obj-> flight
flight -det-> the
```

| | Constituency | Dependency |
|---|---|---|
| Nodes | phrases + words | words only |
| Relations | part-of (nesting) | head-dependent |
| Function labels | implicit | explicit |
| Free word order | many rules | handled naturally |

The two are related: given **head rules** (which child of each phrase is its head), a constituency tree can be converted into a dependency tree."""),

("e", "Heads and dependents", "dep/heads-dependents", "6",
 "What are heads and dependents in a dependency relation?",
 r"""The **head** and the **dependent** are the two arguments of a traditional **grammatical relation**.

- **Head:** the **central, organising word** of the relation. It determines the syntactic and semantic role of the combination: a verb heads its clause, a noun heads its noun phrase.
- **Dependent:** a word that **modifies or completes** the head: an argument (subject, object) or a modifier (adjective, determiner, prepositional phrase).

**Dependency grammars make this explicit** by **directly linking each head to the words that are immediately dependent on it**, with an arc pointing from head to dependent.

**Examples:**
- *cheapest flight*: head *flight*, dependent *cheapest* (amod).
- *United canceled*: head *canceled*, dependent *United* (nsubj).
- *the flight*: head *flight*, dependent *the* (det).

**Tests for the head:**
- the head can often stand for the whole phrase: "the cheapest **flight**" → "**flight**";
- the head determines agreement and how the phrase combines with the rest of the sentence.

**Labels:** each arc also says what **grammatical function** the dependent plays with respect to its head: subject, direct object, indirect object, determiner, and so on. Linguists have developed relation taxonomies that go well beyond subject and object."""),

("e", "Universal Dependencies", "dep/universal-dependencies", "6, 15",
 "What is the Universal Dependencies project?",
 r"""**Universal Dependencies (UD)** is an **open community effort** to annotate dependency structures (and other aspects, such as POS tags and morphological features) **consistently across many languages**.

**Key facts from the slides:**
- It covers **100+ languages**.
- It uses a shared inventory of **37 dependency relations**.
- It is the **largest open community project** for building dependency treebanks, with almost **200 treebanks** (universaldependencies.org).

**Why a universal scheme matters:**
- The same labels (nsubj, obj, amod, case...) mean the same thing in every language, so parsers and tools can be developed and compared **across languages**.
- It enables **cross-lingual** work: training a parser on one language and applying it to a related one, or studying how languages differ.
- It provides training data for many low-resource languages.

**Design choices:** UD favours relations between **content words** (nouns, verbs, adjectives). Function words like prepositions and determiners attach to the content word they go with: in *flight to Houston*, *Houston* is the dependent of *flight* (nmod) and *to* is attached to *Houston* as a case marker (case).

The relations are grouped into clausal argument relations, nominal modifier relations, and others (like conj and cc)."""),

("e", "Clausal argument relations", "dep/clausal-arguments", "7-8",
 "What are the main clausal argument relations in Universal Dependencies?",
 r"""**Clausal argument relations** link a predicate (usually a verb) to its **arguments**.

| Relation | Meaning | Example (head → dependent) |
|---|---|---|
| **nsubj** | nominal subject | *United **canceled** the flight*: canceled → United |
| **obj** | direct object | *United **diverted** the flight to Reno*: diverted → flight |
| **iobj** | indirect object | *We **booked** her the flight to Miami*: booked → her |
| **ccomp** | clausal complement | *I **think** that the flight is late*: think → late (the head of the clause) |

**Notes:**
- In *We booked her the flight*, *booked* has **three** arguments: nsubj (*We*), iobj (*her*, the beneficiary) and obj (*flight*).
- **ccomp** is used when the argument is a whole **clause** rather than a noun phrase: the dependent is the head word of that clause.

**Why they matter:** these relations correspond closely to **semantic roles**. From *canceled* → nsubj *United* and *canceled* → obj *flights*, we can read off a predicate-argument structure: cancel(United, flights), with United as the **agent** and the flights as what is cancelled."""),

("e", "Nominal modifier relations", "dep/nominal-modifiers", "7-8",
 "What are the nominal modifier relations nmod, amod, appos, det and case?",
 r"""**Nominal modifier relations** attach words that modify a **noun**.

| Relation | Meaning | Example |
|---|---|---|
| **nmod** | nominal modifier | *flight to **Houston***: flight → Houston |
| **amod** | adjectival modifier | *Book the **cheapest** flight*: flight → cheapest |
| **appos** | appositional modifier | *United, **a unit of UAL**, matched the fares*: United → unit |
| **det** | determiner | ***The** flight was canceled*, ***Which** flight was delayed?*: flight → The / Which |
| **case** | prepositions, postpositions, case markers | *Book the flight **through** Houston*: Houston → through |

**The nmod + case pattern:** UD attaches the **content word** to the noun it modifies, and the **preposition to its own noun**:

```
flight -nmod-> Houston
Houston -case-> to
```

rather than making the preposition the head. This keeps the analysis parallel across languages: where English uses a preposition (*to Houston*), another language may use a case ending on the noun itself, and the same nmod arc applies.

**Related:** **compound** links nouns in noun compounds: *We took the **morning** flight*: flight → morning."""),

("e", "Coordination in dependency structures", "dep/coordination", "7-8",
 "How are coordinated phrases represented with the conj and cc relations?",
 r"""**conj** (conjunct) links coordinated elements; **cc** (coordinating conjunction) attaches the conjunction word.

**Example:** *We flew to Denver and drove to Steamboat.*

In UD, the **first conjunct is the head** of the coordination:
- *flew* → *drove* (**conj**): the second verb depends on the first,
- *drove* → *and* (**cc**): the conjunction attaches to the conjunct that follows it,
- the shared subject *We* attaches to the first conjunct: *flew* → *We* (nsubj),
- each verb keeps its own modifiers: *flew* → *Denver*, *drove* → *Steamboat* (each with *to* as case).

**Noun coordination works the same way:** *flights to Denver and Boston*: *Denver* → *Boston* (conj), *Boston* → *and* (cc).

**Why not make *and* the head?** UD prefers **content words** as heads: *and* carries little meaning on its own, while the conjuncts do. Making the first conjunct the head also keeps the tree a proper tree (every word one head).

**Limitation:** this representation doesn't always show clearly what a modifier attaches to: in *old men and women*, if *old* attaches to *men*, it is unclear whether it also applies to *women*, the coordination ambiguity seen in constituency parsing."""),

("e", "Dependency analysis of a full sentence", "dep/full-example", "8, 13",
 "Give the full labelled dependency analysis of 'United canceled the morning flights to Houston'.",
 r"""**Arcs (head → dependent, label):**

| Head | Dependent | Relation |
|---|---|---|
| ROOT | canceled | root |
| canceled | United | nsubj |
| canceled | flights | obj |
| flights | the | det |
| flights | morning | compound |
| flights | Houston | nmod |
| Houston | to | case |

**As a tree:**

```
ROOT
 └─ canceled
     ├─ nsubj: United
     └─ obj: flights
         ├─ det: the
         ├─ compound: morning
         └─ nmod: Houston
                  └─ case: to
```

**Checks:**
- **One root:** *canceled*, the main verb, is the only word attached to ROOT.
- **Each word has exactly one head:** 7 words, 7 arcs.
- **Unique path** from ROOT to every word, e.g. ROOT → canceled → flights → Houston → to.
- **Projective:** the arcs can be drawn above the sentence without crossing.

**Meaning:** reading the arcs of the verb gives the predicate-argument structure cancel(United, the morning flights to Houston): *United* is the one who cancels, and *flights*, with all its modifiers, is what is cancelled."""),

("e", "From dependencies to predicates and semantic roles", "dep/predicate-argument", "9-11",
 "How does a dependency parse relate to predicate-argument structure and semantic roles?",
 r"""**From the parse:** in *United canceled the morning flights to Houston*, the verb *canceled* has two core dependents: nsubj *United* and obj *flights* (with its whole subtree). This directly gives a **predicate-argument structure**:

cancel("United", "the morning flights to Houston")

**Abstracting the predicate:** the predicate can be normalised to a meaning rather than a word form: *canceled*, *called off*, *scrapped* all express the same event, e.g. to_call_off(...).

**Semantic roles:** go one step further and name **what role** each argument plays:

to_call_off(agent = "United", event = "the morning flights to Houston")

- *United* is the **agent**: the one performing the action.
- *the morning flights to Houston* is what is cancelled.

**Why dependencies help:** the subject and object arcs are close to these roles, and stay the same even when word order changes. In a passive sentence, *The flights were canceled by United*, the syntactic subject is *flights*, but the parse (with passive-specific labels) still allows the roles to be recovered: United remains the agent.

This is why dependency relations are called a **good proxy for semantic relationships**, and why they are used for information extraction and question answering."""),

("e", "Dependency structures as graphs", "dep/graph-formalism", "12",
 "How is a dependency structure defined formally as a graph?",
 r"""A dependency structure is a **directed graph**:

$$G = (V, A)$$

- **$V$:** a set of **vertices**. We assume they correspond to:
  - the **words** of a sentence,
  - **punctuation** tokens,
  - or, for **morphologically complex languages**, **stems and affixes** (e.g. in Arabic or Turkish, a single written word can contain a verb, an object pronoun and a conjunction, which may need separate vertices).
- **$A$:** a set of **ordered pairs of vertices**, called **arcs**. An arc $(h, d)$ goes from the head $h$ to the dependent $d$. In a labelled structure, each arc also carries a relation label.

$A$ captures the **head-dependent** relations and the **grammatical functions** between the elements of $V$.

**Example:** *She booked flights*
- $V = \{\text{ROOT}, \textit{She}, \textit{booked}, \textit{flights}\}$
- $A = \{(\text{ROOT}, \textit{booked}), (\textit{booked}, \textit{She}), (\textit{booked}, \textit{flights})\}$

**Not every graph is a valid dependency tree:** additional constraints are imposed (a single root, one head per word, a unique path from the root), which turn the graph into a **tree**."""),

("e", "Constraints on dependency trees", "dep/tree-constraints", "13",
 "What constraints must a dependency graph satisfy to be a dependency tree?",
 r"""A dependency tree is a directed graph $G = (V, A)$ satisfying three restrictions:

1. **A single designated ROOT node with no incoming arcs.** The root is the head of the whole structure.

2. **Every vertex except the root has exactly one head** (parent, governor), i.e. **exactly one incoming arc**.

3. **There is a unique path from ROOT to every vertex.**

**What they guarantee:**
- Every word is **connected** to the structure (reachable from ROOT).
- There are **no cycles**: following heads upwards from any word always ends at ROOT.
- The structure is a **tree**: $n$ words give exactly $n$ arcs (one incoming arc per word).

**Violations:**
- *She* with two heads, *reads* → *She* and *books* → *She*: violates constraint 2.
- A cycle *a* → *b* → *a*: no path from ROOT reaches them, violating constraint 3.
- Two words attached to ROOT: allowed by some formalisms, but UD requires a single word to depend on ROOT.

**Why these constraints matter for parsing:** they define the search space. Transition-based parsers guarantee them by construction: each LEFTARC or RIGHTARC gives a word its one head and removes it from the stack, so it can never receive a second head."""),

("e", "Projectivity", "dep/projectivity", "14",
 "What does it mean for a dependency arc or tree to be projective?",
 r"""**Projective arc:** an arc from a head to a dependent is **projective** if there is a **path from the head to every word that lies between the head and the dependent** in the sentence.

**Projective tree:** a dependency tree is projective if **all its arcs** are projective.

**Practical test:** a tree is projective if it can be **drawn with no crossing edges** when all arcs are drawn above the sentence in word order.

**Example of a projective tree:** *United canceled the morning flights to Houston*. Every arc's span contains only words that descend from its head. For *canceled* → *flights*, the words in between, *the* and *morning*, both hang from *flights*, which descends from *canceled*.

**Non-projective example (slides):** in *JetBlue canceled our flight this morning which was already late*, the arc from *flight* to its modifier *late* is **non-projective**: the words in between, *this* and *morning*, are not reachable from *flight* (they depend on *canceled*). Drawn above the sentence, the arc *flight* → *late* crosses the arc *canceled* → *morning*.

**Why it matters:**
- many valid constructions produce **non-projective** trees, especially in languages with **flexible word order**,
- the basic **transition-based** parsers can **only produce projective trees**."""),

("e", "Why transition-based parsers produce only projective trees", "dep/transition-projective-limit", "14, 18",
 "Why can't the basic arc-standard transition-based parser produce non-projective trees?",
 r"""**The parser's operations:** LEFTARC and RIGHTARC can only create an arc between the **top two elements of the stack**, and the stack always holds words in their **original sentence order**.

**Consequence:** when an arc is created between two stack words, every word that originally lay **between** them must already have been **removed** from the stack. A word is only removed when it receives its head through an arc, and since it lay between the two words, it got that head **inside the span**, so it ends up under one of the two words being linked. Every word between a head and its dependent is therefore a descendant of the head: the arc is **projective**.

**A non-projective arc is impossible:** in *JetBlue canceled our flight this morning which was already late*, linking *flight* with *late* would require *this* and *morning* to be gone from the stack. But they depend on *canceled*, which is **below** *flight* on the stack. The parser can't attach *morning* to *canceled* without first removing *flight*, and once *flight* is removed, it can't get the dependent *late*.

**Practical impact:** for English most trees are projective, so this costs little. For languages with **free word order**, a noticeable share of sentences are non-projective. Fixes include extra transitions (e.g. SWAP) or graph-based parsers."""),

("e", "Dependency treebanks", "dep/dependency-treebanks", "15",
 "How are dependency treebanks created?",
 r"""Dependency treebanks pair sentences with their **dependency trees**. They are created in three ways:

1. **Direct human annotation:** annotators **directly produce** dependency structures for a corpus, following detailed guidelines.

2. **Hand-correction of automatic output:** an automatic parser produces initial trees, then **annotators correct** them. Faster than annotating from scratch, but there is a risk of keeping the parser's mistakes.

3. **Deterministic conversion from constituency treebanks:** existing **constituent-based** treebanks (like the Penn Treebank) are translated into dependency trees automatically, using **head rules** that identify the head child of each phrase. This was the case for a few **early** dependency treebanks.

**The largest open project:** **Universal Dependencies** (universaldependencies.org), with almost **200 treebanks** in 100+ languages, using a consistent annotation scheme.

**Uses:**
- **training** dependency parsers, including the **oracle** of transition-based parsers,
- **evaluating** parsers against gold trees,
- cross-lingual linguistic studies.

**Note:** converted treebanks inherit the original annotation choices, so consistent cross-language guidelines like UD's matter for comparability."""),

("e", "Transition-based parsing", "dep/transition-based-idea", "16-17",
 "What is the basic idea of transition-based dependency parsing?",
 r"""**Inspiration: shift-reduce parsing** from compilers. Process the sentence **one word at a time**, using a **stack** as memory for words that are still waiting for their heads or dependents.

**Elements:**
- **S, the stack:** initialised with **ROOT**.
- **B, the input buffer:** initialised with the tokens $w_1, w_2, \dots, w_n$ of the sentence.
- **A, the set of dependency arcs:** initially empty.
- **T, the transitions (actions):** operations that change the stack, buffer and arcs.

**How it works:**
- The parser walks through the sentence **left to right**, successively **shifting** words from the buffer onto the stack.
- At each step it examines the **top two elements of the stack**.
- An **oracle** (a trained classifier) decides which transition to apply: create an arc between the two top words (LEFTARC or RIGHTARC), or SHIFT the next word.

**When it ends:** when the buffer is empty and only ROOT remains on the stack. The arcs in $A$ form the dependency tree.

**Why it's attractive:**
- **Fast:** each word is shifted once and attached once, so a sentence of $n$ words needs $2n$ transitions: **linear time**.
- **Simple:** all the linguistic knowledge is in the oracle, which can be any classifier."""),

("e", "Parser configurations", "dep/configuration", "19",
 "What is a configuration in a transition-based dependency parser?",
 r"""A **configuration** represents the **current state of the parse**. It consists of three parts:
1. the **stack** (of words being processed),
2. the **input buffer** of remaining words or tokens,
3. the **set of relations** (arcs) built so far, representing a partial dependency tree.

**Initial configuration:**

$$\{[\text{ROOT}],\ [w_1, w_2, \dots, w_n],\ []\}$$

**Final (goal) configuration:** the buffer is empty, only ROOT remains on the stack (the slides say the stack and word list "should be empty", apart from ROOT), and the set of relations is the **final parse**.

**Parsing** = making a **sequence of transitions** through the space of possible configurations, from the initial one to a final one.

**Example (intermediate configuration)** for *United canceled the morning flights to Houston*:
- Stack: [ROOT, canceled, flights]
- Buffer: [to, Houston]
- Arcs: canceled → United, flights → morning, flights → the

At this point *flights* still needs its dependent *Houston*, so the correct transition is **SHIFT**.

**For the oracle:** the configuration is the **input** of the classifier. Features (or neural representations) of the top stack words and the first buffer word are extracted from it to predict the next transition."""),

("e", "The LEFTARC transition", "dep/leftarc", "18",
 "What does the LEFTARC transition do?",
 r"""**LEFTARC** asserts a **head-dependent relation** between the **word at the top of the stack** (the head) and the **second word** on the stack (the dependent), then **removes the second word** from the stack.

With stack $[\dots, s_2, s_1]$ ($s_1$ on top):
- add the arc $s_1 \rightarrow s_2$,
- the stack becomes $[\dots, s_1]$.

The arc points **left** in the sentence: the dependent $s_2$ comes **before** its head $s_1$.

**Example:** stack [ROOT, book, the, morning, flight].
- LEFTARC: *flight* → *morning*; stack [ROOT, book, the, flight].
- LEFTARC: *flight* → *the*; stack [ROOT, book, flight].

**Typical uses in English:** determiners, adjectives and noun modifiers before nouns (*the* ← *flight*), subjects before verbs (*United* ← *canceled*).

**Precondition:** LEFTARC **cannot be applied when ROOT is the second element** of the stack, because ROOT cannot have an incoming arc (it would become a dependent). It also needs **at least two elements** on the stack.

**Why removing the dependent is safe:** $s_2$ has now received its one head. Since it lies to the left of $s_1$, any dependents it had between them must already have been attached (they were removed from the stack before)."""),

("e", "The RIGHTARC transition", "dep/rightarc", "18",
 "In arc-standard parsing, which word becomes the head when RIGHTARC is applied, and what is removed from the stack?",
 r"""**RIGHTARC** asserts a **head-dependent relation** between the **second word** on the stack (the head) and the **word at the top** (the dependent), then **removes the top word** from the stack.

With stack $[\dots, s_2, s_1]$:
- add the arc $s_2 \rightarrow s_1$,
- the stack becomes $[\dots, s_2]$.

The arc points **right**: the dependent $s_1$ comes **after** its head $s_2$.

**Examples from the slides' trace** (*Book me the morning flight*):
- stack [ROOT, book, me] → RIGHTARC: *book* → *me*; stack [ROOT, book].
- stack [ROOT, book, flight] → RIGHTARC: *book* → *flight*.
- stack [ROOT, book] → RIGHTARC: ROOT → *book* (the final step).

**Typical uses in English:** objects after verbs, prepositional modifiers after nouns, and the final attachment of the main verb to ROOT.

**Precondition:** needs at least **two elements** on the stack. Unlike LEFTARC, it may be applied when ROOT is second; this is how the head of the sentence is attached.

**Caution (important for the oracle):** once $s_1$ is removed, it can **no longer receive dependents**. So RIGHTARC should only be applied after the top word has collected **all its own dependents**; otherwise those dependents can never be attached."""),

("e", "The SHIFT transition and preconditions", "dep/shift-preconditions", "18",
 "What does SHIFT do, and what preconditions restrict the transitions?",
 r"""**SHIFT:** remove the word at the **front of the input buffer** and **push it onto the stack**. No arc is created. It is used when the top two stack words should not (yet) be linked, so the parser needs to read further.

**Example:** stack [ROOT, book], buffer [the, morning, flight] → SHIFT → stack [ROOT, book, the], buffer [morning, flight].

**Preconditions on the three operators:**

| Transition | Requires |
|---|---|
| LEFTARC | at least 2 elements on the stack, and the second element is **not ROOT** |
| RIGHTARC | at least 2 elements on the stack |
| SHIFT | a **non-empty buffer** |

**Why each one:**
- LEFTARC with ROOT second would make ROOT a dependent, but ROOT **can't have incoming arcs**.
- Arc operations need **two words** to link.
- SHIFT needs a word to move.

**Consequences:**
- At the start, stack [ROOT] and the buffer full: **only SHIFT** is possible.
- At the end, buffer empty: only arc operations are possible, until only ROOT is left.

These preconditions ensure that every sequence of legal transitions produces a **valid dependency tree**: a single root, one head per word, no cycles."""),

("c", "LEFTARC vs RIGHTARC", "dep/leftarc-vs-rightarc", "18",
 "What is the difference between LEFTARC and RIGHTARC in transition-based parsing?",
 r"""Both create an arc between the **top two stack elements** $s_2$ (second) and $s_1$ (top), and both **remove the dependent** from the stack. They differ in **which word is the head**.

**LEFTARC**
- Head: $s_1$ (top). Dependent: $s_2$.
- Arc $s_1 \rightarrow s_2$: the dependent is to the **left** of its head.
- Removes $s_2$; $s_1$ stays and can take more dependents.
- Not allowed when $s_2$ is ROOT.
- Example: [..., the, flight] → *flight* → *the*.

**RIGHTARC**
- Head: $s_2$ (second). Dependent: $s_1$.
- Arc $s_2 \rightarrow s_1$: the dependent is to the **right** of its head.
- Removes $s_1$; it can no longer take dependents, so it must be **complete**.
- Allowed with ROOT as $s_2$ (attaching the sentence head).
- Example: [..., book, flight] → *book* → *flight*.

| | LEFTARC | RIGHTARC |
|---|---|---|
| Head | top | second |
| Dependent position | left of head | right of head |
| Removed | second word | top word |
| ROOT second? | forbidden | allowed |

**Mnemonic:** the name gives the **direction of the arc** as drawn over the sentence: a left arc points from a word back to an earlier word; a right arc points forward."""),

("e", "The transition-based parsing algorithm", "dep/parse-algorithm", "19-20",
 "Explain the generic transition-based dependency parsing algorithm and its properties.",
 r"""```
function DEPENDENCYPARSE(words) returns dependency tree
  state <- {[root], [words], []}     ; initial configuration
  while state not final
    t <- ORACLE(state)               ; choose a transition
    state <- APPLY(t, state)         ; apply it
  return state
```

**At each step:**
1. consult an **oracle** that gives the transition to use (LEFTARC, RIGHTARC or SHIFT) for the current configuration,
2. **apply** that transition, producing a new configuration.

**Termination:** when all the words have been consumed (empty buffer) and **ROOT is the only element left** on the stack. The arcs collected form the parse.

**Properties:**
- **Greedy:** the oracle gives a **single choice** at each step and the parser commits to it. **No other options are explored, no backtracking** is used, and a **single parse** is returned.
- **Linear time:** every word is shifted once and removed once (when it gets its head), so a sentence of $n$ words needs exactly $2n$ transitions.
- **Always a valid tree:** the preconditions guarantee one head per word and a single root.

**Weakness of greediness:** an early mistake (e.g. attaching a word to the wrong head) **can't be undone** and may cause further errors. Extensions use beam search to keep several candidate configurations.

All the "intelligence" is in the **oracle**, a classifier trained on treebank data."""),

("e", "Trace of 'Book me the morning flight' (first steps)", "dep/trace-part1", "21-24",
 "Trace the first steps of the transition-based parse of 'Book me the morning flight'.",
 r"""**Target tree:** ROOT → *book*; *book* → *me*; *book* → *flight*; *flight* → *the*; *flight* → *morning*.

| Step | Stack | Buffer | Action | Arc added |
|---|---|---|---|---|
| 0 | [root] | [book, me, the, morning, flight] | SHIFT | |
| 1 | [root, book] | [me, the, morning, flight] | SHIFT | |
| 2 | [root, book, me] | [the, morning, flight] | RIGHTARC | book → me |
| 3 | [root, book] | [the, morning, flight] | SHIFT | |
| 4 | [root, book, the] | [morning, flight] | SHIFT | |
| 5 | [root, book, the, morning] | [flight] | SHIFT | |

**Explanation:**
- **Step 0:** only ROOT is on the stack; SHIFT is the only legal move.
- **Step 1:** stack [root, book]. *book* is the head of the sentence, but it still has dependents to collect, so attaching it to ROOT now would be premature: SHIFT.
- **Step 2:** *me* is a dependent of *book* (the indirect object) and has no dependents of its own: **RIGHTARC**, *book* → *me*; *me* is removed.
- **Steps 3-5:** *book* and *the* are not directly related, and neither are *the* and *morning* (both depend on *flight*, which hasn't been read yet), so the parser keeps shifting.

After step 5 the stack holds *the* and *morning*, waiting for their head *flight*."""),

("e", "Trace of 'Book me the morning flight' (final steps)", "dep/trace-part2", "25-26",
 "How does the transition-based parse of 'Book me the morning flight' finish after all words have been shifted?",
 r"""Continuing from stack [root, book, the, morning] with *flight* in the buffer:

| Step | Stack | Buffer | Action | Arc added |
|---|---|---|---|---|
| 5 | [root, book, the, morning] | [flight] | SHIFT | |
| 6 | [root, book, the, morning, flight] | [] | LEFTARC | flight → morning |
| 7 | [root, book, the, flight] | [] | LEFTARC | flight → the |
| 8 | [root, book, flight] | [] | RIGHTARC | book → flight |
| 9 | [root, book] | [] | RIGHTARC | root → book |
| 10 | [root] | [] | Done | |

**Explanation:**
- **Step 6:** *morning* (second) depends on *flight* (top), to its left: **LEFTARC**.
- **Step 7:** *the* is now second and also depends on *flight*: **LEFTARC** again.
- **Step 8:** *flight* has all its dependents, and is the object of *book*: **RIGHTARC** removes *flight*.
- **Step 9:** *book* has all its dependents; attach it to ROOT with **RIGHTARC** (allowed with ROOT second).
- **Step 10:** empty buffer, only ROOT left: done.

**Count:** 5 words, 5 SHIFTs and 5 arc transitions: **10 = 2n** transitions. The arcs book → me, flight → morning, flight → the, book → flight, root → book form the complete tree."""),

("e", "Why the oracle must be learned", "dep/oracle-training-data", "27",
 "How is training data for a transition-based parser's oracle obtained from a treebank?",
 r"""**The oracle** that greedily selects the next transition is trained by **supervised machine learning**. It needs training examples of the form

**configuration → correct transition**.

**The problem:** treebanks pair **entire sentences with their trees**, not configurations with transitions. There is no list of "at this configuration, do SHIFT".

**The solution: simulate the parser.**
1. Take each training sentence together with its **reference (gold) parse** from the treebank.
2. Run the parsing algorithm, starting from the initial configuration $\{[\text{ROOT}], [w_1, \dots, w_n], []\}$.
3. At each configuration, a **training oracle**, which has access to the gold tree, gives the **correct** transition.
4. Record each (configuration, transition) pair as a training instance, apply the transition, and continue.

**Result:** a sentence of $n$ words yields $2n$ training instances. A treebank of 40,000 sentences gives about a million examples.

**Then:** train a classifier (feature-based or neural) on these instances. At test time, there is no gold tree: the **trained classifier** replaces the training oracle and predicts transitions from features of the configuration alone."""),

("e", "The training oracle's rules", "dep/training-oracle-rules", "28",
 "Given a reference parse, how does the training oracle choose the correct transition?",
 r"""Since the **gold reference parse** is known, the valid head-dependent relations for the sentence are known. At each configuration, with $s_1$ the top of the stack and $s_2$ the second element, the training oracle proceeds in this order:

1. **Choose LEFTARC** if it produces a **correct** head-dependent relation according to the reference parse, i.e. $s_1 \rightarrow s_2$ is in the gold tree.

2. **Otherwise, choose RIGHTARC** if:
   - it produces a **correct** relation ($s_2 \rightarrow s_1$ is in the gold tree), **and**
   - **all the dependents of $s_1$** (the top word) **have already been assigned**.

3. **Otherwise, choose SHIFT.**

**Example:** *Book me the morning flight*, stack [root, book], buffer [me, ...].
- LEFTARC: would make *book* → *root*; not in the gold tree.
- RIGHTARC: root → *book* is correct, but *book* still has unattached dependents (*me*, *flight*), so no.
- → **SHIFT**.

Later, with stack [root, book, me]: RIGHTARC *book* → *me* is correct and *me* has no dependents → **RIGHTARC**.

Following these rules reproduces exactly the gold tree, and the sequence of (configuration, transition) pairs becomes the training data."""),

("e", "Why RIGHTARC must wait for all dependents", "dep/rightarc-condition", "18, 28",
 "Why does the training oracle only choose RIGHTARC once the top word has received all its dependents?",
 r"""**RIGHTARC removes the top word $s_1$ from the stack.** Once removed, $s_1$ is gone for good: it can **never again be the head** of an arc, because arcs are only created between stack elements.

**So if $s_1$ still has dependents later in the sentence**, applying RIGHTARC too early makes it **impossible** to attach them correctly. Those words would be forced onto a wrong head, and the gold tree could never be reached.

**Example:** *Book the flight to Houston*, gold arcs include *book* → *flight* and *flight* → *Houston* (with *Houston* → *to*).

With stack [root, book, flight] and buffer [to, Houston]:
- RIGHTARC *book* → *flight* is a **correct relation**,
- but *flight* still has the dependent *Houston*, not yet attached.

If the oracle did RIGHTARC now, *flight* would be removed, and *Houston* could later only attach to *book* or ROOT: wrong.

The oracle therefore chooses **SHIFT** (twice), then LEFTARC (*Houston* → *to*), RIGHTARC (*flight* → *Houston*), and only then RIGHTARC (*book* → *flight*).

**LEFTARC has no such condition** because the dependent it removes, $s_2$, lies to the **left** of $s_1$: in a projective tree, all its dependents are between or before them and have already been processed."""),

("e", "Feature-based oracle classifiers", "dep/feature-classifier", "29",
 "What features does a feature-based classifier use to choose parser transitions?",
 r"""The oracle can be implemented by a **classic feature-based classifier** (or by a neural classifier).

**Features generally used:**
- **word forms** of key words in the configuration,
- **lemmas**,
- **parts of speech**,
- the **head** of a word (if already assigned),
- the **dependency relation** to that head.

**For some languages, other features** may be relevant, e.g. **morphosyntactic features** such as **case marking** on subjects or objects. In a language with case endings, a nominative noun is likely a subject, an accusative one an object, whatever their position.

**Where features come from:** they are extracted from the **training configurations** produced by the training oracle: the **stack**, the **buffer**, and the **current set of relations**.

**Which positions matter most:** the transitions act on the **top two stack elements**, so features of $s_1$ and $s_2$ are central; the **first buffer word** $b_1$ helps decide whether to SHIFT (e.g. whether the next word could be a dependent of $s_1$).

**Classifier:** given these features, any classifier can be used: **multinomial logistic regression** or **support vector machines** are classic choices. The output is one of the transitions (with labels, if the parser builds labelled arcs)."""),

("e", "Feature templates", "dep/feature-templates", "30",
 "What are feature templates, and what do notations like s1.w and b1.t mean?",
 r"""**Feature templates** let us **automatically generate large numbers of specific features** from a training set, instead of writing each feature by hand.

**Notation:** *location.property*:
- locations: $s_1$, $s_2$ = top and second element of the **stack**; $b_1$ = first word of the **buffer**,
- properties: $w$ = **word form**, $t$ = **POS tag**, $wt$ = word form **concatenated** with its POS,
- $op$ = the **operator** (transition) being predicted.

**Example templates** (based on single positions):

$$\langle s_1.w, op\rangle,\ \langle s_2.w, op\rangle,\ \langle s_1.t, op\rangle,\ \langle s_2.t, op\rangle,\ \langle b_1.w, op\rangle,\ \langle b_1.t, op\rangle,\ \langle s_1.wt, op\rangle$$

- $s_1.w$: the word on top of the stack,
- $b_1.t$: the POS of the word at the front of the buffer,
- $s_1.wt$: the top word and its POS together, e.g. *flightsNNS*.

**How they're used:** applying every template to every training configuration produces **instantiated features**, e.g. $\langle s_1.w = \textit{flights}, op = \text{shift}\rangle$. Over a treebank, this yields hundreds of thousands of features, and the classifier learns a weight for each one.

**Combination templates** (like $s_1.t \circ s_2.t$) are especially useful, since the transitions depend on the **pair** of top stack words."""),

("e", "Instantiating features for a configuration", "dep/feature-instantiation", "31-32",
 "Show the features generated by the templates for the configuration with stack [root, canceled, flights] and buffer [to, Houston].",
 r"""**Configuration** (from parsing *United canceled the morning flights to Houston*):
- Stack: [root, canceled, flights]
- Buffer: [to, Houston]
- Relations: canceled → United, flights → morning, flights → the
- Correct operator (from the training oracle): **SHIFT**, because *flights* still needs its dependent *Houston*.

**Instantiated features:**

```
<s1.w = flights,     op = shift>
<s2.w = canceled,    op = shift>
<s1.t = NNS,         op = shift>
<s2.t = VBD,         op = shift>
<b1.w = to,          op = shift>
<b1.t = TO,          op = shift>
<s1.wt = flightsNNS, op = shift>
```

**Combined feature:** since LEFTARC and RIGHTARC act on the top two stack elements, features **combining** these positions are even more useful:

$$\langle s_1.t \circ s_2.t = \text{NNSVBD},\ op = \text{shift}\rangle$$

**What the classifier can learn from them:** a plural noun on top of a past-tense verb, followed by *to*, often means the noun has a prepositional modifier coming, so **SHIFT** rather than attaching the noun to the verb right away. Across many training configurations, the weights encode such regularities."""),

("e", "Neural oracle classifiers", "dep/neural-classifier", "33",
 "How is a neural classifier used as the oracle of a transition-based parser?",
 r"""The oracle can also be a **neural classifier**, replacing hand-designed feature templates with learned representations.

**Standard architecture:**
1. Pass the **whole sentence** through an **encoder** (e.g. a BERT-style transformer or a biLSTM), giving a contextual vector for each word.
2. At each configuration, take the representations of the **top two words on the stack** ($s_1$, $s_2$) and the **first word of the buffer** ($b_1$).
3. **Concatenate** them into one vector.
4. Feed it to a **feedforward network** that outputs a distribution over the possible transitions (LEFTARC, RIGHTARC, SHIFT, or labelled versions) with a softmax.

**Training:** with **cross-entropy loss** against the correct transitions produced by the training oracle.

**Advantages over feature templates:**
- no manual feature engineering,
- the encoder's contextual embeddings already capture information about the **whole sentence**, including words far from the stack,
- similar words share information through their embeddings (a template for *flights* tells nothing about *trips*; embeddings do).

**What stays the same:** the transition system, the greedy algorithm and the way training data is generated. Only the classifier changes."""),

("c", "Feature-based vs neural oracles", "dep/feature-vs-neural-oracle", "29-33",
 "Compare feature-based and neural classifiers as oracles for transition-based parsing.",
 r"""**Feature-based oracle**
- Inputs: **sparse, hand-designed features** generated by templates: $s_1.w$, $s_2.t$, $b_1.w$, $s_1.t \circ s_2.t$...
- Classifier: multinomial **logistic regression** or **SVM**.
- Knowledge: only what the templates expose; each feature is a separate, unrelated symbol.
- Needs **feature engineering**, often language-specific (e.g. case features).
- Fast and interpretable (feature weights can be inspected).

**Neural oracle**
- Inputs: **dense contextual embeddings** of $s_1$, $s_2$ and $b_1$ from a sentence **encoder**, concatenated.
- Classifier: a **feedforward network** with a softmax over transitions.
- Knowledge: the encoder sees the **entire sentence**; similar words have similar vectors.
- No manual templates; features are learned.
- More compute (especially with a large encoder), less interpretable.

| | Feature-based | Neural |
|---|---|---|
| Representation | sparse templates | dense embeddings |
| Context used | a few positions | whole sentence (via encoder) |
| Engineering | manual | learned |
| Loss | e.g. logistic loss | cross-entropy |
| Accuracy | good | usually higher |

**Shared:** both are trained on the (configuration, transition) pairs produced by the **training oracle**, and both are used **greedily** inside the same transition system."""),

("c", "Transition-based dependency parsing vs CKY", "dep/transition-vs-cky", "19-20",
 "How does transition-based dependency parsing differ from CKY constituency parsing?",
 r"""**CKY (constituency)**
- Output: **phrase-structure** trees (S, NP, VP...).
- Needs a **CFG in CNF** (or learned span scores in neural CKY).
- **Dynamic programming** over all spans: considers all possible analyses.
- Complexity: $O(n^3)$.
- Classical CKY finds **all** parses; neural CKY finds the **best-scoring** one (globally optimal under the model).

**Transition-based (dependency)**
- Output: **dependency** trees (head → dependent arcs).
- No grammar: a **classifier (oracle)** predicts transitions from the configuration.
- **Greedy**: one decision per step, no backtracking; considers only **one** path.
- Complexity: **linear**, $2n$ transitions.
- Returns a **single** parse; errors can't be undone.
- Basic version produces only **projective** trees.

| | CKY | Transition-based |
|---|---|---|
| Structure | constituents | dependencies |
| Search | exhaustive (DP) | greedy |
| Time | $O(n^3)$ | $O(n)$ |
| Knowledge | grammar / span scorer | learned oracle |
| Optimality | global | local decisions |

**Trade-off:** transition-based parsing is **much faster**, which matters for large-scale processing, at the cost of possible error propagation. With strong neural oracles, its accuracy is close to that of global methods."""),

("e", "Labelled transitions", "dep/labelled-transitions", "6, 18",
 "The basic transitions build unlabelled arcs. How can a transition-based parser also predict relation labels like nsubj or obj?",
 r"""**The basic system** (LEFTARC, RIGHTARC, SHIFT) builds **unlabelled** arcs: it decides only which word is the head of which. But dependency grammars also indicate the **grammatical function** of each dependent (nsubj, obj, det...).

**Labelled version:** parameterise the arc transitions with a **relation label**:
- LEFTARC(nsubj), LEFTARC(det), LEFTARC(amod), ...
- RIGHTARC(obj), RIGHTARC(iobj), RIGHTARC(nmod), ...
- SHIFT (no label).

With the 37 UD relations, the oracle chooses among about $2 \times 37 + 1 = 75$ transitions instead of 3.

**Example** (*Book me the morning flight*):
- RIGHTARC(iobj): *book* → *me*
- LEFTARC(compound): *flight* → *morning*
- LEFTARC(det): *flight* → *the*
- RIGHTARC(obj): *book* → *flight*
- RIGHTARC(root): root → *book*

**Training:** unchanged. The training oracle reads both the head and the **label** from the gold tree, so each training instance is (configuration, labelled transition).

**Features:** the dependency relations already assigned in the configuration (e.g. whether $s_1$ already has a subject) become useful features, as the slides list among the classic feature types."""),

("e", "Dependency parsing for morphologically rich languages", "dep/morphology", "2, 12, 29",
 "What special issues arise when dependency parsing morphologically rich, free-word-order languages such as Arabic?",
 r"""**1. What counts as a vertex.** In morphologically complex languages, one written word can contain several syntactic units. The Arabic word وسيكتبونها (*wa-sa-yaktubūna-hā*, "and they will write it") contains a conjunction, a future marker, a verb with its subject agreement and an object pronoun. The slides note that vertices can be **stems and affixes** rather than whole words, so the text must first be **segmented**, and the object pronoun becomes the verb's obj.

**2. Free word order.** Arabic allows both VSO (*kataba al-waladu ad-darsa*, "wrote the boy the lesson") and SVO orders. Dependency grammars handle this naturally: nsubj and obj arcs are the same whatever the position, while a constituency grammar would need separate rules.

**3. Morphological features help the oracle.** Case endings (nominative *-u* for subjects, accusative *-a* for objects), gender and number agreement between verb and subject are strong clues. The slides mention **morphosyntactic features like case marking** as useful classifier features for such languages.

**4. Non-projectivity.** Flexible order produces more **crossing arcs**, which basic transition-based parsers can't build.

**5. Resources.** Universal Dependencies includes Arabic treebanks with a consistent scheme, which makes training and cross-lingual comparison possible."""),

("c", "Penn Treebank vs Universal Dependencies", "dep/ptb-vs-ud", "15",
 "How do the Penn Treebank and the Universal Dependencies treebanks differ?",
 r"""**Penn Treebank (PTB)**
- **Constituency** trees: phrase nodes (S, NP, VP, PP) with function tags (NP-SBJ) and empty elements.
- **English** (best known: about 1 million words of 1987-1989 Wall Street Journal text).
- Built by automatically parsing and then **hand-correcting** the trees, following detailed guidelines.
- Implicitly defines a large, flat **treebank grammar** (about 4,500 VP rules).
- Used to train and evaluate **constituency parsers** (PARSEVAL); can be **converted** into dependencies with head rules.

**Universal Dependencies (UD)**
- **Dependency** trees: labelled head → dependent arcs between words, no phrase nodes.
- **100+ languages**, almost **200 treebanks**, with **one shared scheme** of 37 relations.
- Built by an **open community**: direct annotation, corrected parser output, or conversion of older treebanks.
- Favours **content words as heads** (prepositions attach as *case*), to stay parallel across languages.
- Used to train and evaluate **dependency parsers**, including transition-based oracles, and for cross-lingual work.

| | Penn Treebank | Universal Dependencies |
|---|---|---|
| Structure | constituency | dependency |
| Languages | English | 100+ |
| Annotation scheme | PTB-specific | shared across languages |
| Typical parser | CKY / span-based | transition-based / graph-based |

Both provide the **gold trees** that parsers are trained on and evaluated against."""),

]

EVAL = [
("e", "Tracing a parse of 'United canceled the flight'", "dep/trace-new-sentence", "18-26",
 "Trace the transition-based parse of 'United canceled the flight', whose gold tree is root -> canceled, canceled -> United, canceled -> flight, flight -> the.",
 r"""| Step | Stack | Buffer | Action | Arc added |
|---|---|---|---|---|
| 0 | [root] | [United, canceled, the, flight] | SHIFT | |
| 1 | [root, United] | [canceled, the, flight] | SHIFT | |
| 2 | [root, United, canceled] | [the, flight] | LEFTARC | canceled → United |
| 3 | [root, canceled] | [the, flight] | SHIFT | |
| 4 | [root, canceled, the] | [flight] | SHIFT | |
| 5 | [root, canceled, the, flight] | [] | LEFTARC | flight → the |
| 6 | [root, canceled, flight] | [] | RIGHTARC | canceled → flight |
| 7 | [root, canceled] | [] | RIGHTARC | root → canceled |
| 8 | [root] | [] | Done | |

**Key decisions:**
- **Step 1:** with [root, United], LEFTARC is forbidden (ROOT second), and root → United is not in the gold tree: SHIFT.
- **Step 2:** *United* depends on *canceled*, to its left: LEFTARC.
- **Step 3:** root → canceled is correct, but *canceled* still has the dependent *flight*: SHIFT, not RIGHTARC.
- **Step 4:** *canceled* and *the* aren't related: SHIFT.
- **Steps 5-7:** attach *the* to *flight*, then *flight* (now complete) to *canceled*, then *canceled* to ROOT.

**Count:** 4 words, 4 SHIFTs + 4 arcs = **8 transitions** = $2n$."""),

("e", "Generating oracle training instances", "dep/oracle-instances-example", "27-28",
 "Using the training oracle rules, list the (configuration, transition) training instances for 'I booked a flight' with gold arcs root -> booked, booked -> I, booked -> flight, flight -> a.",
 r"""**Oracle rules:** LEFTARC if correct; else RIGHTARC if correct **and** $s_1$ has all its dependents; else SHIFT.

| # | Stack | Buffer | Oracle reasoning | Transition |
|---|---|---|---|---|
| 1 | [root] | [I, booked, a, flight] | fewer than 2 stack items | SHIFT |
| 2 | [root, I] | [booked, a, flight] | LEFTARC illegal (ROOT 2nd); root → I not gold | SHIFT |
| 3 | [root, I, booked] | [a, flight] | booked → I is gold | **LEFTARC** |
| 4 | [root, booked] | [a, flight] | root → booked gold, but *booked* lacks *flight* | SHIFT |
| 5 | [root, booked, a] | [flight] | no gold arc between *booked* and *a* | SHIFT |
| 6 | [root, booked, a, flight] | [] | flight → a is gold | **LEFTARC** |
| 7 | [root, booked, flight] | [] | booked → flight gold; *flight* complete | **RIGHTARC** |
| 8 | [root, booked] | [] | root → booked gold; *booked* complete | **RIGHTARC** |

**Result:** 8 training instances ($2n$ for $n = 4$): 4 SHIFT, 2 LEFTARC, 2 RIGHTARC. Each row's configuration becomes a classifier input, e.g. at row 4 the features include $s_1.w$ = *booked*, $s_2.w$ = root, $b_1.w$ = *a*, with label SHIFT.

**Note row 4:** this is the key case where the "all dependents assigned" condition prevents a premature RIGHTARC."""),

("e", "Checking projectivity", "dep/projectivity-check", "14",
 "In 'JetBlue canceled our flight this morning which was already late', with arcs canceled -> JetBlue, canceled -> flight, flight -> our, canceled -> morning, morning -> this, flight -> late, is the tree projective?",
 r"""**Definition:** an arc is **projective** if its head has a path to **every word between** the head and the dependent. A tree is projective if all its arcs are, equivalently if it can be drawn with **no crossing arcs**.

**Word positions:** 1 JetBlue, 2 canceled, 3 our, 4 flight, 5 this, 6 morning, 7 which, 8 was, 9 already, 10 late.

**Check the arc flight (4) → late (10):**
- Words in between: *this* (5), *morning* (6), *which*, *was*, *already*.
- *this* and *morning* hang from *canceled* (canceled → morning → this), **not** from *flight*.
- There is no path from *flight* to *this* or *morning*, so the arc is **non-projective**.

**Crossing test:** the arc canceled (2) → morning (6) spans positions 2-6, and the arc flight (4) → late (10) spans 4-10. One starts inside the other's span and ends outside it: drawn above the sentence, **they cross**.

**Conclusion:** the tree is **non-projective**.

**Consequences:**
- A basic transition-based parser (LEFTARC/RIGHTARC/SHIFT) **cannot produce** this tree: it would have to attach *late* to something else, e.g. *morning* or *canceled*.
- The structure is linguistically valid: the relative clause *which was already late* describes the flight but was placed after the time expression. Such cases are more frequent in languages with freer word order."""),

("e", "Labelling dependencies in a ditransitive sentence", "dep/label-ditransitive", "7-8",
 "Give the labelled dependency analysis of 'We booked her the first flight to Miami'.",
 r"""**Arcs (head → dependent, label):**

| Head | Dependent | Relation | Why |
|---|---|---|---|
| ROOT | booked | root | main verb |
| booked | We | nsubj | who booked |
| booked | her | iobj | for whom (beneficiary) |
| booked | flight | obj | what was booked |
| flight | the | det | determiner |
| flight | first | amod | adjective modifying the noun |
| flight | Miami | nmod | the flight's destination |
| Miami | to | case | preposition marking *Miami* |

**Tree:**

```
ROOT
 └─ booked
     ├─ nsubj: We
     ├─ iobj: her
     └─ obj: flight
         ├─ det: the
         ├─ amod: first
         └─ nmod: Miami
                  └─ case: to
```

**Points to note:**
- *booked* is used **ditransitively**: two objects, indirect (*her*) and direct (*the first flight to Miami*).
- Following UD, the preposition *to* is **not** the head of *to Miami*: the content word *Miami* attaches to *flight*, and *to* attaches to *Miami* as **case**.
- 8 words, 8 arcs, one root, and no crossing arcs: a valid, **projective** tree."""),

("e", "Validating a dependency graph", "dep/validate-graph", "13",
 "Is the arc set {root -> reads, reads -> She, reads -> books, books -> She} a valid dependency tree for 'She reads books'? What about {root -> reads, reads -> books, books -> She, She -> books}?",
 r"""**The three constraints:**
1. A single ROOT with no incoming arcs.
2. Every word has **exactly one head** (one incoming arc).
3. A **unique path** from ROOT to every word.

**Set 1:** root → reads, reads → She, reads → books, books → She
- *She* has **two incoming arcs** (from *reads* and from *books*): violates constraint 2.
- Consequently there are two paths from ROOT to *She* (root → reads → She and root → reads → books → She): violates constraint 3.
- **Not a valid tree.** Correct version: drop books → She.

**Set 2:** root → reads, reads → books, books → She, She → books
- *books* has two incoming arcs (from *reads* and from *She*): violates constraint 2.
- *books* and *She* form a **cycle** (books → She → books).
- **Not a valid tree.**

**Correct tree:** {root → reads, reads → She (nsubj), reads → books (obj)}: 3 words, 3 arcs, each word with one head, and every word reachable from ROOT along exactly one path.

**Note:** a transition-based parser can never produce sets 1 or 2: each arc transition removes the dependent from the stack, so a word can't receive a second head, and cycles can't form."""),

("e", "Feature extraction for a new configuration", "dep/feature-instantiation-new", "30-32",
 "For the configuration stack [root, prefer, the], buffer [morning, flight], with tags prefer/VBP, the/DT, morning/NN, list the instantiated template features. What is the correct transition?",
 r"""**Templates:** $\langle s_1.w\rangle$, $\langle s_2.w\rangle$, $\langle s_1.t\rangle$, $\langle s_2.t\rangle$, $\langle b_1.w\rangle$, $\langle b_1.t\rangle$, $\langle s_1.wt\rangle$, plus the combination $\langle s_1.t \circ s_2.t\rangle$.

**Positions:** $s_1$ = *the* (top), $s_2$ = *prefer*, $b_1$ = *morning*.

**Correct transition:** *the* depends on *flight*, which hasn't been read; *prefer* and *the* are not directly related. So the oracle gives **SHIFT**.

**Instantiated features:**

```
<s1.w = the,          op = shift>
<s2.w = prefer,       op = shift>
<s1.t = DT,           op = shift>
<s2.t = VBP,          op = shift>
<b1.w = morning,      op = shift>
<b1.t = NN,           op = shift>
<s1.wt = theDT,       op = shift>
<s1.t∘s2.t = DTVBP,   op = shift>
```

**What the classifier can learn:** a determiner on top of the stack (s1.t = DT) almost never takes dependents and must wait for its noun to its right. So DT on top, followed by a noun in the buffer, is strong evidence for **SHIFT**; RIGHTARC (*prefer* → *the*) would wrongly attach the determiner to the verb.

Over the whole treebank, the classifier (e.g. logistic regression) learns a weight for each such feature-operator pair."""),

("e", "Converting a constituency tree to dependencies", "dep/constituency-to-dependency", "15",
 "Convert (S (NP (DT The) (NN flight)) (VP (VBD left) (PP (IN at) (NN noon)))) into a dependency tree, using head rules.",
 r"""**Head rules** say which child of each phrase is its **head**:
- S → its VP,
- VP → its verb (VBD),
- NP → its noun (NN),
- PP → following UD, the **noun** (the preposition becomes a case marker).

**Step 1: find each phrase's lexical head** (bottom-up):
- NP (*The flight*): head *flight*.
- PP (*at noon*): head *noon*.
- VP (*left at noon*): head *left*.
- S: head = head of VP = *left*.

**Step 2: make every non-head child's head a dependent** of the phrase's head:
- In S: NP's head *flight* depends on *left*: **left → flight (nsubj)**.
- In NP: *The* depends on *flight*: **flight → The (det)**.
- In VP: PP's head *noon* depends on *left*: **left → noon** (UD uses the oblique relation *obl* for a nominal modifying a verb).
- In PP: *at* depends on *noon*: **noon → at (case)**.
- The head of S attaches to ROOT: **root → left**.

**Result:**

```
root -> left
left -nsubj-> flight
flight -det-> The
left -obl-> noon
noon -case-> at
```

5 words, 5 arcs, a valid projective tree. This deterministic procedure is how some early dependency treebanks were created from constituency treebanks such as the Penn Treebank."""),

("e", "Counting transitions", "dep/transition-count", "18-20",
 "Why does the arc-standard transition-based parser always use exactly 2n transitions for a sentence of n words?",
 r"""**SHIFTs:** every word starts in the buffer and must reach the stack before it can be linked. SHIFT is the **only** way to move a word to the stack, and nothing ever returns to the buffer. So each word is shifted **exactly once**: $n$ SHIFTs.

**Arc transitions:** each LEFTARC or RIGHTARC
- gives **one** word its head, and
- **removes that word** from the stack.

At the end, all $n$ words must be gone (only ROOT remains), and a word only leaves the stack through an arc transition. So there are **exactly $n$ arc transitions**, one per word, matching the fact that every word has exactly one head (including the main word's arc from ROOT).

**Total:** $n + n = 2n$ transitions.

**Check on the slides' example:** *Book me the morning flight*, $n = 5$: 5 SHIFTs (steps 0, 1, 3, 4, 5) and 5 arcs (book → me, flight → morning, flight → the, book → flight, root → book) = **10 transitions**.

**Consequences:**
- Parsing is **linear time** in sentence length: one classifier call per transition, $2n$ calls.
- The training oracle produces exactly $2n$ training instances per sentence.
- Compare with CKY's $O(n^3)$: for a 40-word sentence, 80 classifier decisions versus tens of thousands of cell-split combinations."""),

("e", "Legal transitions in given configurations", "dep/legal-transitions", "18",
 "Which transitions are legal in these configurations: (a) stack [root], buffer [Book, me]; (b) stack [root, book], buffer []; (c) stack [root, the, flight], buffer [left]?",
 r"""**Preconditions:**
- LEFTARC: at least 2 stack items, and the second item is not ROOT.
- RIGHTARC: at least 2 stack items.
- SHIFT: buffer not empty.

**(a) stack [root], buffer [Book, me]**
- LEFTARC: only one stack item: **illegal**.
- RIGHTARC: only one stack item: **illegal**.
- SHIFT: **legal**.
→ Only SHIFT; this is always the case at the start.

**(b) stack [root, book], buffer []**
- LEFTARC: second item is ROOT (would make *book* → root): **illegal**.
- RIGHTARC: **legal** (root → book).
- SHIFT: empty buffer: **illegal**.
→ Only RIGHTARC; this is the final step before the parse ends.

**(c) stack [root, the, flight], buffer [left]**
- LEFTARC: two items, second is *the*, not ROOT: **legal** (flight → the).
- RIGHTARC: **legal** (the → flight), though linguistically wrong.
- SHIFT: **legal**.
→ All three are legal; the **oracle** must choose. The correct choice is **LEFTARC** (*the* depends on *flight*).

**Point:** preconditions only rule out **impossible** structures (arcs into ROOT, linking a single item). Choosing between legal transitions is the classifier's job."""),

("e", "From a dependency parse to a predicate", "dep/predicate-extraction", "9-11",
 "From the dependency parse of 'The airline canceled two flights to Algiers yesterday', extract the predicate-argument structure.",
 r"""**Dependency parse (main arcs):**
- root → *canceled*
- *canceled* → *airline* (nsubj); *airline* → *The* (det)
- *canceled* → *flights* (obj); *flights* → *two* (nummod); *flights* → *Algiers* (nmod); *Algiers* → *to* (case)
- *canceled* → *yesterday* (a temporal modifier of the verb)

**Step 1: the predicate** is the root verb: *canceled*, normalised to **cancel** (or a sense like to_call_off).

**Step 2: arguments** from the verb's core dependents, each with its **whole subtree**:
- nsubj → "The airline"
- obj → "two flights to Algiers"

**Step 3: modifiers:** non-core dependents such as *yesterday* give circumstances (time).

**Result:**

cancel("The airline", "two flights to Algiers")

**With semantic roles:**

to_call_off(agent = "The airline", event = "two flights to Algiers", time = "yesterday")

**Why dependencies make this easy:** the arguments are just the **subtrees under labelled arcs** of the verb. In a constituency tree, we would have to identify the subject as "the NP under S" and the object as "the NP inside VP", then work out which PPs belong to which NP. This is why dependency relations are described as a good proxy for semantic relationships."""),

("c", "Greedy parsing vs exploring alternatives", "dep/greedy-vs-search", "19-20",
 "Transition-based parsing is greedy. What are the advantages and risks of this compared with a parser that explores alternatives?",
 r"""**Greedy transition-based parsing**
- At each step the oracle returns **one** transition; the parser applies it and moves on.
- **No backtracking**, no alternatives kept, a **single parse** returned.
- **Fast:** exactly $2n$ classifier decisions, linear time.
- **Simple** to implement and train.
- **Risk: error propagation.** One wrong decision can't be undone. If the parser does a RIGHTARC too early, removing a word that still had dependents, those dependents must later attach somewhere wrong, and the error spreads through the rest of the parse.
- Each decision is **local**: it is based on the current configuration only, not on how good the final tree will be.

**Parsers that explore alternatives** (e.g. beam search over configurations, or dynamic programming over all trees, as in CKY or graph-based parsing)
- Keep **several** candidate analyses, or consider all of them.
- Can recover from a locally attractive but globally wrong choice.
- Find a better-scoring tree overall.
- **Slower:** a beam of size $k$ multiplies the work by $k$; exhaustive methods are polynomial but higher order (e.g. $O(n^3)$).

| | Greedy | Exploring |
|---|---|---|
| Speed | fastest, $O(n)$ | slower |
| Recovers from errors | no | yes, partially |
| Output | one parse | best of many |

**In practice:** with a strong neural oracle that sees the whole sentence, greedy parsers make few early mistakes, so their speed advantage often wins."""),

("e", "Identifying UD relations", "dep/identify-relations", "7-8",
 "Which Universal Dependencies relations appear in 'United, a unit of UAL, matched the fares'?",
 r"""**Arcs (head → dependent, label):**

| Head | Dependent | Relation | Explanation |
|---|---|---|---|
| ROOT | matched | root | main verb |
| matched | United | nsubj | the subject of *matched* |
| United | unit | **appos** | *a unit of UAL* renames/describes *United* |
| unit | a | det | determiner of *unit* |
| unit | UAL | nmod | nominal modifier of *unit* |
| UAL | of | case | preposition marking *UAL* |
| matched | fares | obj | what was matched |
| fares | the | det | determiner of *fares* |

**The key relation here is appos** (appositional modifier): a noun phrase placed next to another noun, usually between commas, that **refers to the same entity** and describes it. *United* and *a unit of UAL* are the same company.

**Other observations:**
- The appositive attaches to *United*, not to the verb: it is part of the subject phrase.
- *of UAL* follows the UD pattern: content word *UAL* as **nmod** of *unit*, with *of* as **case**.
- Punctuation (the commas) would also be attached in a full UD analysis, usually to the head of the appositive (the *punct* relation)."""),

("c", "Dependency structures and free word order", "dep/free-word-order", "2",
 "Why do dependency grammars handle free word order better than constituency grammars?",
 r"""**The issue:** in languages with relatively **free word order**, the **same grammatical relation** can be expressed with constituents in **many different orders**. Arabic, for example, allows both **VSO** and **SVO**:
- *kataba al-waladu ad-darsa* ("wrote the-boy the-lesson")
- *al-waladu kataba ad-darsa* ("the-boy wrote the-lesson")

**Constituency grammar**
- Rules specify **order**: S → NP VP describes SVO; VSO needs other rules (e.g. S → V NP NP), and every other permutation needs its own rules.
- Fixed constituents like VP assume the verb and its object are **adjacent**, which free word order often breaks (an object fronted away from its verb).
- Results: many more rules, and **discontinuous** constituents that CFGs can't represent directly.

**Dependency grammar**
- Records only **who depends on whom**: *kataba* → *al-waladu* (nsubj), *kataba* → *ad-darsa* (obj).
- Both orders give **the same arcs**; only the linear positions differ.
- No phrase nodes, so no adjacency requirement: discontinuities show up as **non-projective arcs**, which the formalism allows (though basic transition-based parsers can't produce them).

| | Constituency | Dependency |
|---|---|---|
| Encodes order | yes, in rules | no, only relations |
| New word order | new rules | same arcs |
| Discontinuity | hard | non-projective arcs |

Morphology (case markings) then signals the functions that word order doesn't."""),

("e", "Designing a neural oracle", "dep/neural-oracle-design", "33",
 "Describe the inputs, layers and output of a neural oracle for a transition-based parser that uses a BERT encoder with 768-dimensional outputs.",
 r"""**1. Encode the sentence (once).**
Run the sentence through BERT, giving a 768-dimensional contextual vector per token. Since BERT uses subwords, take **the first subword** of each word as the word's vector. Add a learned vector for ROOT.

**2. Select positions from the configuration (each step).**
Take the vectors of the **top two stack words** $s_1$, $s_2$ and the **first buffer word** $b_1$. Use a learned "empty" vector when a position doesn't exist (e.g. an empty buffer).

**3. Concatenate:**

$$\mathbf{x} = [\mathbf{e}_{s_1}; \mathbf{e}_{s_2}; \mathbf{e}_{b_1}] \in \mathbb{R}^{3 \times 768 = 2304}$$

**4. Feedforward network:**

$$\mathbf{h} = \text{ReLU}(W_1 \mathbf{x} + \mathbf{b}_1), \qquad \mathbf{y} = \text{softmax}(W_2 \mathbf{h} + \mathbf{b}_2)$$

with, e.g., a hidden size of 256 ($W_1$: $256 \times 2304$).

**5. Output:** a distribution over transitions: 3 for unlabelled parsing (LEFTARC, RIGHTARC, SHIFT), or $2 \times 37 + 1 = 75$ with UD labels.

**Training:** cross-entropy against the training oracle's correct transitions ($2n$ instances per sentence); BERT can be fine-tuned at the same time.

**At parse time:** mask illegal transitions (preconditions), take the argmax, apply it, and repeat $2n$ times."""),
]

# Concept examples: review sheet

Check each answer is correct and matches the course. Mark problems next to the id.

## Training (400)

### CONCEPT-INTRO-01 · explanation · Goal of NLP
*Chapter 01_Introduction TALN (slides), p. 4, 18*

**Student:** What is the actual goal of NLP as a field? It seems to cover very different things.

The goal of NLP is to **get computers to perform useful tasks involving human language**. The slides group these tasks into three purposes:

- **Enabling human-machine communication:** conversational agents such as Siri or Alexa, which must analyse spoken input (speech recognition + language understanding) and produce output (language generation + speech synthesis).
- **Improving human-human communication:** machine translation and speech-to-speech translation.
- **Useful processing of text or speech:** question answering, information extraction, summarisation, spell and grammar checking, sentiment analysis.

The tasks look different, but they all need the same underlying ingredients: **knowledge of the language** (sounds, words, structure, meaning, use) and **models and algorithms** that represent and use that knowledge.

NLP therefore sits at the crossroads of linguistics, computer science, mathematics and statistics. Its aim is to make the use of technology feel natural: you ask in your own language, and the system understands and answers.

---

### CONCEPT-INTRO-02 · explanation · What makes an application an NLP application
*Chapter 01_Introduction TALN (slides), p. 35-36*

**Student:** Is the Unix `wc` command an NLP application? How do we decide what counts as NLP?

**Criterion:** an application is an NLP application if it **requires knowledge of the structure of the human language** it processes. Being software that touches text is not enough.

Apply it to `wc`, which can count lines, bytes and words:

- **Counting lines and bytes: not NLP.** Lines and bytes are programming artefacts, not linguistic units. No knowledge of the language is needed.
- **Counting words: yes, NLP (a very simple one).** To count words you must know *what a word is* in that language. That is linguistic knowledge. A `wc` built for English, which splits on spaces, fails on Chinese, where words are not separated by spaces.

So the same program can be NLP for one function and not for another.

This is still a very simplistic case. A conversational agent like HAL from *2001: A Space Odyssey* needs much deeper and richer knowledge of the language: sounds, meanings, sentence structure and dialogue conventions.

---

### CONCEPT-INTRO-03 · explanation · Classes of NLP applications
*Chapter 01_Introduction TALN (slides), p. 37*

**Student:** The slides split NLP applications into small, medium and big. What's the difference between these classes?

The classes reflect **how much, and how varied, the linguistic knowledge** an application needs.

| Class | Examples | What it needs |
|---|---|---|
| **Small** | spelling correction, segmentation | local knowledge: what words look like and where they start and end |
| **Medium** | word sense disambiguation, named entity recognition, information retrieval | word meanings in context, recognising names and types, matching queries to documents |
| **Big** | question answering, conversational agents, machine translation | almost every level at once: words, syntax, meaning, discourse, world knowledge, and for dialogue, conversational conventions |

Big applications are hard because errors and ambiguities at every level combine. A translation system that picks the wrong sense of one word, or the wrong attachment of one phrase, produces a wrong sentence even if everything else is right.

That is why the course builds up from small tools (regular expressions, tokenisation, edit distance) to large systems (transformers, LLMs, question answering).

---

### CONCEPT-INTRO-04 · explanation · Types of knowledge of language
*Chapter 01_Introduction TALN (slides), p. 40*

**Student:** What are the different types of linguistic knowledge an NLP system might need?

The slides list six levels:

1. **Phonetics and phonology:** linguistic sounds, how words are pronounced and how sounds combine. Needed for speech recognition and synthesis.
2. **Morphology:** the meaningful components of words. *Unhappiness* = *un-* + *happy* + *-ness*.
3. **Syntax:** the structural relationships between words, i.e. how they group into phrases and sentences.
4. **Semantics** (lexical and compositional): meaning. Lexical semantics is the meaning of individual words; compositional semantics is how word meanings combine into the meaning of a sentence.
5. **Pragmatics:** how meaning relates to the speaker's goals and intentions. "Can you open the door?" is a request, not a question about ability.
6. **Discourse:** units larger than one utterance. In "How many states were in the US *that year*?", resolving *that year* needs earlier sentences (coreference resolution).

Each level comes with processes that use it, and interfaces let the levels communicate. That gives the classic **pipeline architecture**.

---

### CONCEPT-INTRO-05 · comparison · Semantics vs pragmatics
*Chapter 01_Introduction TALN (slides), p. 40*

**Student:** I'm confused between semantics and pragmatics. Aren't both just about meaning?

Both concern meaning, but at different levels.

| | Semantics | Pragmatics |
|---|---|---|
| Question it answers | What do the words and sentence literally mean? | What does the *speaker* mean by saying it here? |
| Depends on | words and how they combine | the speaker's goals and intentions, and the situation |
| Example: "Can you pass the salt?" | a question about your ability to pass the salt | a polite **request** to pass it |

**Semantics** has two parts. *Lexical* semantics is word meaning (e.g. the senses of *bank*). *Compositional* semantics builds the sentence meaning from word meanings and structure.

**Pragmatics** relates that meaning to intentions. HAL's "I'm sorry Dave, I'm afraid I can't do that" is literally an apology plus a statement of inability. Pragmatically, it is a polite **refusal**.

A system with only semantics would answer "Yes, I can" to the salt question and do nothing. Correct literal meaning, wrong behaviour.

---

### CONCEPT-INTRO-06 · explanation · Discourse and coreference
*Chapter 01_Introduction TALN (slides), p. 40*

**Student:** What is discourse knowledge and why does an example like 'that year' need it?

**Discourse** knowledge concerns linguistic units **larger than a single utterance**: how sentences in a text or dialogue connect to each other.

The slide's example: *"How many states were in the US that year?"*

Looking only at this sentence, *that year* cannot be interpreted. It refers back to a year mentioned earlier in the conversation, e.g. after a question about when Alaska joined the union. Linking an expression to what it refers to elsewhere in the text is **coreference resolution**. Pronouns work the same way: in "Dave asked HAL to open the doors, but *it* refused", *it* must be linked to *HAL*.

Why it matters:

- **Question answering and dialogue:** follow-up questions are full of references to earlier turns.
- **Summarisation and information extraction:** facts about one entity are spread over many sentences under different names.

Without discourse knowledge, each sentence is processed in isolation, and anything that depends on context is lost.

---

### CONCEPT-INTRO-07 · explanation · Ambiguity: 'I made her duck'
*Chapter 01_Introduction TALN (slides), p. 42-43*

**Student:** Why is 'I made her duck' such a famous example in NLP?

Because one short, ordinary sentence has **at least five meanings**, each caused by ambiguity at a different level:

1. I cooked waterfowl **for** her.
2. I cooked waterfowl **belonging to** her.
3. I created the (wooden or ceramic) duck that she owns.
4. I caused her to quickly lower her head or body.
5. I waved my magic wand and turned her into a waterfowl.

The sources of ambiguity:

- **Part of speech:** *duck* is a noun (the bird) or a verb (to lower the head). *her* is possessive ("her duck") or a dative pronoun ("for her").
- **Word sense:** *make* can mean *cook*, *create*, *cause* or *transform into*.
- **Syntax:** *make* can take one object ([her duck]), two objects ([her] [into a duck]), or an object plus a verb ([her] [duck]).

A human picks the right reading from context without noticing. A system must decide **explicitly**, and the readings multiply across levels. That is why ambiguity is called a fundamental problem of computational linguistics.

---

### CONCEPT-INTRO-08 · comparison · Lexical category ambiguity vs lexical semantic ambiguity
*Chapter 01_Introduction TALN (slides), p. 44*

**Student:** What's the difference between lexical category ambiguity and lexical semantic ambiguity?

Both are ambiguities of a single word, but of different kinds.

**Lexical category ambiguity (part-of-speech ambiguity):** the word can belong to different **grammatical categories**.

- *duck*: noun (a waterfowl) or verb (to lower your head quickly).
- *her*: possessive ("the duck **of** her") or dative ("**for** her").

Resolving it is the job of **part-of-speech tagging**.

**Lexical semantic ambiguity (word sense ambiguity):** the word has **one category but several meanings**.

- *make* is a verb in every reading of "I made her duck", but it can mean *cook*, *create*, *cause* or *transform*.

Resolving it is the job of **word sense disambiguation**.

**Why the difference matters:** they are resolved with different knowledge. Category ambiguity is often settled by the neighbouring words (after *I made her*, both a noun and a verb are possible, so here even that fails). Sense ambiguity usually needs meaning and context, such as whether the surrounding text is about a kitchen or a magician.

---

### CONCEPT-INTRO-09 · explanation · Syntactic ambiguity of 'make'
*Chapter 01_Introduction TALN (slides), p. 45*

**Student:** How does grammar create ambiguity in 'I made her duck'? What do transitive and ditransitive mean here?

Verbs differ in which complements they accept (their **subcategorisation**). *Make* allows several patterns, and each gives a different structure, so a different meaning:

- **Transitive:** the verb takes one noun phrase as direct object.
  - I made [her duck]. One object: the duck that belongs to her (cooked or created).
- **Ditransitive:** the verb takes two noun phrases.
  - I made [her] [(into) a duck]. She becomes a duck. Or, with *make* = *cook for*: I made [her] [a duck].
- **Action-transitive:** the verb takes a direct object plus another verb.
  - I made [her] [duck]. I caused her to perform the action of ducking.

The words are identical in every case. What changes is how they are **grouped**: whether *her duck* is one phrase or two separate pieces.

This is why parsing (Chapters 13 and 14) is needed: the parser must choose a structure, and each structure gives a different meaning.

---

### CONCEPT-INTRO-10 · explanation · Phonetic ambiguity in speech
*Chapter 01_Introduction TALN (slides), p. 46*

**Student:** How does speech make ambiguity even worse than text?

In speech there are no spaces or spelling. The system hears a stream of sounds and must decide **where words start and end and which words they are**. The same sounds as "I made her duck" can be segmented as:

- *I mate or duck*
- *I'm eight or duck*
- *Eye maid; her duck*
- *Aye mate, her duck*
- *I mate her duck*

plus strings that are not grammatical English, such as *I'm ate or duck* (marked with \* on the slide).

So before any of the part-of-speech, word-sense and syntactic ambiguities of the written sentence, a speech system faces **word segmentation and homophone ambiguity** (*I / eye / aye*, *made / maid*, *her / or*).

This is where **language models** come in (Chapter 3). The acoustic model proposes candidate word sequences, and the language model prefers the ones that are likely as language. The ungrammatical candidates get very low probability.

---

### CONCEPT-INTRO-11 · explanation · Pipeline architecture and its problem
*Chapter 01_Introduction TALN (slides), p. 41, 47-48*

**Student:** What's the pipeline architecture in NLP, and why do the slides say reality is 'more like' something else?

**The pipeline idea:** each type of linguistic knowledge has its own processing stage, and stages pass their output forward through defined interfaces:

speech → phonology → morphology → syntax → semantics → pragmatics and discourse

It is clean and modular: each stage can be built and tested on its own.

**The problem:** ambiguity at one level often **cannot be resolved with that level's knowledge alone**. To choose whether *duck* is a noun or a verb, the syntax stage may need meaning (is the context cooking or magic?), and even discourse (what happened before?).

In a strict pipeline, an early stage must commit to a choice before later knowledge is available. If it chooses wrong, every later stage inherits the error.

So in reality the levels are **interconnected**: information flows backwards and sideways, not just forwards. That is the "it is actually more like..." diagram. Hence the different strategies for handling ambiguity discussed next: interaction between levels, delaying decisions, probabilities, or learning.

---

### CONCEPT-INTRO-12 · comparison · Interacting levels vs pipelined ambiguity handling
*Chapter 01_Introduction TALN (slides), p. 49*

**Student:** Compare handling ambiguity with strongly linked levels versus a pipeline that ignores it.

**Approach 1: strongly linked levels.** The processing levels interact. Knowledge from other levels helps choose between ambiguous options as soon as they appear.

- **Pro:** decisions use all available information. Meaning can help syntax decide whether *duck* is a verb.
- **Con:** complex to design. Every level depends on every other, so the system is hard to build, debug and extend.

**Approach 2: pipeline that ignores ambiguity.** Each level does its own analysis without resolving ambiguity, and **hopes later levels eliminate the wrong structures**.

- **Pro:** simple and modular.
- **Con:** ambiguity can **explode**. If each level keeps every option, the number of combinations multiplies, and later levels may still lack the knowledge to filter them.

**In between:** the probabilistic approach (Approach 3) keeps a pipeline but at each level passes on the **n most plausible** analyses instead of one or all of them. That is a practical compromise between committing too early and keeping everything.

---

### CONCEPT-INTRO-13 · comparison · Probabilistic vs machine-learning approaches to ambiguity
*Chapter 01_Introduction TALN (slides), p. 50*

**Student:** The slides list probabilistic approaches and machine learning as separate ways to handle ambiguity. How are they different?

**Approach 3: probabilistic.** Assign probabilities to the competing analyses and **choose the most plausible**. Or, to avoid committing too early, pass the **n best** choices to the next level.

- The focus is on **decision-making under uncertainty**: rank analyses by likelihood.
- Example: in speech recognition, pick "I saw a van" over "eyes awe of an" because a language model gives it a much higher probability.

**Approach 4: machine learning.** **Train models on large corpora** so that the system learns from examples how to resolve ambiguity, instead of being given rules.

- The focus is on **where the knowledge comes from**: data rather than hand-written rules.
- Example: a tagger trained on annotated text learns when *duck* is a verb.

**They often go together:** most learned models are probabilistic (Naive Bayes, logistic regression and neural LMs all output probabilities), and the probabilities are estimated from data. The slides separate them because one is about *how to choose* and the other about *how to acquire the knowledge*.

**Approach 5** is to do nothing, if the ambiguity has no effect on the task.

---

### CONCEPT-INTRO-14 · comparison · Models vs algorithms
*Chapter 01_Introduction TALN (slides), p. 51-53*

**Student:** In NLP, what's the difference between a model and an algorithm?

**Model:** a **formalism used to capture a type of linguistic knowledge**. It is a representation of what we know. Examples from the slides:

- state machines (finite-state automata and transducers, weighted or not)
- production rules (regular grammars, context-free grammars, feature-augmented grammars)
- logical formalisms (first-order logic and others)
- probabilistic models (e.g. language models)
- vector-space models (TF-IDF, bag of words, word embeddings)

**Algorithm:** a procedure that **manipulates** those representations to solve a problem. Examples:

- search: DFS, BFS, A\*, dynamic programming (e.g. CKY parsing, Viterbi, edit distance)
- machine learning: classifiers (decision trees, SVMs, logistic regression), sequence models (HMMs, MEMMs), sequence-to-sequence models and transformers

**Example of the pair:** a **context-free grammar** is a model of English syntax, and **CKY** is an algorithm that uses it to parse a sentence. An **N-gram language model** is a model, and **maximum likelihood estimation** is the algorithm that fits it to a corpus.

The same model can be used by several algorithms, and choosing the right model is the first design decision.

---

### CONCEPT-INTRO-15 · explanation · Types of models in NLP
*Chapter 01_Introduction TALN (slides), p. 52*

**Student:** Can you go through the different kinds of models used in NLP and what each is good for?

The slides list five families. Use whichever fits the purpose:

- **State machines** (FSA, FST, weighted variants): good for patterns and sequences with limited memory, such as morphology, tokenisation rules and regular expressions (Chapter 2).
- **Production rules** (regular grammars, CFGs, feature-augmented grammars): describe hierarchical structure such as phrases inside phrases. Used for syntax and parsing (Chapter 13).
- **Logical formalisms** (first-order logic and others): represent meaning precisely and support inference, e.g. deriving an answer that no single sentence states directly.
- **Probabilistic models:** handle uncertainty and ambiguity by assigning probabilities, e.g. N-gram language models (Chapter 3) and Naive Bayes (Chapter 4).
- **Vector-space models** (TF-IDF, bag of words, embeddings): represent words and documents as vectors, so similarity becomes geometry (Chapter 6). This family underlies modern neural NLP.

The course moves roughly from the symbolic families (rules, grammars) to the statistical and neural ones. Modern LLMs are probabilistic models built on vector representations.

---

### CONCEPT-INTRO-16 · explanation · Why NLP matters: data and multilingualism
*Chapter 01_Introduction TALN (slides), p. 7, 15, 18*

**Student:** Why do the slides say NLP is a key solution to the size of the datasphere and to multilingualism?

**The data problem.** A huge amount of human knowledge is now electronic, and most of it is unstructured natural-language text: web pages, journals, Wikipedia, social media. The slides cite global data creation of about 180 zettabytes ($10^{21}$ bytes) projected for 2025. No human can read even a tiny fraction, so tools are needed that understand text automatically: search, question answering, summarisation, information extraction.

**The language problem.** Internet growth now comes largely from emerging markets (China, Russia, India, Brazil, Mexico...). The digital universe is **multilingual**: Chinese, Russian, Hindi, Portuguese, Spanish and so on, not just English. Users expect to read and ask in their own language.

**Why NLP answers both:** it aims to build tools that **understand and generate** natural language, so that people can:

- ask semantically rich questions and get answers from the web,
- get help through conversation (virtual assistants),
- read automatic summaries,
- read documents translated from other languages.

---

### CONCEPT-INTRO-17 · comparison · Hand-written rules vs trained models
*Chapter 01_Introduction TALN (slides), p. 33*

**Student:** NLP apps can be built from expert rules or from trained models. How do these two approaches compare?

All NLP applications exploit the structure of human language, sometimes in sophisticated ways and sometimes trivially. The knowledge can come from two sources.

**Expert-written rules**
- Linguists or engineers write the knowledge down: regular expressions, grammars, dictionaries, if-then rules.
- **Pros:** transparent and controllable; no training data needed; precise for narrow, well-understood patterns (e.g. a regex for dates).
- **Cons:** expensive to write; brittle when facing unexpected input; hard to cover the variety and ambiguity of real language.

**Trained models** (the more recent approach)
- The knowledge is learned from large corpora: Naive Bayes, logistic regression, neural networks, transformers.
- **Pros:** scale to real language variety; handle ambiguity with probabilities; improve with more data.
- **Cons:** need (often labelled) data; harder to interpret; can learn biases from the data.

In practice they are combined: rules for tokenisation and normalisation, learned models for classification and generation. This course covers both, from regex in Chapter 2 to LLMs in Chapter 10.

---

### CONCEPT-INTRO-18 · explanation · Text analytics
*Chapter 01_Introduction TALN (slides), p. 31-32*

**Student:** What is text analytics and what is it used for?

**Text analytics** means deriving meaningful insights from unstructured text. It combines NLP, statistical analysis and machine learning to turn text into a **structured form** that can be analysed for patterns, trends and sentiments.

**Typical sources:** user-generated content such as weblogs, microblogs, forums, message boards and social media.

**Typical uses:**
- **Sentiment analysis:** are customers happy or unhappy with a product?
- **Product marketing:** what features do people mention and want?
- **Monitoring political opinions.**
- **Social media analytics.**
- **Tracking topics:** what is "hot" or being discussed right now.

**Why organisations use it:** to understand their customers better, find areas for improvement and make decisions based on real data, which ultimately improves customer satisfaction and loyalty.

Sentiment analysis is studied in detail in Chapter 4 (Naive Bayes) and Chapter 5 (logistic regression) as a text classification problem.

---

### CONCEPT-INTRO-19 · explanation · Web question answering
*Chapter 01_Introduction TALN (slides), p. 5, 29*

**Student:** What kinds of questions does web question answering have to handle, and why are some much harder?

The slides distinguish three kinds of question:

- **Definition questions:** "What is a tokenizer?" The answer is usually a sentence that already exists somewhere.
- **Factoid questions:** "What's the population of Timimoun?" The answer is a short fact (a number, a name, a date) that can be found in a text.
- **Complex questions** (how, why): "How did the Algerian people carry out the revolution?" These are much harder because the system may have to:
  - find information **embedded in other text** on a page, not stated as a direct answer,
  - **do inference**: draw conclusions from known facts,
  - **synthesise and summarise** information from multiple sources or pages.

Factoid QA is mostly retrieval plus extraction. Complex QA needs understanding, reasoning and generation, which is why modern systems use LLMs, often with retrieval (RAG, Chapter 12).

---

### CONCEPT-TXT-01 · explanation · Regular expressions
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 3-4, 15*

**Student:** What are regular expressions and why do we still learn them when we have neural models?

A **regular expression (regex)** is a formal language for specifying text strings: a pattern that describes a *set* of strings. For example, `[wW]oodchucks?` matches *woodchuck*, *Woodchuck*, *woodchucks* and *Woodchucks*.

**Why they still matter:**

- **They are part of almost every text-processing task**, including the pipelines of large neural language models: cleaning and formatting text, pre-processing, tokenisation rules.
- **Searching and extraction:** finding dates, prices, emails or URLs, web scraping, reformatting data.
- **Data analysis:** quickly counting or filtering patterns in a corpus before (or instead of) training anything.

**What they are not:** a general NLP solution. A regex cannot understand meaning or resolve ambiguity; for that we use the larger systems seen later in the course. But regexes are a precise, cheap and transparent tool, widely used in industry and academia, and they often sit inside those larger systems.

---

### CONCEPT-TXT-02 · explanation · Regex disjunction with brackets
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 5*

**Student:** How do square brackets and ranges work in regular expressions?

**Square brackets `[...]` match exactly one character from the set inside.**

| Pattern | Matches |
|---|---|
| `[wW]oodchuck` | *Woodchuck* or *woodchuck* |
| `[1234567890]` | any one digit |

**A dash inside the brackets gives a range**, so you don't have to list every character:

| Pattern | Matches | Example match |
|---|---|---|
| `[A-Z]` | one upper-case letter | **D**renched Blossoms |
| `[a-z]` | one lower-case letter | **m**y beans were impatient |
| `[0-9]` | one digit | Chapter **1**: Down the Rabbit Hole |

Things to remember:

- Brackets always stand for **one** character. `[wW]oodchuck` is 9 characters long, not 10.
- Ranges follow character codes, so `[A-Za-z]` is needed for all letters, in either case.
- To match a sequence of such characters, add repetition: `[0-9]+` is one or more digits.

---

### CONCEPT-TXT-03 · explanation · Negation in character classes
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 6*

**Student:** How does `[^...]` work in a regex, and when does `^` not mean negation?

**A caret as the first character inside brackets negates the set:** the class matches any single character that is *not* listed.

| Pattern | Matches |
|---|---|
| `[^A-Z]` | any character that is not an upper-case letter |
| `[^Ss]` | any character except *S* and *s* |
| `[^.]` | any character except a period |

**The caret negates only when it is first inside the brackets.**

- `[e^]` matches either *e* or a literal *^* ("Look up **^** now").
- Outside brackets, `^` is an **anchor** meaning "start of line", a completely different role.

**Special characters lose their meaning inside brackets.** `.`, `*`, `+` and `?` are literal there, so `[^.]` means "not a period", not "not any character".

A common use: `[^a-zA-Z]` finds the non-letter characters that separate words, which is the basis of simple space-and-punctuation tokenisation.

---

### CONCEPT-TXT-04 · explanation · Regex shorthand classes
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 7*

**Student:** What do `\d`, `\w` and `\s` mean in regular expressions?

They are **shorthand aliases** for common character classes. Each lower-case alias has an upper-case version that is its **negation**.

| Alias | Expansion | Meaning |
|---|---|---|
| `\d` | `[0-9]` | any digit |
| `\D` | `[^0-9]` | any non-digit |
| `\w` | `[a-zA-Z0-9_]` | any alphanumeric character or underscore (a "word" character) |
| `\W` | `[^\w]` | anything that is not a word character |
| `\s` | whitespace class | whitespace: space, tab, newline, carriage return, form feed |
| `\S` | `[^\s]` | any non-whitespace character |

Examples: `\d+` matches *451* in "Fahrenheit 451"; `\W` matches the *!* in "Look!".

They make patterns shorter and easier to read. `\w+` is a rough "word" pattern, although it would split *don't* and *U.S.A.*, which is why real tokenisers need more careful rules.

---

### CONCEPT-TXT-05 · comparison · Pipe disjunction vs bracket disjunction
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 8*

**Student:** What's the difference between using the pipe `|` and using square brackets for 'or' in a regex?

Both express disjunction ("this or that"), but at different scales.

| | Square brackets `[...]` | Pipe `|` |
|---|---|---|
| Chooses between | **single characters** | **whole strings or sub-patterns** |
| Example | `[wW]oodchuck` | `groundhog|woodchuck` |
| Matches | *woodchuck* or *Woodchuck* | the word *groundhog* or the word *woodchuck* |

For single characters they are equivalent: `a|b|c` is the same as `[abc]`.

But brackets **cannot** express "groundhog or woodchuck", because they always match exactly one character. That needs the pipe.

They can be combined: `[gG]roundhog|[Ww]oodchuck` matches all four capitalisations of the two names.

**Watch the precedence.** The pipe has the lowest precedence, so `gupp(y|ies)` needs parentheses. Without them, `guppy|ies` means "*guppy* or *ies*", not "*guppy* or *guppies*".

---

### CONCEPT-TXT-06 · comparison · Kleene star vs Kleene plus
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 9*

**Student:** What's the difference between `*`, `+`, `?` and `.` in regular expressions?

All four control **what** or **how many** characters are matched.

| Operator | Meaning | Example | Matches |
|---|---|---|---|
| `.` | any single character (wildcard) | `beg.n` | *begin*, *begun*, *beg3n*, *beg n* |
| `?` | previous character optional (0 or 1) | `woodchucks?` | *woodchuck*, *woodchucks* |
| `*` | **0 or more** of the previous character | `to*` | *t*, *to*, *too*, *tooo* |
| `+` | **1 or more** of the previous character | `to+` | *to*, *too*, *tooo* (not *t*) |

The key contrast is **`*` vs `+`**. The Kleene star accepts **zero** occurrences, so `to*` matches a lone *t*. The Kleene plus needs at least one. In fact `x+` is the same as `xx*`.

Common combination: `.*` means "any string, including the empty one". ELIZA-style rules like `.* I'M (depressed|sad) .*` use it to ignore everything around the key phrase.

The operators apply to the **single preceding character** unless you group with parentheses: `(ab)+` repeats *ab*.

---

### CONCEPT-TXT-07 · comparison · Caret as anchor vs caret as negation
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 6, 10*

**Student:** The caret `^` seems to mean two different things in regex. How do I tell them apart?

The meaning depends on **where** it appears.

**Outside brackets: anchor for the start of the line.** It matches a position, not a character.
- `^[A-Z]` matches an upper-case letter **at the start** of a line: "**P**alo Alto".
- Its partner is `$`, the end-of-line anchor: `\.$` matches a period at the very end, as in "The end**.**"

**First inside brackets: negation.**
- `[^A-Z]` matches any character that is **not** upper-case.

**Anywhere else inside brackets: a literal caret.**
- `[e^]` matches *e* or *^*.

Both meanings can appear in one pattern. `^[^A-Za-z]` means "a line that **starts with** a character that is **not** a letter", which matches the *1* in `1 "Hello"`.

So read it like this: a caret right after `[` negates; a caret at the start of a pattern anchors.

---

### CONCEPT-TXT-08 · explanation · Raw strings for Python regex
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 11*

**Student:** Why should I write Python regular expressions as raw strings like r"\d+"?

Because **Python and the regex engine both use the backslash** as an escape character, and Python processes it first.

In a normal Python string:
- `"\n"` is converted by Python into a newline character before the regex engine ever sees it.
- To pass the regex `\d+` you must write `"\\d+"`: Python turns `\\` into one backslash.
- To match a literal backslash in the text, you would need `"\\\\"`.

This is error-prone and hard to read.

**A raw string `r"..."` tells Python not to interpret backslashes.** The string reaches the regex engine exactly as written:

- `r"\d+"` matches one or more digits.
- `r"[tT]he"` matches *the* or *The*.
- `r"(\d+)"` with replacement `r"<\1>"` puts angle brackets around numbers. Without the `r`, `"\1"` would become a control character, not a back-reference.

Rule of thumb: **always** use raw strings for regex patterns and replacement strings in Python.

---

### CONCEPT-TXT-09 · explanation · Iterative regex development
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 12-13*

**Student:** How should I go about writing a regex to find every 'the' in a text? My first try keeps missing or over-matching.

That is normal: writing a regex is **iterative**, and each version fixes errors from the previous one. The slides' sequence:

1. `the` misses capitalised cases like *The* at the start of a sentence.
2. `[tT]he` now matches *The*, but also *the* inside *other*, *there*, *then* and *Theology*.
3. `\W[tT]he\W` requires a non-word character on each side, so only the standalone word matches.

Each step fixes one of **two kinds of error**:

- **False negatives:** strings we *should* have matched but didn't (*The* in step 1).
- **False positives:** strings we matched but *shouldn't* have (*other*, *there* in step 2).

Remaining issues: `\W` needs an actual character, so step 3 misses *the* at the very start or end of a line. One fix is `(^|\W)[tT]he(\W|$)`, or a word boundary `\b`.

The general method: test on real text, look at both kinds of error, refine, repeat.

---

### CONCEPT-TXT-10 · comparison · Precision vs recall
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 13-14*

**Student:** When refining a regex, what do precision and recall mean, and why do they pull against each other?

The slides call these **two antagonistic efforts** that every NLP system has to balance.

**Recall (coverage):** of everything that *should* be matched, how much did we find? Raising recall means **minimising false negatives**.
- `[tT]he` has higher recall than `the` because it also finds *The*.

**Precision (accuracy):** of everything we matched, how much is correct? Raising precision means **minimising false positives**.
- `\W[tT]he\W` has higher precision than `[tT]he` because it no longer matches *other* or *there*.

**Why they conflict:**
- Making a pattern **more general** catches more true cases but also more wrong ones: recall up, precision down.
- Making it **more specific** removes wrong matches but can lose true ones: precision up, recall down. Step 3 above misses *the* at line edges.

Which matters more depends on the application. A search engine may prefer recall; a system that automatically edits text should prefer precision. The same trade-off reappears in classifier evaluation in Chapter 4.

---

### CONCEPT-TXT-11 · explanation · Substitutions and capture groups
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 17-18*

**Student:** How do regex substitutions with capture groups like `\1` work?

**Substitution** replaces whatever a regex matches with another string.

- Unix: `s/colour/color/`
- Python: `re.sub(r'colour', 'color', text)` turns "The colour of the sky" into "The color of the sky".

**Capture groups** let the replacement reuse part of the match.

- Parentheses `( )` store what they match in a numbered **register**: 1, 2, 3...
- `\1` refers to the contents of register 1 (in the pattern or in the replacement).

Example: put angle brackets around every number.

```
s/([0-9]+)/<\1>/          # Unix
re.sub(r'(\d+)', r'<\1>', text)   # Python
```

"the 35 boxes" becomes "the <35> boxes": `(\d+)` captures *35*, and `<\1>` writes it back between the brackets.

**Several registers:** `the (.*)er they (.*), the \1er we \2` matches "the faster they ran, the faster we ran", but not "...the faster we ate". Here `\1` must repeat *fast* and `\2` must repeat *ran* exactly.

---

### CONCEPT-TXT-12 · comparison · Capturing vs non-capturing groups
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 19, 21*

**Student:** When should I use a non-capturing group `(?:...)` instead of normal parentheses?

Parentheses have **two functions**: they **group** terms (for `|` or repetition), and they **capture** the match into a numbered register.

**Normal (capturing) group `( )`:** groups *and* stores the match, so `\1`, `\2` can refer to it.

**Non-capturing group `(?: )`:** **groups only**. Nothing is stored and the register numbers are not used up.

Use a non-capturing group when you need parentheses for grouping but don't want to refer back to that part.

The slides' example:

```
/(?:some|a few) (people|cats) like some \1/
```

- `(?:some|a few)` only groups the alternatives.
- `(people|cats)` is therefore register **1**, so `\1` refers to *people* or *cats*.

It matches "some cats like some cats", but not "some cats like some people".

With a capturing first group, *some|a few* would become register 1, and you would have to write `\2` instead. Non-capturing groups keep numbering simple and save a little memory.

---

### CONCEPT-TXT-13 · comparison · Lemma vs word form
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 27*

**Student:** What's the difference between a lemma and a word form? Are 'cat' and 'cats' the same word?

It depends which notion of "word" you use.

**Lemma:** a set of words with the **same stem, the same part of speech and roughly the same word sense**. It is the dictionary headword.
- *cat* and *cats* have the **same lemma** (*cat*).
- *am*, *are*, *is* share the lemma *be*.

**Word form:** the **full inflected surface form** as it appears in text.
- *cat* and *cats* are **different word forms**.

**Why the choice matters:**
- For **counting vocabulary** or training a language model, word forms are usually used: *cats* behaves differently from *cat* in a sentence.
- For **search** and morphologically rich languages, merging forms into lemmas helps. A query for *cat* should find documents with *cats*, and data sparsity drops.

Another subtlety from the slides: in "I do uh main- mainly business data processing", are the fragment *main-* and the filled pause *uh* words? For speech transcripts, that is a design decision too.

---

### CONCEPT-TXT-14 · comparison · Types vs tokens
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 28*

**Student:** Can you explain types vs tokens with an example? I keep mixing them up.

- **Token:** an **instance** of a word in running text. Every occurrence counts.
- **Type:** an **element of the vocabulary**: a distinct word. Repeats count once.

The slides' sentence:

> they lay back on the Hassi Dalla3ah grass and looked at the stars and their

- **Tokens:** 15 words in running text.
- **Types:** *the* and *and* each occur twice, so 15 − 2 = **13** distinct types.

The answers in brackets on the slide show that counting depends on **decisions**:

- Treat *Hassi Dalla3ah* (a place name) as one multiword token: **14 tokens and 12 types**.
- If *they* and *their* are counted as one lemma, the type count drops again (11).

**Notation:** $N$ is the number of tokens, $V$ is the vocabulary (set of types), and $|V|$ is its size.

The distinction matters everywhere: N-gram counts are over tokens, while the vocabulary size $|V|$ appears in add-one smoothing.

---

### CONCEPT-TXT-15 · explanation · Heaps' law
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 29*

**Student:** What is Heaps' law and what does it tell us about vocabulary size?

**Heaps' law** (also called **Herdan's law**) describes how the vocabulary grows with corpus size:

$$|V| = kN^{\beta}$$

- $N$ is the number of tokens, $|V|$ the number of types.
- $k$ and $\beta$ are empirical constants. Typically $10 < k < 100$ and $0.67 < \beta < 0.75$.

**What it tells us:** since $\beta > 0.5$, the vocabulary grows **faster than the square root** of the corpus size, but slower than linearly. It **never stops growing**: more text always brings new words (names, rare words, typos, new coinages).

The slides' examples:

| Corpus | Tokens $N$ | Types $|V|$ |
|---|---|---|
| Switchboard conversations | 2.4 million | 20 thousand |
| Shakespeare | 884,000 | 31 thousand |
| COCA | 440 million | 2 million |
| Google N-grams | 1 trillion | 13+ million |

**Consequence:** any fixed vocabulary will meet unknown words at test time. This motivates the `<UNK>` token in N-gram models and **subword tokenisation** (BPE) in modern models.

---

### CONCEPT-TXT-16 · explanation · How corpora vary
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 30-31*

**Student:** The slides say 'words don't appear out of nowhere'. What are the dimensions along which corpora vary?

Every text is produced by a specific writer, at a specific time, in a specific variety of a specific language, for a specific function. Corpora therefore vary along several dimensions:

- **Language:** about 7,097 languages exist. Most NLP resources cover only a few of them.
- **Variety:** dialects and sociolects, e.g. African American English, where tweets may contain forms like *iont* ("I don't").
- **Code switching:** speakers mix languages within a sentence, e.g. Spanish/English "Por primera vez veo a @username actually being hateful!" or Hindi/English. Algerian Darija mixed with French is another familiar case.
- **Genre:** newswire, fiction, scientific articles, Wikipedia, social media.
- **Author demographics:** age, gender, ethnicity and so on.

**Why it matters:** a model learns the language *of its training corpus*. A tokeniser, tagger or language model trained on newswire will perform worse on tweets, dialect or code-switched text. That is why choosing and documenting the corpus is a key design decision.

---

### CONCEPT-TXT-17 · explanation · Text normalisation and space-based tokenisation
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 33-34*

**Student:** What does text normalisation involve, and how far does splitting on spaces get us?

**Every NLP task needs some text normalisation**, usually in three steps:

1. **Tokenising**, i.e. segmenting the text into words.
2. **Normalising word formats** (case folding, lemmatisation or stemming).
3. **Segmenting** the text into sentences.

**Space-based tokenisation** is the simplest way to do step 1:

- It works for writing systems that put spaces between words: Latin, Arabic, Cyrillic, Greek and so on.
- Split the text at spaces, and optionally at punctuation as well.

**Its limits:**

- Punctuation cannot always be split off: *Ph.D.*, *AT&T*, prices, dates, URLs, hashtags, email addresses.
- Clitics hide inside words: *we're*, *j'ai*, *l'honneur*.
- Multiword expressions such as *rock 'n' roll* or *Hassi Dalla3ah* may be better kept as one token.
- Languages such as Chinese, Japanese and Thai don't use spaces between words at all.

So space-based tokenisation is a useful baseline, but real tokenisers use more careful rules, or learned subword vocabularies like BPE.

---

### CONCEPT-TXT-18 · explanation · Issues in tokenisation
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 39*

**Student:** Why can't a tokenizer just remove all punctuation and split on spaces?

Because punctuation is often **part of a token**, and spaces don't always mark word boundaries.

**Punctuation that must be kept:**
- abbreviations: *m.p.h.*, *Ph.D.*, *AT&T*
- prices: `$45.55`
- dates: *01/02/06*
- URLs: *http://www.stanford.edu*
- hashtags: *#nlproc*
- email addresses: *someone@cs.colorado.edu*

Removing the punctuation would destroy all of these, or split them into meaningless pieces.

**Clitics:** words that cannot stand alone and attach to another word. Examples: *'re* (are) in *we're*, French *je* in *j'ai*, *le* in *l'honneur*. A tokeniser may need to split them off to recover *we* + *are*.

**Multiword expressions (MWEs):** should *Hassi Dalla3ah* or *rock 'n' roll* be one token? They have a single meaning, but they contain spaces.

These decisions depend on the application, which is why tokenisers are usually built from carefully ordered **regular expressions** (or learned from data), not from a single split rule.

---

### CONCEPT-TXT-19 · explanation · Regex-based tokenisation in NLTK
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 40*

**Student:** How does NLTK's regexp tokenizer handle something like 'That U.S.A. poster-print costs $12.40...'?

It uses **one verbose regex with several alternatives**, tried in order. Each alternative describes one kind of token:

1. **Abbreviations:** `([A-Z]\.)+` keeps *U.S.A.* in one piece.
2. **Words with optional internal hyphens:** `\w+(-\w+)*` gives *poster-print*.
3. **Currency and percentages**, e.g. `\$?\d+(\.\d+)?%?`, gives `$12.40`.
4. **Ellipsis:** `\.\.\.` keeps *...* together.
5. **Single punctuation marks** as separate tokens.

The result:

```
['That', 'U.S.A.', 'poster-print', 'costs', '$12.40', '...']
```

Why it works: the **specific patterns come first**. If the generic "word" pattern ran first, *U.S.A.* would be split into *U*, *.*, *S*... and `$12.40` into `$`, `12`, `.`, `40`.

The `(?x)` flag allows **verbose mode**: whitespace and `#` comments inside the pattern are ignored, so each alternative can be documented on its own line.

This is the "rules" approach to tokenisation: fast and transparent, but every new token type must be added by hand.

---

### CONCEPT-TXT-20 · explanation · BPE token learner
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 47-48*

**Student:** Can you explain the Byte Pair Encoding token learner algorithm step by step?

BPE builds a vocabulary of subword tokens **from data**, by repeatedly merging the most frequent pair of adjacent symbols.

**Start:** the vocabulary is the set of all individual characters in the corpus, and the corpus is represented as sequences of characters.

**Repeat $k$ times:**
1. Find the two symbols $t_L, t_R$ that are **most frequently adjacent** in the corpus.
2. Create a new symbol $t_{NEW} = t_L + t_R$ (concatenation) and **add it to the vocabulary**.
3. **Replace every adjacent** $t_L\ t_R$ in the corpus with $t_{NEW}$.

**Return** the vocabulary $V$.

Points to note:

- $k$, the number of merges, is a **hyperparameter**. It controls the final vocabulary size: original characters + $k$ merged tokens.
- Frequent words end up as **single tokens**; rare words remain split into **subword pieces**.
- The order of merges is also kept, because the **token segmenter** replays the merges in that order on new text.
- In practice BPE runs **inside words**, with an end-of-word symbol, so merges never cross word boundaries.

---

### CONCEPT-TXT-21 · explanation · BPE worked example
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 50-54*

**Student:** Can you walk through the BPE example with low, lowest, newer, wider, new?

**Corpus with counts:** 5 *low*, 2 *lowest*, 6 *newer*, 3 *wider*, 2 *new*.

After adding the end-of-word symbol `_`, the starting vocabulary is the characters: `_ d e i l n o r s t w`.

**Merges, each choosing the most frequent adjacent pair:**

1. **e r → er:** count 9 (6 in *newer* + 3 in *wider*).
2. **er _ → er_:** count 9. *newer_* and *wider_* now end in `er_`.
3. **n e → ne:** count 8 (6 *newer* + 2 *new*).
4. **ne w → new:** count 8.
5. **l o → lo:** count 7 (5 *low* + 2 *lowest*).
6. **lo w → low:** count 7.
7. **new er_ → newer_:** count 6.
8. **low _ → low_:** count 5.

**Final vocabulary:** the 11 characters plus `er, er_, ne, new, lo, low, newer_, low_`.

Notice what was learned: the frequent words *newer* and *low* became whole tokens, while the suffix *er_* became a reusable piece. A new word like *lower* can then be segmented as `low` + `er_` even though it never appeared in training.

---

### CONCEPT-TXT-22 · comparison · BPE token learner vs token segmenter
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 46, 55*

**Student:** Subword tokenizers have a token learner and a token segmenter. What does each part do?

All subword algorithms (BPE, unigram language-model tokenisation, WordPiece) have the same two parts.

**Token learner (training time)**
- **Input:** a raw training corpus.
- **Output:** a vocabulary, plus for BPE the **ordered list of merges**.
- It uses **training-corpus frequencies** to decide which merges to make.

**Token segmenter (test time)**
- **Input:** a raw test sentence and the learned vocabulary and merges.
- **Output:** the sentence split into tokens.
- For BPE, it **replays the learned merges greedily, in the order they were learned**: first every `e r` becomes `er`, then every `er _` becomes `er_`, and so on.
- **Test-data frequencies play no role**. Only the training frequencies that fixed the merge order matter.

**Example** with the merges learned from the *low / newer / wider* corpus:
- `n e w e r _` becomes **newer_**, a single token.
- `l o w e r _` becomes **low er_**, two tokens, although *lower* was never seen in training.

Separating the two parts means the vocabulary is learned once and applied consistently to any new text.

---

### CONCEPT-TXT-23 · explanation · End-of-word symbol in BPE
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 49*

**Student:** Why does BPE add a special end-of-word symbol before learning merges?

Most subword algorithms run **inside space-separated words**. The end-of-word symbol (written `_` or `</w>`) marks where each word ends, and that information matters:

- **It distinguishes word-final pieces from word-internal ones.** `er_` (as in *newer*, *wider*) is a different token from `er` (as in *eraser*). The model learns that some pieces are typically suffixes.
- **It lets the original words be recovered.** After segmenting, the symbols show where one word stops and the next begins, so the text can be detokenised.
- **Merges never cross words**, because the corpus is processed word by word.

The pre-processing step from the slides:

```
def add_end_of_word_symbol(text):
    words = text.split()
    return ' '.join([word + '__' for word in words])
```

Each word is then split into characters, giving entries like `l o w _` and `n e w e r _`.

In the worked example, the merges `er _ → er_` and `low _ → low_` only happen because the end-of-word symbol is there.

---

### CONCEPT-TXT-24 · comparison · Whitespace vs character vs subword tokenisation
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 41-45*

**Student:** Compare whitespace tokenization, single-character tokenization and subword tokenization like BPE.

| | Whitespace (words) | Single characters | Subwords (BPE etc.) |
|---|---|---|---|
| Unit | text between spaces | each character | frequent words + frequent word pieces |
| Vocabulary size | huge, and keeps growing (Heaps' law) | tiny and fixed | chosen: characters + $k$ merges |
| Unknown words | yes: an unseen word becomes `<UNK>` | none | almost none: rare words split into known pieces |
| Sequence length | short | very long | in between |
| Meaning per token | high | low | medium; pieces are often morphemes |
| Languages without spaces | doesn't work | works (common for Chinese) | works |

**Whitespace** is simple, but fails on Chinese, Japanese and Thai and leaves the unknown-word problem.

**Characters** remove unknown words, but each token carries little meaning and sequences become long, which is costly for neural models.

**Subword tokenisation** lets **the data decide**. Frequent words like *newer* stay whole, rare words split into meaningful pieces like *low* + *er_*. That compromise is why BPE and its relatives are used by modern LLMs.

---

### CONCEPT-TXT-25 · explanation · BPE tokens and morphemes
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 56*

**Student:** Why do the subword tokens learned by BPE often look like morphemes?

A **morpheme** is the smallest meaning-bearing unit of a language. *Unlikeliest* has three: *un-*, *likely* and *-est*.

BPE knows nothing about meaning. It only merges **frequent adjacent pairs**. But in real text, the character sequences that recur across *many different words* are exactly the **affixes and stems**:

- *-er*, *-est*, *-ing*, *-ed*, *-s* attach to thousands of words,
- *un-*, *re-* and common stems like *low* or *new* repeat in many forms.

So high-frequency pieces tend to line up with morphemes. In the slides' example, BPE learned `er_` (a comparative suffix) and `low` (a stem) and then segmented the unseen *lower* as `low` + `er_`.

**Caveat:** the alignment is only approximate. BPE can produce pieces that cut across morpheme boundaries, or that merge a whole frequent word with no internal analysis. It is a statistical approximation of morphology, not a morphological parser.

---

### CONCEPT-TXT-26 · comparison · Lemmatisation vs stemming
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 59-62*

**Student:** What's the difference between lemmatization and stemming?

Both reduce word variants to a shared form, but they differ in how carefully.

**Lemmatisation:** maps each word to its **lemma**, the dictionary headword.
- *am, are, is* → *be*; *car, cars, car's, cars'* → *car*; Spanish *quiero*, *quieres* → *querer*.
- "He is reading detective stories" → "He be read detective story".
- Done by **morphological parsing**: the word is analysed into stem and affixes, using knowledge of the language.
- The output is a real word, and irregular forms are handled.

**Stemming:** **chops off affixes crudely** with rules.
- Porter stemmer rules: *-ational* → *-ate* (*relational* → *relate*), *-sses* → *-ss* (*grasses* → *grass*), *-ing* → nothing if the stem has a vowel (*motoring* → *motor*).
- Output can be a non-word: *Billy* → *Billi*, *accurate* → *accur*, *copy* → *copi*.
- Cannot relate *am* to *be*.

**Trade-off:** stemming is fast, simple and needs no dictionary, which is often good enough for information retrieval. Lemmatisation is more accurate, but needs more linguistic resources.

---

### CONCEPT-TXT-27 · explanation · Porter stemmer
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 61-62*

**Student:** How does the Porter stemmer work?

The Porter stemmer reduces words to stems with a **cascade of rewrite rules**: the rules are grouped into passes, and the output of each pass is the input of the next.

Sample rules from the slides:

| Rule | Example |
|---|---|
| *-ational* → *-ate* | *relational* → *relate* |
| *-ing* → ε (nothing) **if the stem contains a vowel** | *motoring* → *motor*, but *sing* stays *sing* |
| *-sses* → *-ss* | *grasses* → *grass* |

The vowel condition prevents absurd cuts like *sing* → *s*.

Applied to a passage from *Treasure Island*, the output looks like:

> *Thi wa not the map we found in Billi Bone s chest but an accur copi complet in all thing name...*

The stems are often **not real words** (*thi*, *accur*, *copi*), but that doesn't matter for its main use, **information retrieval**: what matters is that *accurate* and *accuracy* map to the same stem so they match each other.

Limits: it is English-specific, it over-stems some words and under-stems others, and it ignores irregular forms.

---

### CONCEPT-TXT-28 · explanation · Morphemes and morphological parsing
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 60*

**Student:** What are stems and affixes, and what does a morphological parser output?

**Morphemes** are the small meaningful units that make up words. There are two kinds:

- **Stems:** the core meaning-bearing units. *cat* in *cats*, *happy* in *unhappiness*.
- **Affixes:** parts attached to stems, often with grammatical functions. *-s* (plural), *un-* (negation), *-ness* (makes a noun).

A **morphological parser** splits a word into its morphemes and identifies what each contributes:

- *cats* → stem **cat** + **-s** (plural).
- Spanish *amaren* ("if in the future they would love") → stem **amar** ("to love") + features **3PL** (third person plural) and **future subjunctive**.

So the output is not just a shorter string: it is the **lemma plus grammatical features**. This is what makes proper **lemmatisation** possible, since you need to know that *amaren* is a form of *amar* to map it to its lemma.

Morphology matters much more in languages like Spanish, Arabic or Turkish, where one word can carry person, number, tense and mood all at once.

---

### CONCEPT-TXT-29 · explanation · Sentence segmentation
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 64*

**Student:** How is sentence segmentation done, and why is the period the hard part?

**Question marks and exclamation marks** are mostly unambiguous sentence ends. **The period is very ambiguous.** It can be:

- a **sentence boundary**,
- part of an **abbreviation**: *Inc.*, *Dr.*, *U.S.A.*,
- part of a **number**: *.02%*, *4.3*.

**Common algorithm:**

1. **Tokenise first.** Use rules or a machine-learning classifier to decide, for each period, whether it is (a) **part of the word** or (b) a **sentence boundary**.
2. An **abbreviation dictionary** helps: if the token before the period is a known abbreviation like *Dr*, the period probably belongs to it.
3. **Then segment with rules** based on this tokenisation: a boundary-period, `?` or `!` ends a sentence.

Hard cases remain. In "He works at Apple Inc. The company is big", the period after *Inc.* is **both** an abbreviation and a sentence end. That is why classifiers use features such as whether the next word is capitalised.

---

### CONCEPT-TXT-30 · explanation · Minimum edit distance definition
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 66-69*

**Student:** What is minimum edit distance, and why is the distance between intention and execution 5 or 8?

**Minimum edit distance** between two strings is the minimum number of editing operations needed to transform one into the other. The operations are:

- **Insertion** of a character,
- **Deletion** of a character,
- **Substitution** of one character for another.

It measures **string similarity**: spell correction (is *graffe* closest to *graf*, *graft*, *grail* or *giraffe*?), DNA sequence alignment, MT and speech-recognition evaluation.

**intention → execution**, with the best alignment:

```
I N T E * N T I O N
* E X E C U T I O N
d s s   i s
```

That is 1 deletion (*i*), 3 substitutions (*n→e*, *t→x*, *n→u*), 1 insertion (*c*), and 5 matches.

- **Each operation costs 1:** 1 + 3 + 1 = **5**.
- **Levenshtein costs (substitution = 2):** 1 + 3×2 + 1 = **8**.

A substitution costing 2 makes sense because it equals a deletion plus an insertion. The final cell of the dynamic-programming table for these two words is indeed 8.

---

### CONCEPT-TXT-31 · explanation · Dynamic programming for edit distance
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 74-79*

**Student:** How does the dynamic programming recurrence for minimum edit distance work?

Define $D(i,j)$ as the edit distance between the first $i$ characters of $X$ and the first $j$ characters of $Y$. The answer is $D(n,m)$.

**Initialisation:** turning a prefix into the empty string, or the reverse:

$$D(i,0) = i, \qquad D(0,j) = j$$

**Recurrence (Levenshtein costs):**

$$D(i,j) = \min \begin{cases} D(i-1,j) + 1 & \text{deletion} \\ D(i,j-1) + 1 & \text{insertion} \\ D(i-1,j-1) + \begin{cases} 2 & X(i) \neq Y(j) \\ 0 & X(i) = Y(j) \end{cases} & \text{substitution or match} \end{cases}$$

**Why it works:** the best way to align two prefixes must end in one of three ways: delete $X(i)$, insert $Y(j)$, or align $X(i)$ with $Y(j)$. Each option reuses an already-computed smaller subproblem.

**Bottom-up:** fill the table from $D(0,0)$ upwards, so every cell needs only its left, lower and diagonal neighbours. For *intention* vs *execution* the top-right cell gives $D(9,9) = 8$.

This is **dynamic programming**: solve a problem by combining stored solutions to its subproblems.

---

### CONCEPT-TXT-32 · explanation · Backtrace and alignment
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 80-84*

**Student:** Edit distance gives a number, but how do we get the actual alignment between the two strings?

The distance alone isn't enough: we often need to **align each character** of one string with a character (or a gap) in the other. For that we add a **backtrace**:

1. **While filling the table**, each time we compute $D(i,j)$, store a pointer `ptr(i,j)` recording **which neighbour gave the minimum**:
   - ↓ from $D(i-1,j)$: deletion,
   - ← from $D(i,j-1)$: insertion,
   - ↙ from $D(i-1,j-1)$: substitution or match.
   Several pointers can be stored if there is a tie.
2. **When we reach the end**, start from the top-right cell $D(n,m)$ and **follow the pointers back** to $D(0,0)$.
3. **Read off the alignment** from the path: each diagonal step aligns two characters, each vertical or horizontal step aligns a character with a gap.

**Complexity:**

- Time: $O(nm)$, one computation per cell.
- Space: $O(nm)$, the table and pointers.
- Backtrace: $O(n+m)$, since each step moves at least one row or column.

---

### CONCEPT-TXT-33 · explanation · Weighted minimum edit distance
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 85-88*

**Student:** Why would we use weighted edit distance instead of giving every edit the same cost?

Because **not all edits are equally likely**:

- **Spell correction:** some letters are mistyped for others much more often, e.g. neighbouring keys or similar-sounding vowels.
- **Biology:** some insertions and deletions are more likely than others.

The weights come from data, for instance a **confusion matrix of spelling errors**. `sub[X,Y]` counts how often *X* was typed instead of the correct *Y*. In the slides' matrix, *a* typed instead of *e* occurs 342 times and *e* instead of *a* 388 times, while most consonant swaps are rare.

**Weighted recurrence:** replace each constant cost with a cost that depends on the characters:

$$D(i,j) = \min \begin{cases} D(i-1,j) + del[x(i)] \\ D(i,j-1) + ins[y(j)] \\ D(i-1,j-1) + sub[x(i), y(j)] \end{cases}$$

with $D(0,0) = 0$, $D(i,0) = D(i-1,0) + del[x(i)]$ and $D(0,j) = D(0,j-1) + ins[y(j)]$.

The algorithm is unchanged; only the costs differ. Frequent, plausible errors get **low cost**, so the corrections they suggest rank higher.

---

### CONCEPT-TXT-34 · comparison · Edit distance as search vs dynamic programming
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 72-75*

**Student:** Why don't we compute edit distance with a normal search algorithm instead of dynamic programming?

**As a search problem:**
- **Initial state:** the word we are transforming.
- **Operators:** insert, delete, substitute.
- **Goal state:** the word we want to reach.
- **Path cost:** the number of edits, which we minimise.

This is a correct formulation, but **the space of edit sequences is huge**. A naive search would explore an enormous number of paths, and many distinct paths reach the **same intermediate state**. For example, inserting and then deleting gives the same string as doing nothing.

**Dynamic programming's insight:** we don't need every path to a state, only the **shortest path to each state**.

- A "state" is a pair of prefixes: the first $i$ characters of $X$ aligned with the first $j$ of $Y$. There are only $(n+1)(m+1)$ of them.
- $D(i,j)$ stores the best cost for each state, computed once and reused.

| | Naive search | Dynamic programming |
|---|---|---|
| Repeated states | explored many times | computed once |
| Cost | exponential | $O(nm)$ |

The same idea, keeping only the best path into each state, is used later in Viterbi decoding and CKY parsing.

---

### CONCEPT-LM-01 · explanation · Probabilistic Language Models
*Chapter 03_Language Modeling (slides), p. 3-4*

**Student:** What exactly is a language model, and why would we want to put a probability on a sentence?

A **language model (LM)** is any model that computes either

- the probability of a whole word sequence, $P(W) = P(w_1, w_2, \dots, w_n)$, or
- the probability of the next word given the previous ones, $P(w_n \mid w_1, \dots, w_{n-1})$.

The two are equivalent: with the chain rule, next-word probabilities multiply out to the sentence probability.

**Why it is useful:** many tasks have to choose between several candidate word sequences, and the LM tells us which one is more plausible as language.

- **Spell correction:** "fifteen *minuets* from my house" vs "fifteen *minutes* from my house". Since $P(\text{about fifteen minutes from}) > P(\text{about fifteen minuets from})$, we pick *minutes*.
- **Speech recognition:** the audio may fit both "I saw a van" and "eyes awe of an", but $P(\text{I saw a van}) \gg P(\text{eyes awe of an})$.
- **Augmentative communication:** suggesting the most likely next word for people who select words with eye gaze.
- Summarization, question answering, machine translation and so on.

In this chapter the LM is built from **N-gram counts**, the simplest approach. The same definition holds for the neural LMs and LLMs seen later: they are also models of $P(w_n \mid \text{history})$.

---

### CONCEPT-LM-02 · explanation · Chain Rule of Probability
*Chapter 03_Language Modeling (slides), p. 5-8*

**Student:** The chain rule gives the exact probability of a sentence. So why can't we just use it with counts instead of making approximations?

The chain rule is exact:

$$P(w_1 w_2 \dots w_n) = \prod_{i} P(w_i \mid w_1 \dots w_{i-1})$$

For example, $P(\text{its water is so transparent}) = P(\text{its}) \times P(\text{water} \mid \text{its}) \times P(\text{is} \mid \text{its water}) \times \dots$

The problem is **estimating** each factor. The natural idea is to count and divide:

$$P(\text{the} \mid \text{its water is so transparent that}) = \frac{C(\text{its water is so transparent that the})}{C(\text{its water is so transparent that})}$$

This fails in practice:

- **Language is creative.** There are far too many possible sentences, so most long histories never appear in any corpus, even a huge one.
- **Zero counts:** the numerator, and often the denominator, is 0. We would assign probability 0 (or an undefined ratio) to perfectly normal sentences.

So the chain rule is not wrong; its conditional probabilities are just impossible to estimate reliably with long histories. This is why we make the **Markov assumption**: we keep only the last few words of the history, whose counts we *can* estimate.

---

### CONCEPT-LM-03 · explanation · Markov Assumption
*Chapter 03_Language Modeling (slides), p. 9-11*

**Student:** Can you explain the Markov assumption in N-gram models and what we lose by making it?

**The assumption:** the probability of a word depends only on the last few words, not on the whole history.

$$P(w_i \mid w_1 \dots w_{i-1}) \approx P(w_i \mid w_{i-k} \dots w_{i-1})$$

- **Bigram** ($k=1$): $P(\text{the} \mid \text{its water is so transparent that}) \approx P(\text{the} \mid \text{that})$
- **Trigram** ($k=2$): $\approx P(\text{the} \mid \text{transparent that})$

The sentence probability then becomes $P(w_1 \dots w_n) \approx \prod_i P(w_i \mid w_{i-k} \dots w_{i-1})$.

**Why we make it:** short contexts occur often enough in a corpus to be counted reliably, while full histories almost never repeat. Markov models in general are the class of models that predict the future without looking too far into the past.

**What we lose:** any dependency longer than the window. In *"The computer which I had just put into the machine room on the fifth floor **crashed**"*, the verb *crashed* agrees with *computer*, many words earlier. A trigram model only sees *"fifth floor"* when predicting *crashed*.

So N-gram models are, strictly, an **insufficient model of language**. In practice we can often get away with them, and later chapters (RNNs, Transformers) are largely about capturing these longer dependencies.

---

### CONCEPT-LM-04 · explanation · Maximum Likelihood Estimation
*Chapter 03_Language Modeling (slides), p. 16-17, 59*

**Student:** Why is the count-and-divide bigram estimate called the 'maximum likelihood' estimate? What is it maximizing?

The bigram MLE is

$$P(w_i \mid w_{i-1}) = \frac{C(w_{i-1}\, w_i)}{C(w_{i-1})}$$

It is called **maximum likelihood** because, of all possible parameter settings, these relative frequencies make the **training corpus itself as likely as possible** under the model.

**Unigram example:** "bagel" occurs 400 times in a 1,000,000-word corpus. The MLE is $P(\text{bagel}) = 400 / 1{,}000{,}000 = 0.0004$. No other value makes "bagel appears 400 times in a million words" more probable.

**Bigram example** with the corpus `<s> I am Sam </s>`, `<s> Sam I am </s>`, `<s> I do not like green eggs and ham </s>`:

- $P(\text{I} \mid \texttt{<s>}) = 2/3$ (2 of the 3 sentences start with *I*)
- $P(\text{am} \mid \text{I}) = 2/3$
- $P(\texttt{</s>} \mid \text{Sam}) = 1/2$

**The catch:** maximizing the likelihood of the *training* data is not the same as predicting *new* text well. The MLE gives probability 0 to every N-gram it never saw, which is why we later need smoothing. The estimate is "most likely" for this corpus, and may be a bad estimate for another one.

---

### CONCEPT-LM-05 · explanation · Log Probabilities
*Chapter 03_Language Modeling (slides), p. 23*

**Student:** Why do language models compute everything with log probabilities instead of multiplying probabilities directly?

A sentence probability is a product of many numbers smaller than 1, so it shrinks quickly with sentence length. Even a short sentence in the Berkeley Restaurant example gets $P(\texttt{<s>}\text{ I want english food }\texttt{</s>}) \approx 0.000031$. Over a long text the product becomes so small that it **underflows** to 0 in floating point, which also breaks any later division (for example in perplexity).

Taking logs turns the product into a sum:

$$\log(p_1 \times p_2 \times p_3 \times p_4) = \log p_1 + \log p_2 + \log p_3 + \log p_4$$

**Benefits:**

1. **No underflow:** the sum of logs is a moderate negative number instead of a vanishingly small one.
2. **Speed:** adding is cheaper than multiplying.
3. **Nothing is lost:** $\log$ is monotonic, so comparing log probabilities gives the same ranking as comparing probabilities. If we need the actual probability, we take $\exp$ at the end.

The same idea appears later: training objectives such as cross-entropy are written as sums of log probabilities.

---

### CONCEPT-LM-06 · explanation · Perplexity
*Chapter 03_Language Modeling (slides), p. 36-38*

**Student:** What is perplexity, and how should I interpret a perplexity value?

**Perplexity** is the standard intrinsic metric for language models: the inverse probability of the test set, normalized by the number of words $N$.

$$PP(W) = P(w_1 w_2 \dots w_N)^{-\frac{1}{N}} = \sqrt[N]{\frac{1}{P(w_1 w_2 \dots w_N)}}$$

With the chain rule, and then a bigram approximation:

$$PP(W) = \sqrt[N]{\prod_{i=1}^{N} \frac{1}{P(w_i \mid w_{i-1})}}$$

**How to read it:**

- **Lower is better.** Because of the inverse, a higher test-set probability gives a lower perplexity, so minimizing perplexity is the same as maximizing the probability of the test set.
- **Range:** probability is in $[0,1]$, perplexity is in $[1, \infty)$. A perplexity of 1 would mean the model predicts every word with certainty.
- **Intuition:** perplexity is roughly "how many words the model is choosing between, on average" at each step (its weighted average branching factor). A perplexity of 170 means the model is about as uncertain as if it were picking uniformly among 170 words.

**Example (WSJ, 38M training words, 1.5M test words):** unigram 962, bigram 170, trigram 109, so more context makes the model less surprised.

**Caveat:** perplexity measures how well the model predicts words. A lower perplexity does not guarantee better performance in a downstream application.

---

### CONCEPT-LM-07 · explanation · Perplexity
*Chapter 03_Language Modeling (slides), p. 39*

**Student:** My notes say perplexity is a 'weighted average branching factor'. What does that mean? Can you show it with an example?

The **branching factor** of a language is the number of words that can follow any word.

**Example:** the language $L = \{\text{red}, \text{blue}, \text{green}\}$, where any word can follow any word, so the branching factor is 3. Test set $T$ = "red red red red blue" ($N=5$).

**Model A, uniform** ($P = 1/3$ for every word):

$$PP_A(T) = \left(\left(\tfrac{1}{3}\right)^5\right)^{-1/5} = \left(\tfrac{1}{3}\right)^{-1} = 3$$

The perplexity equals the branching factor: the model is choosing among 3 words with no preference.

**Model B, trained on data where red is common** ($P(\text{red}) = 0.8$, $P(\text{green}) = P(\text{blue}) = 0.1$):

$$PP_B(T) = (0.8 \times 0.8 \times 0.8 \times 0.8 \times 0.1)^{-1/5} = 0.04096^{-1/5} \approx 1.89$$

The language still allows 3 choices, but model B knows that one choice is much more likely, so it is effectively choosing among about **1.89** equally likely words.

**Takeaway:** perplexity is the number of choices the model *behaves as if* it has at each step, with the probabilities weighting them. A better model concentrates probability on the words that actually occur, so its effective branching factor, and its perplexity, goes down.

---

### CONCEPT-LM-08 · explanation · Training, Dev and Test Sets
*Chapter 03_Language Modeling (slides), p. 30-33*

**Student:** Why do we need a separate dev set when evaluating language models? Isn't a train/test split enough?

**Training set:** used to estimate the model's parameters (the N-gram counts and probabilities).

**Test set:** unseen data used to measure generalization. It must stay strictly separate. If test sentences leak into training, the LM gives them an artificially high probability, its perplexity looks better than it really is, and we are **"training on the test set"**, which is bad science.

**Why a third set (dev / validation) is needed:** we usually try many variants: N-gram order, smoothing method, interpolation weights and so on. If we check each variant on the test set, we gradually pick the changes that happen to work on *that particular* test set. We are then implicitly tuning to it, and the final score is again over-optimistic.

**The workflow:**

1. Train on the **training set**.
2. Compare variants and tune choices on the **dev set**, as many times as needed.
3. Evaluate the final model on the **test set** once, or only a few times.

**Choosing the sets:** for a task-specific LM, the test set should look like the language of that task. For a general-purpose LM, neither set should come from a single domain, author or language.

---

### CONCEPT-LM-09 · explanation · Zero Probabilities and Sparsity
*Chapter 03_Language Modeling (slides), p. 53-55*

**Student:** What is the 'zeros' problem in N-gram models, and why does it break perplexity?

**The problem:** any finite training corpus misses many perfectly acceptable word sequences. With maximum likelihood estimates, an N-gram that never appeared in training gets probability **exactly 0**.

**Example:**
- Training set: "... ate lunch", "... ate dinner", "... ate a", "... ate the"
- Test set: "... ate lunch", "... ate **breakfast**"

Since *ate breakfast* was never seen, $P(\text{breakfast} \mid \text{ate}) = 0$.

**Why it is serious:**

1. **One zero kills the whole sentence.** The sentence probability is a product, so a single zero bigram makes the entire test sentence, and the whole test set, probability 0.
2. **Perplexity becomes undefined.** $PP(W) = P(W)^{-1/N}$ requires dividing by $P(W)$; with $P(W)=0$ we cannot compute it.
3. **The model underestimates plausible text in general,** not just in the zero cases, because it hands all its probability mass to what it happened to see.

**The fix** is **smoothing**: take a little probability mass from seen N-grams and give it to unseen ones, so that nothing plausible gets probability 0. Add-one (Laplace) smoothing is the simplest version; backoff and interpolation are better options for N-gram LMs.

---

### CONCEPT-LM-10 · explanation · Add-one (Laplace) Smoothing
*Chapter 03_Language Modeling (slides), p. 57-58, 64-65*

**Student:** How does add-one smoothing work, and why do the slides call it a 'blunt instrument'?

**Intuition:** pretend we saw every word one more time than we actually did, so that no count is zero. Smoothing in general "steals" probability mass from seen events to give to unseen ones.

**Bigram estimates:**

$$P_{MLE}(w_i \mid w_{i-1}) = \frac{C(w_{i-1} w_i)}{C(w_{i-1})} \qquad P_{Add\text{-}1}(w_i \mid w_{i-1}) = \frac{C(w_{i-1} w_i) + 1}{C(w_{i-1}) + V}$$

We add 1 to every bigram count. To keep a valid distribution we add $V$ to the denominator, since there are $V$ possible next words, each getting +1.

**Why it is a blunt instrument:** for N-grams, $V$ is large and most possible bigrams are unseen. Giving +1 to every one of them moves **too much** probability mass to unseen events. In the Berkeley Restaurant corpus:

- $P(\text{to} \mid \text{want})$ drops from **0.66** (MLE) to **0.26** after add-one smoothing, even though *want to* was seen 608 times.

So add-one distorts frequent, reliable events a lot.

**Where it is still used:** not for N-gram LMs, where interpolation and backoff work better, but in models where the number of zeros is not so huge. **Text classification** (Naive Bayes) is the typical example.

---

### CONCEPT-LM-11 · explanation · Sampling from a Language Model
*Chapter 03_Language Modeling (slides), p. 42-46*

**Student:** How do we generate sentences by sampling from an N-gram language model?

**Sampling** means generating words according to the probabilities the model assigns: likely sentences come out often and unlikely ones rarely. It is a good way to *see* what knowledge a model has captured.

**Sampling one word (unigram):**

1. Lay out all the words on the interval $[0, 1]$, each covering a segment proportional to its probability (a cumulative probability line).
2. Draw a random number between 0 and 1.
3. Output the word whose segment contains it.
4. Repeat until the sentence-end token `</s>` is drawn.

**Sampling with a bigram model (the Shannon visualization method):**

1. Choose a bigram $(\texttt{<s>}, w)$ according to $P(w \mid \texttt{<s>})$.
2. Choose the next bigram $(w, x)$ according to $P(x \mid w)$.
3. Continue until `</s>` is chosen, then string the words together.

Example chain: `<s> I` → `I want` → `want to` → `to eat` → `eat Chinese` → `Chinese food` → `food </s>` gives **"I want to eat Chinese food"**.

**What samples reveal:** unigram samples are word salad. Bigram and trigram samples become increasingly fluent locally, but not globally coherent.

Neural LMs use refined sampling methods (temperature, top-k, top-p) that avoid the very unlikely tail of the distribution (see Chapter 10).

---

### CONCEPT-LM-12 · explanation · Linear Interpolation
*Chapter 03_Language Modeling (slides), p. 69-73*

**Student:** In linear interpolation, how do we choose the lambda weights? Why not just pick them on the training data?

In simple linear interpolation

$$\hat{P}(w_n \mid w_{n-2} w_{n-1}) = \lambda_1 P(w_n \mid w_{n-2} w_{n-1}) + \lambda_2 P(w_n \mid w_{n-1}) + \lambda_3 P(w_n), \qquad \sum_i \lambda_i = 1$$

the $\lambda$s decide how much we trust each N-gram order.

**Why not the training data:** on the training set, the trigram MLE is always the best fit; it reproduces exactly what was seen. Tuning there would push $\lambda_1 \to 1$, which is the overfit model we are trying to avoid. The weights must be chosen for **unseen** data.

**The procedure:**

1. **Fix the N-gram probabilities** using the training set.
2. On a separate **held-out** set, search for the $\lambda$s that maximize its log probability:

$$\log P(w_1 \dots w_n \mid M(\lambda_1 \dots \lambda_k)) = \sum_i \log P_{M(\lambda)}(w_i \mid w_{i-1} \dots)$$

**The EM algorithm** is a standard way to do this search:
- Initialize the $\lambda$s (for example equal, summing to 1).
- **E-step:** on the held-out data, compute how much each N-gram model is expected to contribute to each observed word.
- **M-step:** set each new $\lambda$ proportional to its share of those expected contributions, then normalize to sum to 1.
- Iterate until the $\lambda$s stop changing.

---

### CONCEPT-LM-13 · comparison · N-gram Order
*Chapter 03_Language Modeling (slides), p. 12-14, 40*

**Student:** Unigram vs bigram vs trigram models: what is the trade-off when choosing N?

| | Unigram | Bigram | Trigram |
|---|---|---|---|
| Approximation | $P(w_i)$ | $P(w_i \mid w_{i-1})$ | $P(w_i \mid w_{i-2} w_{i-1})$ |
| Context used | none | 1 previous word | 2 previous words |
| WSJ test perplexity | 962 | 170 | 109 |
| Samples look like | word salad | locally plausible pairs | short fluent phrases |

**More context = better predictions.** A unigram model ignores context entirely, so it predicts "the" just as readily after "for breakfast I ate my usual" as anywhere else. Each extra word of context lets the model specialize, and the WSJ perplexity drops from 962 to 170 to 109.

**More context = sparser counts.** The number of possible N-grams grows as $V^N$, so higher-order N-grams are seen far less often:
- many perfectly valid N-grams get zero counts;
- the estimates rest on few observations;
- the model starts to memorize its training text instead of generalizing.

**In practice:**
- Trigrams (or 4/5-grams with very large corpora) are common.
- The sparsity of higher orders is handled with **smoothing, backoff or interpolation**, which fall back on lower orders when the higher-order evidence is thin.
- No fixed N captures long-distance dependencies; that needs neural models.

---

### CONCEPT-LM-14 · comparison · Evaluating Language Models
*Chapter 03_Language Modeling (slides), p. 28-29*

**Student:** What is the difference between extrinsic and intrinsic evaluation of a language model? When would I use each?

**Extrinsic (in-vivo) evaluation** puts the LM inside a real application and measures the application.
1. Plug model A and model B into, for example, a speech recognizer or a machine translation system.
2. Run the task and score it (words transcribed correctly, translation quality, ...).
3. The better LM is the one that gives the better application score.

**Intrinsic (in-vitro) evaluation** measures the LM on its own, independent of any application. The standard metric is **perplexity** on a held-out test set.

| | Extrinsic | Intrinsic (perplexity) |
|---|---|---|
| What it measures | what we actually care about (task performance) | how well the model predicts words |
| Cost | expensive and slow (full system runs) | cheap and fast |
| Generality | tied to one task | one number, any task |
| Risk | — | lower perplexity does not always mean a better application |

**When to use each:**
- Use **perplexity** during development, to compare many variants quickly (N-gram order, smoothing, interpolation weights). It works for LLMs as well as N-grams.
- Use **extrinsic evaluation** to confirm that an improvement matters in the real task, because a perplexity gain does not necessarily carry over.

---

### CONCEPT-LM-15 · comparison · Backoff and Interpolation
*Chapter 03_Language Modeling (slides), p. 67-68*

**Student:** Backoff vs interpolation: how are they different, and which one works better?

Both address the same idea: **sometimes it helps to use less context**. When we have learned little about a long context, a shorter one is more reliable.

**Backoff** uses the N-gram hierarchy **one level at a time**:
- use the trigram if there is good evidence for it (a nonzero count);
- otherwise fall back ("back off") to the bigram;
- otherwise to the unigram.

Only one order contributes to each prediction.

**Interpolation** **always mixes** all orders, weighted:

$$\hat{P}(w_n \mid w_{n-2} w_{n-1}) = \lambda_1 P(w_n \mid w_{n-2} w_{n-1}) + \lambda_2 P(w_n \mid w_{n-1}) + \lambda_3 P(w_n), \qquad \sum_i \lambda_i = 1$$

Every prediction draws on trigram, bigram and unigram evidence together.

| | Backoff | Interpolation |
|---|---|---|
| Orders used per prediction | one (the highest with evidence) | all, weighted |
| Seen trigram with a tiny count | trusts it fully | tempers it with bigram/unigram |
| Parameters | the backoff rule | the $\lambda$s, tuned on held-out data |

**Which is better:** the slides state that **interpolation works better**. Backoff trusts a trigram completely as soon as it has a count, even a count of 1. Interpolation still blends in the more reliable lower-order estimates.

---

### CONCEPT-LM-16 · comparison · Linear Interpolation
*Chapter 03_Language Modeling (slides), p. 68*

**Student:** What is the difference between simple linear interpolation and interpolation with context-conditioned lambdas?

**Simple linear interpolation** uses **one fixed set** of weights for every context:

$$\hat{P}(w_n \mid w_{n-2} w_{n-1}) = \lambda_1 P(w_n \mid w_{n-2} w_{n-1}) + \lambda_2 P(w_n \mid w_{n-1}) + \lambda_3 P(w_n)$$

**Context-conditioned interpolation** lets the weights **depend on the context** $w_{n-2}^{n-1}$:

$$\hat{P}(w_n \mid w_{n-2} w_{n-1}) = \lambda_1(w_{n-2}^{n-1}) P(w_n \mid w_{n-2} w_{n-1}) + \lambda_2(w_{n-2}^{n-1}) P(w_n \mid w_{n-1}) + \lambda_3(w_{n-2}^{n-1}) P(w_n)$$

**Why condition on context?** How much the trigram deserves to be trusted varies from context to context:
- If the bigram context (for example *"want to"*) was seen hundreds of times, its trigram estimates are reliable, so $\lambda_1$ should be large.
- If the context was seen once or twice, the trigram estimate is noisy, so more weight should go to the bigram and unigram.

A single fixed $\lambda_1$ has to compromise between these cases; context-dependent $\lambda$s can do the right thing in each.

| | Simple | Context-conditioned |
|---|---|---|
| Number of weights | 3 in total | 3 per context (in practice, per bucket of contexts) |
| Flexibility | low | high |
| Data needed to tune | little | more held-out data |

In both cases the weights sum to 1 and are learned on a **held-out** set, for example with EM.

---

### CONCEPT-LM-17 · comparison · Perplexity
*Chapter 03_Language Modeling (slides), p. 35-37*

**Student:** If a better LM gives a higher probability to the test set, why don't we just compare test-set probabilities instead of using perplexity?

We could compare raw probabilities, and the intuition is the same: a better model is **less surprised** by the test set, so it gives it a higher probability. But raw probability has a practical problem.

**Raw probability depends on length.** Every word multiplies in another factor below 1, so a longer text always gets a smaller probability, regardless of model quality. Comparing $P(\text{test set})$ is only meaningful for the *same* text; we cannot compare results on texts of different lengths, and the numbers become astronomically small.

**Perplexity normalizes per word:**

$$PP(W) = P(w_1 \dots w_N)^{-\frac{1}{N}}$$

- The $N$-th root gives a **per-word** quantity, comparable across texts of different lengths.
- The inverse makes **lower = better**, with a readable scale (an effective branching factor) instead of something like $10^{-500}$.

| | Raw probability $P(W)$ | Perplexity $PP(W)$ |
|---|---|---|
| Better model | higher | lower |
| Range | $[0, 1]$, shrinks with length | $[1, \infty)$, per word |
| Compare across texts | no | yes |

The two never disagree on the same test set: minimizing perplexity is exactly maximizing the test-set probability.

---

### CONCEPT-LM-18 · explanation · Perplexity
*Chapter 03_Language Modeling (slides), p. 34*

**Student:** Why are unigram models so bad at the Shannon game of predicting the next word?

**The Shannon game:** given the start of a sentence, guess the next word. A good LM gives high probability to the word that actually comes next:

- "Once upon a ___" → *time* (0.9), *dream* (0.03), *midnight* (0.02), ...
- "For breakfast I ate my usual ___"

**A unigram model ignores the context entirely.** It predicts with $P(w_i)$, the overall frequency of each word, so its guess is identical after "Once upon a" and after "For breakfast I ate my usual". Its best guess is always the most frequent words, such as *the*, *of*, *and*, *a*, which are almost never the right continuation of "Once upon a".

**Consequences:**
- It gives low probability to the word that actually occurs, so its perplexity is high: **962** on WSJ, against **170** for a bigram model.
- Its samples are word salad, e.g. *"fifth, an, of, futures, the, an, incorporated, a, a, the, inflation ..."*.

**The fix** is to condition on context: even one previous word (a bigram) tells the model a lot. After "a", *time* becomes likely; after "upon a", even more so with a trigram. This is the whole point of N-gram models over plain word frequencies.

---

### CONCEPT-LM-19 · explanation · Sentence Boundary Tokens
*Chapter 03_Language Modeling (slides), p. 17, 21, 46*

**Student:** Why do N-gram models add <s> and </s> tokens around sentences?

**`<s>` (sentence start)** gives the first word a context. Without it, the first word of a sentence has no previous word, so a bigram model could not use $P(w_1 \mid w_0)$. With it, we can learn which words tend to *start* sentences:

- in the corpus `<s> I am Sam </s>`, `<s> Sam I am </s>`, `<s> I do not like green eggs and ham </s>`, we get $P(\text{I} \mid \texttt{<s>}) = 2/3$ and $P(\text{Sam} \mid \texttt{<s>}) = 1/3$;
- in the Berkeley Restaurant corpus, $P(\text{i} \mid \texttt{<s>}) = 0.25$, because users' requests often start with "I".

**`</s>` (sentence end)** lets the model learn **where sentences end** and makes the probabilities sum correctly over sentences of all lengths.

- It appears in the probability: $P(\texttt{<s>}\text{ I want english food }\texttt{</s>}) = P(\text{I} \mid \texttt{<s>}) \times P(\text{want} \mid \text{I}) \times \dots \times P(\texttt{</s>} \mid \text{food})$.
- When generating, sampling stops when `</s>` is drawn. Without it, the model would have no way to decide to end a sentence.

Without `</s>`, the model would only define a distribution over sentences of each fixed length separately, not one distribution over all sentences.

---

### CONCEPT-LM-20 · explanation · Markov Assumption
*Chapter 03_Language Modeling (slides), p. 48-51*

**Student:** Sentences sampled from 3-gram or 4-gram models look surprisingly fluent. Does that mean the model understands the text?

No. Fluent-looking samples mostly reflect **local** statistics, and sometimes plain memorization.

**Why samples get more fluent with N:** Shakespeare samples go from
- 1-gram: *"To him swallowed confess hear both. Which. Of save on trail..."*
- 2-gram: *"Why dost stand forth thy canopy, forsooth; he is this palpable hit..."*
- 3-gram: *"Fly, and will rid me these news of price..."*

Each word fits the 1–3 words before it, so short stretches read well.

**Why that is not understanding:**
- **No global coherence.** The window is only $N-1$ words; nothing ensures the sentence or paragraph makes sense overall, or that a subject agrees with a verb far away.
- **Memorization at high N.** In a small corpus, most long contexts occur once, so each has only one possible continuation. A 4-gram model trained on Shakespeare often just reproduces actual Shakespeare lines.
- **Style, not meaning.** A 3-gram model trained on WSJ produces finance-sounding text (*"ninety nine point six billion dollars..."*), and one trained on Jane Austen produces Austen-like text. The style of the training corpus comes through, not any understanding.

Sampling is therefore a useful window into what statistics a model has captured, but fluency is not comprehension.

---

### CONCEPT-NB-01 · explanation · Text classification
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 8, 10*

**Student:** What is text classification, formally, and what are typical examples?

**Definition.**
- **Input:** a document $d$ and a fixed set of classes $C = \{c_1, c_2, \dots, c_J\}$.
- **Output:** a predicted class $c \in C$.

**Typical tasks:**
- assigning subject categories, topics or genres (e.g. MeSH headings for medical articles),
- spam detection,
- authorship identification (who wrote this?),
- age or gender identification of the author,
- language identification,
- sentiment analysis (positive or negative review?).

**Supervised version:** we also have a training set of $m$ hand-labelled documents $(d_1, c_1), \dots, (d_m, c_m)$, and the output is a **learned classifier** $\gamma: d \to c$.

Many classifiers can play the role of $\gamma$: Naive Bayes, logistic regression, support vector machines, k-nearest neighbours, neural networks. This chapter uses **Naive Bayes** because it is simple and a strong baseline. Chapter 5 introduces logistic regression.

---

### CONCEPT-NB-02 · explanation · Classification below document level
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 9*

**Student:** Is classification only about whole documents? The slides mention classification below the document level.

No. Many NLP problems are classification problems on **smaller units** than a document. The classes are different, but the setup (input, fixed set of classes, predicted label) is the same:

- **Period disambiguation:** is this period an end-of-sentence marker or part of a word like *Dr.* or *4.3*? Two classes.
- **Word tokenisation:** should this character be a word boundary or not?
- **Sentence tokenisation or sentence type:** where does a sentence end, and is it a question, statement or command?
- **Part-of-speech tagging:** for each word, which of the tags (noun, verb, adjective...) applies? This is classification of every token in context.

So the techniques of this chapter (features, a classifier, evaluation with precision and recall) apply far beyond spam and sentiment. Sentence segmentation in Chapter 2, for example, was described as "use rules or ML to classify a period": that is exactly this kind of classifier.

---

### CONCEPT-NB-03 · comparison · Hand-coded rules vs supervised learning
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 11-13*

**Student:** For a spam filter, how do hand-coded rules compare with a supervised machine learning classifier?

**Hand-coded rules** combine words or other features in if-then logic. Example spam rule:

> black-listed address OR ("dollars" AND "have been selected") OR "Without any cost" OR "Dear Winner"

- **Pro:** accuracy can be high if an expert refines the rules carefully. Transparent.
- **Con:** building and **maintaining** the rules is expensive. Spammers change wording, and each new trick needs a new rule.

**Supervised machine learning** learns the classifier from examples.

- **Input:** document $d$, classes $C$, and $m$ hand-labelled documents $(d_i, c_i)$.
- **Output:** a learned classifier $\gamma: d \to c$.
- Any classifier type can be used: Naive Bayes, logistic regression, SVMs, k-NN.
- **Pro:** adapts by retraining on new labelled data; weighs thousands of features automatically.
- **Con:** needs labelled data, and the result is less transparent.

In practice the two are combined. SpamAssassin, for instance, uses hand-designed features (regexes, "subject is all capitals") and lets a learned model weigh them.

---

### CONCEPT-NB-04 · explanation · Bag-of-words representation
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 15-17*

**Student:** What is the bag-of-words representation, and what information does it throw away?

A **bag of words** represents a document only by **which words occur and how often**, ignoring their order.

From a review like "I love this movie! It's sweet, but with satirical humor... I would recommend it to just about anyone. I've seen it several times...", we keep only counts:

| word | count |
|---|---|
| it | 6 |
| I | 5 |
| the | 4 |
| to | 3 |
| and | 3 |
| seen | 2 |
| sweet, whimsical, recommend, happy... | 1 |

The classifier $\gamma$ then maps this table of counts to a class.

**What is lost:**
- **Word order and syntax:** "the dog bit the man" and "the man bit the dog" are identical.
- **Negation scope:** in "not good", *good* still counts as a positive word unless handled specially.
- **Multiword expressions:** *New York* becomes *New* + *York*.

**Why it still works:** for many tasks, such as topic and sentiment, **which words appear** carries most of the signal. *Whimsical*, *recommend* and *great* say a lot about a review regardless of position. Naive Bayes is built on this representation.

---

### CONCEPT-NB-05 · explanation · Bayes' rule for classification
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 18-19*

**Student:** How do we get from P(c|d) to the Naive Bayes decision rule? Why can we drop P(d)?

We want the **most likely class given the document**, the *maximum a posteriori* (MAP) class:

$$c_{MAP} = \operatorname{argmax}_{c \in C} P(c \mid d)$$

$P(c \mid d)$ is hard to estimate directly, so we apply **Bayes' rule**:

$$P(c \mid d) = \frac{P(d \mid c)\, P(c)}{P(d)}$$

which gives

$$c_{MAP} = \operatorname{argmax}_{c \in C} \frac{P(d \mid c)\, P(c)}{P(d)} = \operatorname{argmax}_{c \in C} P(d \mid c)\, P(c)$$

**Why $P(d)$ can be dropped:** we compare classes for the **same** document. $P(d)$ is identical for every class, so dividing by it rescales all scores by the same factor and cannot change which class has the highest score. We no longer get a true probability, but the argmax is unchanged.

The remaining terms are easier to estimate from counts: $P(c)$ from how often each class occurs, and $P(d \mid c)$, once simplified by the Naive Bayes assumptions, from word frequencies within each class.

---

### CONCEPT-NB-06 · comparison · Likelihood vs prior
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 20, 22*

**Student:** In the Naive Bayes rule argmax P(d|c) P(c), what is the difference between the likelihood and the prior?

**Prior $P(c)$:** how likely the class is **before looking at the document**.
- Estimated as the relative frequency of the class among training documents: $\hat{P}(c_j) = N_{c_j} / N_{total}$.
- Example: if 3 of 5 training reviews are negative, $P(-) = 3/5$.
- It answers: "how often does this class occur?"

**Likelihood $P(d \mid c)$:** how probable **this particular document** is if it came from class $c$.
- The document is represented by features: $P(x_1, x_2, \dots, x_n \mid c)$.
- Example: how likely are the words *predictable*, *no*, *fun* in a negative review?
- It answers: "how well does the document's content fit the class?"

**How they combine:** the decision multiplies them. A class can win thanks to a strong prior (it is very common) or a strong likelihood (the words fit it well).

**Why the likelihood needs simplifying:** estimated directly, $P(x_1, \dots, x_n \mid c)$ needs $O(|X|^n \cdot |C|)$ parameters, one for every possible combination of features. That would need an impossibly large training set, hence the Naive Bayes independence assumptions.

---

### CONCEPT-NB-07 · explanation · Naive Bayes as a generative model
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 21*

**Student:** Why is Naive Bayes called a generative model?

Because its equation can be read as a **story of how a document is generated**:

1. **First a class is sampled** from the prior $P(c)$. For example: "this review will be positive".
2. **Then the words are generated** by sampling from $P(d \mid c)$, i.e. under the Naive Bayes assumptions, each word independently from $P(w \mid c)$.

We could actually run this process and produce artificial documents, or at least their word counts. They would be word salad, since order is ignored, but with the right class-specific vocabulary.

To classify, we **invert the story** with Bayes' rule: given the words we see, which class most probably generated them?

$$c_{NB} = \operatorname{argmax}_c P(c) \prod_i P(w_i \mid c)$$

**Contrast:** a **discriminative** model, such as logistic regression in Chapter 5, models $P(c \mid d)$ directly. It learns which features *separate* the classes, without modelling how documents are produced.

---

### CONCEPT-NB-08 · comparison · Bag-of-words assumption vs conditional independence
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 22-23*

**Student:** Multinomial Naive Bayes makes two independence assumptions. What is each one, and how are they different?

Both simplify the likelihood $P(x_1, \dots, x_n \mid c)$, which is impossible to estimate directly. They make different simplifications.

**1. Bag-of-words assumption: position doesn't matter.**
- A word has the same probability wherever it appears in the document.
- So we need only one distribution $P(w \mid c)$ per class, not one per position.
- This is about **order**: "great, not boring" and "boring, not great" look the same.

**2. Conditional independence: features are independent given the class.**

$$P(x_1, \dots, x_n \mid c) = P(x_1 \mid c) \cdot P(x_2 \mid c) \cdots P(x_n \mid c)$$

- Knowing that the review contains *great* tells us nothing more about whether it contains *amazing*, once we know it is positive.
- This is about **co-occurrence**. In reality the assumption is false: words strongly influence each other. That is why the model is called "naive".

**Together** they give

$$c_{NB} = \operatorname{argmax}_{c_j} P(c_j) \prod_{i \in positions} P(w_i \mid c_j)$$

with only $|V| \cdot |C|$ word parameters plus the priors.

---

### CONCEPT-NB-09 · explanation · Naive Bayes in log space
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 26-27*

**Student:** Why do we compute Naive Bayes in log space, and why does that make it a linear classifier?

**The problem:** the score multiplies many small probabilities, like $.0006 \times .0007 \times .0009 \times .01 \times .5 \times .000008 \dots$ With hundreds of words, the product becomes too small to represent and **underflows** to 0.

**The fix:** use $\log(ab) = \log a + \log b$ and **sum log probabilities** instead:

$$c_{NB} = \operatorname{argmax}_{c_j \in C} \left[ \log P(c_j) + \sum_{i \in positions} \log P(x_i \mid c_j) \right]$$

**It doesn't change the decision:** log is monotonically increasing, so the class with the highest probability also has the highest log probability.

**Why it is linear:** for each class, the score is a constant (the log prior) plus a **sum of weights**, one per word token. If $f_w$ is the count of word $w$ in the document, the score is

$$\log P(c) + \sum_w f_w \log P(w \mid c)$$

which is a **linear function of the feature counts**. Naive Bayes picks the class with the largest of these linear scores, so it is a **linear classifier**, like logistic regression in Chapter 5. The two differ in how the weights are learned.

---

### CONCEPT-NB-10 · explanation · Training Naive Bayes with maximum likelihood
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 29-30, 33*

**Student:** How do we estimate the parameters of a multinomial Naive Bayes classifier from training data?

With **maximum likelihood estimates**, i.e. relative frequencies in the training data.

**Prior:** the fraction of training documents in each class:

$$\hat{P}(c_j) = \frac{N_{c_j}}{N_{total}}$$

**Likelihood of each word given the class:**

$$\hat{P}(w_i \mid c_j) = \frac{count(w_i, c_j)}{\sum_{w \in V} count(w, c_j)}$$

This is the fraction of all word tokens in class $c_j$'s documents that are $w_i$.

**The "mega-document" trick:** concatenate all training documents of class $c_j$ into one big text, $Text_j$. Then $\hat{P}(w_i \mid c_j)$ is just the frequency of $w_i$ in that mega-document.

**The vocabulary $V$** is the union of all word types across all classes, so every class has a probability for every word, even words it never contained.

**Algorithm:** extract $V$; for each class, compute the prior and build $Text_j$; for each word $w_k$, count its occurrences $n_k$ in $Text_j$. In practice the counts are smoothed, $\frac{n_k + \alpha}{n + \alpha |V|}$, because the raw MLE gives zeros.

---

### CONCEPT-NB-11 · explanation · Zero probabilities and Laplace smoothing in Naive Bayes
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 31-32*

**Student:** Why does Naive Bayes need add-one smoothing? What goes wrong with plain maximum likelihood?

**The problem:** suppose no positive training document contains *fantastic*. Then

$$\hat{P}(\text{fantastic} \mid +) = \frac{0}{\sum_w count(w, +)} = 0$$

Because Naive Bayes **multiplies** the word probabilities, a single zero makes the whole product 0. A test review full of positive words would get probability 0 for the positive class just because it contains *fantastic*. **Zero probabilities cannot be conditioned away, no matter the other evidence.** In log space it is even worse: $\log 0 = -\infty$.

**Laplace (add-one) smoothing:** add 1 to every count:

$$\hat{P}(w_i \mid c) = \frac{count(w_i, c) + 1}{\sum_{w \in V} (count(w, c) + 1)} = \frac{count(w_i, c) + 1}{\left(\sum_{w \in V} count(w, c)\right) + |V|}$$

- Every word in the vocabulary now has a small non-zero probability in every class.
- The denominator grows by $|V|$, since we added 1 for each of the $|V|$ word types, so the probabilities still sum to 1.

Add-one smoothing works poorly for language models (Chapter 3), but it is fine and commonly used for Naive Bayes text classification.

---

### CONCEPT-NB-12 · comparison · Add-one vs add-alpha smoothing
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 33*

**Student:** The Naive Bayes learning algorithm has an alpha in the smoothing formula. How is add-alpha different from add-one?

The general smoothed estimate is

$$P(w_k \mid c_j) = \frac{n_k + \alpha}{n + \alpha |V|}$$

where $n_k$ is the count of $w_k$ in class $c_j$'s mega-document and $n$ is that document's total number of tokens.

**Add-one (Laplace):** $\alpha = 1$.
- Simple and standard.
- Can move too much probability mass to unseen words when the vocabulary is large compared with the class's data.

**Add-$\alpha$:** any $\alpha > 0$, often less than 1 (e.g. 0.1 or 0.5).
- Smaller $\alpha$ stays closer to the observed frequencies; larger $\alpha$ pulls every word towards uniform.
- **$\alpha$ is a hyperparameter**: it is not learned from the training counts, but **tuned on a development set**, picking the value that gives the best dev accuracy or F1.

Both keep every probability above zero and both distributions sum to 1 (the denominator adds $\alpha$ for each of the $|V|$ words). The difference is only how strongly the counts are flattened.

---

### CONCEPT-NB-13 · explanation · Unknown words in Naive Bayes
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 34*

**Student:** How does Naive Bayes deal with words in a test document that were never seen in training?

It **ignores them**:

- remove them from the test document,
- pretend they weren't there,
- include no probability for them at all, in any class.

**Why this is safe:** an unknown word would contribute the same (or no) information to every class. Leaving it out changes all class scores equally, so the comparison between classes is unaffected.

**Why not build an "unknown word" model**, giving `<UNK>` a probability in each class? Because it **doesn't help**: knowing which class tends to contain more unknown words is generally not useful for deciding the class.

**Don't confuse this with smoothing.** Smoothing handles words that **are** in the vocabulary $V$ (seen in some class) but have a zero count **in a particular class**: *fantastic* seen in negative reviews only. Unknown words are those **not in $V$ at all**.

In the worked sentiment example, *with* in "predictable with no fun" never occurs in training, so it is simply dropped.

---

### CONCEPT-NB-14 · explanation · Stop words
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 35*

**Student:** Should we remove stop words before training a Naive Bayes classifier?

**What stop words are:** very frequent words like *the* and *a*. A stop list is typically built by sorting the vocabulary by frequency in the training set and taking the top 10 or 50 words. They are then removed from both training and test documents, as if they had never been there.

**The idea:** these words appear in every class, so they seem to carry no information and only add noise.

**In practice, removing them usually doesn't help.** So most Naive Bayes systems **use all the words** and no stop list.

Reasons:
- Naive Bayes is already **robust to irrelevant features**. A word with similar probability in every class contributes almost the same amount to each class score, so it barely affects the decision.
- Some "stop words" do carry signal. *Not*, *no* and *but* matter for sentiment; pronouns like *I* or *we* help authorship and gender identification.

Stop-word removal remains common in other settings, such as information retrieval indexes, mainly to save space.

---

### CONCEPT-NB-15 · explanation · Worked Naive Bayes sentiment example
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 37-38*

**Student:** Can you walk me through the worked Naive Bayes sentiment example with 'predictable with no fun'?

**Training set:** 3 negative reviews (*just plain boring*; *entirely predictable and lacks energy*; *no surprises and very few laughs*), 2 positive (*very powerful*; *the most fun film of the summer*). **Test:** *predictable with no fun*.

**1. Priors:** $P(-) = 3/5$, $P(+) = 2/5$.

**2. Drop unknown words:** *with* isn't in the training vocabulary.

**3. Likelihoods with add-one smoothing.** The negative class has 14 tokens, the positive class 9, and $|V| = 20$:

| word | $P(w \mid -)$ | $P(w \mid +)$ |
|---|---|---|
| predictable | $(1+1)/(14+20)$ | $(0+1)/(9+20)$ |
| no | $(1+1)/34$ | $(0+1)/29$ |
| fun | $(0+1)/34$ | $(1+1)/29$ |

**4. Score:**

$$P(-)P(S \mid -) = \frac{3}{5} \times \frac{2 \times 2 \times 1}{34^3} = 6.1 \times 10^{-5}$$

$$P(+)P(S \mid +) = \frac{2}{5} \times \frac{1 \times 1 \times 2}{29^3} = 3.2 \times 10^{-5}$$

**Prediction: negative.** Two of the three words point to negative, and the prior also favours negative.

---

### CONCEPT-NB-16 · comparison · Multinomial vs binary Naive Bayes
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 39-41*

**Student:** What is binary Naive Bayes and how does it differ from standard multinomial Naive Bayes?

**Multinomial NB** uses word **frequencies**: if *great* occurs 5 times in a document, it contributes 5 times.

**Binary (multinomial) NB** **clips the counts at 1** within each document: it records whether a word **occurs**, not how often.

**Why:** for tasks like sentiment analysis, **occurrence matters more than frequency**. That *fantastic* appears tells us a lot; that it appears 5 times doesn't tell us much more. Repetitions can also let one word dominate a document's score.

**Algorithm differences** (everything else is the same):
- **Training:** for each document, **remove duplicate words** (keep one instance of each type) **before** concatenating the documents into the class mega-document.
- **Testing:** remove duplicate words from the test document, then apply the usual rule $c_{NB} = \operatorname{argmax}_{c_j} P(c_j) \prod_i P(w_i \mid c_j)$.

| | Multinomial NB | Binary NB |
|---|---|---|
| Count of a word in one document | its frequency | 0 or 1 |
| Count in the class mega-document | total occurrences | number of documents containing it |
| Typical use | topic classification | sentiment analysis |

---

### CONCEPT-NB-17 · explanation · Binarisation is within-document
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 42*

**Student:** In binary Naive Bayes, why can a word's count still be 2 after binarisation?

Because binarisation happens **inside each document**, before documents are combined.

The slides' four documents:
- − *it was pathetic the worst part was the boxing scenes*
- − *no plot twists or great scenes*
- \+ *and satire and great plot twists*
- \+ *great scenes great film*

After removing duplicates **within each document**:
- *was* and *the* appear once in document 1, not twice.
- *and* appears once in document 3.
- *great* appears once in document 4.

Class counts before and after:

| word | NB + | NB − | Binary + | Binary − |
|---|---|---|---|---|
| great | 3 | 1 | **2** | 1 |
| and | 2 | 0 | 1 | 0 |
| scenes | 1 | 2 | 1 | **2** |
| the | 0 | 2 | 0 | 1 |

*great* still has a binary count of **2** in the positive class because it occurs in **two different positive documents**. Likewise *scenes* occurs in two negative documents.

So the binary count of a word in a class is **the number of that class's documents that contain it**, not 0 or 1.

---

### CONCEPT-NB-18 · explanation · Handling negation in sentiment
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 43-44*

**Student:** How can a bag-of-words sentiment classifier deal with negation like 'didn't like'?

**The problem:** negation changes polarity, but a bag of words just sees *like*.
- "I really like this movie" vs "I really **don't** like this movie": positive becomes negative.
- It also works the other way: "**Don't** dismiss this film", "**Doesn't** let us get bored" are rather positive.

**Simple baseline:** add the prefix `NOT_` to every word after a negation token (*n't*, *not*, *no*, *never*) **until the next punctuation mark**:

```
didn't like this movie , but I
didn't NOT_like NOT_this NOT_movie , but I
```

**Why it works:** the new tokens are ordinary features for Naive Bayes.
- `NOT_like` and `NOT_recommend` occur more in negative reviews and become **negative cues**.
- `NOT_bored` and `NOT_dismiss` acquire **positive associations**.

The comma stops the scope, so *but I* is unaffected.

This simple trick works quite well in practice. The exact scope of a negation is better found with **syntactic parsing**, but that is much more work.

---

### CONCEPT-NB-19 · comparison · Lexicon features vs all-word features
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 45, 48*

**Student:** When should a sentiment classifier use lexicon features instead of individual word features?

**All-word features (standard NB):** every vocabulary word is a separate feature with its own $P(w \mid c)$.
- **Pro:** captures fine-grained, domain-specific cues. Usually the most accurate option when there is enough labelled data.
- **Con:** many parameters. With little data, most words are rare and their estimates are poor.

**Lexicon features:** use a **sentiment lexicon** (pre-built word lists annotated as positive or negative, such as MPQA or the General Inquirer) and add features like
- "this word occurs in the positive lexicon",
- "this word occurs in the negative lexicon".

Now every positive word (*good*, *great*, *beautiful*, *wonderful*) increments the **same** feature.

| | All words | Lexicon (1-2 features) |
|---|---|---|
| Parameters | $|V|$ per class | a handful |
| Needs | plenty of representative labelled data | a good lexicon |
| Best when | data is plentiful | data is **sparse or unrepresentative** of the test set |

Using only 1-2 features isn't as good as using all the words. But when training data is scarce, these **dense** features pool evidence across many rare words, and that can improve performance.

---

### CONCEPT-NB-20 · explanation · Naive Bayes for spam filtering
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 49*

**Student:** How is Naive Bayes used for spam filtering, and what kind of features does SpamAssassin use?

Features in Naive Bayes can express **any property** of the input, not just individual words. Spam filtering uses this freedom.

Instead of (or in addition to) all individual words, a common solution is to **predefine likely sets of words or phrases** as features, combined with **non-linguistic features**.

SpamAssassin examples:
- mentions millions of dollars, detected with a regular expression for amounts like NN,NNN,NNN.NN,
- the From: address starts with many numbers,
- the subject line is all capitals,
- the HTML has a low ratio of text to image area (not linguistic at all),
- phrases like "One hundred percent guaranteed",
- claims that you can be removed from the mailing list.

Each feature fires or not, and Naive Bayes learns from labelled spam and non-spam emails how strongly each one indicates spam.

This combines the two approaches from the start of the chapter: **expert knowledge in the features**, and **machine learning to weigh them**.

---

### CONCEPT-NB-21 · explanation · Naive Bayes and language modelling
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 53-55*

**Student:** The slides say each Naive Bayes class is a unigram language model. What does that mean?

If Naive Bayes uses **only word features** and **all the words** of the text, then each class $c$ defines a probability for every word, $P(w \mid c)$, and a sentence probability

$$P(s \mid c) = \prod_{i \in positions} P(w_i \mid c)$$

That is exactly a **unigram language model**, one per class.

The slides' example, $s$ = *I love this fun film*:

| | I | love | this | fun | film |
|---|---|---|---|---|---|
| pos | 0.1 | 0.1 | 0.01 | 0.05 | 0.1 |
| neg | 0.2 | 0.001 | 0.01 | 0.005 | 0.1 |

- $P(s \mid pos) = 0.1 \times 0.1 \times 0.01 \times 0.05 \times 0.1 = 5 \times 10^{-7}$
- $P(s \mid neg) = 0.2 \times 0.001 \times 0.01 \times 0.005 \times 0.1 = 1 \times 10^{-9}$

So the positive LM assigns the sentence a higher probability.

**Caveat:** this is only the **likelihood**. Naive Bayes also multiplies in the prior $P(c)$, which could change the decision if one class is much more frequent. Classification is then "which class's language model better explains this text?".

---

### CONCEPT-NB-22 · explanation · Strengths of Naive Bayes
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 51*

**Student:** If the independence assumption is wrong, why is Naive Bayes still used? What are its strengths?

The slides' summary: **Naive Bayes is not so naive.**

- **Very fast, with low storage requirements.** Training is one pass of counting; prediction is a sum of log probabilities.
- **Works well with very small amounts of training data.** Few parameters, and each one is a simple relative frequency.
- **Robust to irrelevant features.** A word with similar probability in every class adds nearly the same amount to each score, so it barely affects the decision.
- **Very good in domains with many equally important features**, such as text, where evidence is spread over many words.
- **Optimal if the independence assumptions hold.**

**Why it works despite the false assumption:** for classification we only need the **correct class to get the highest score**, not accurate probabilities. Errors from ignoring word correlations often affect all classes similarly.

**Its place:** a **good, dependable baseline** for text classification. Classifiers such as logistic regression (Chapter 5) usually give better accuracy, especially with correlated features and more data.

---

### CONCEPT-NB-23 · explanation · Confusion matrix
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 57-58*

**Student:** What is a confusion matrix and how are precision, recall and accuracy read from it?

To evaluate a binary classifier we need, for each item, **what the system said** and **what it should have said** (the human **gold label**). The confusion matrix crosses the two:

| | gold positive | gold negative |
|---|---|---|
| **system positive** | true positive (tp) | false positive (fp) |
| **system negative** | false negative (fn) | true negative (tn) |

From it:

- **Precision** $= \frac{tp}{tp + fp}$: of the items the system labelled positive, the share that really are positive. Read **along the system-positive row**.
- **Recall** $= \frac{tp}{tp + fn}$: of the truly positive items, the share the system found. Read **down the gold-positive column**.
- **Accuracy** $= \frac{tp + tn}{tp + fp + tn + fn}$: the share of all items labelled correctly.

Example: "Is this email spam?" A false positive is a real email sent to the spam folder; a false negative is spam that reaches the inbox.

For more than two classes the matrix becomes $k \times k$, and precision and recall are computed per class.

---

### CONCEPT-NB-24 · comparison · Accuracy vs precision and recall
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 59-62*

**Student:** Why don't we just use accuracy to evaluate classifiers? What's wrong with it?

**Accuracy fails with imbalanced classes.**

The slides' example: among 1,000,000 social media posts, **100** are about Delicious Pie Company and 999,900 are not. Take a useless classifier that says **"not about pie" for every post**:

- 999,900 true negatives, 100 false negatives, 0 true positives.
- **Accuracy** $= 999{,}900 / 1{,}000{,}000 = 99.99\%$.

It looks excellent, yet it **never finds a single pie post**, which was the whole goal.

**Precision and recall are not fooled:**
- **Recall** $= \frac{tp}{tp + fn} = \frac{0}{0 + 100} = 0$.
- **Precision** $= \frac{tp}{tp + fp} = \frac{0}{0}$: undefined, since it never says "yes".

| | Accuracy | Precision and recall |
|---|---|---|
| Counts true negatives | yes, and they dominate | no |
| Focus | all items | **true positives**: the things we're looking for |

Precision is the percentage of selected items that are correct; recall is the percentage of correct items that are selected. That is why they, and F1, are standard for tasks where the interesting class is rare.

---

### CONCEPT-NB-25 · explanation · F1 measure
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 63*

**Student:** What is the F1 measure and why is it the harmonic mean instead of the ordinary average?

**F1** combines precision $P$ and recall $R$ into one number:

$$F_1 = \frac{2PR}{P + R}$$

This is the **harmonic mean** of $P$ and $R$.

**Why not the arithmetic mean?** The harmonic mean is **pulled towards the lower value**, so a system cannot score well by maximising one measure and neglecting the other.

Example: a classifier that labels **everything** positive has $R = 1.0$, and suppose $P = 0.02$.
- Arithmetic mean: $(1.0 + 0.02)/2 = 0.51$, which looks decent.
- F1: $\frac{2 \times 1.0 \times 0.02}{1.0 + 0.02} \approx 0.039$, which correctly says it is bad.

F1 is high only when **both** precision and recall are high. When they are equal, F1 equals them: $P = R = 0.8$ gives $F_1 = 0.8$.

The "1" means precision and recall are weighted equally. The general $F_\beta$ weights recall $\beta$ times as much as precision.

---

### CONCEPT-NB-26 · explanation · Precision and recall with more than two classes
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 64*

**Student:** How do we compute precision and recall when there are more than two classes?

We compute them **per class**, from a $k \times k$ confusion matrix (rows: system output, columns: gold labels).

The slides' 3-way email task:

| system \ gold | urgent | normal | spam |
|---|---|---|---|
| **urgent** | 8 | 10 | 1 |
| **normal** | 5 | 60 | 50 |
| **spam** | 3 | 30 | 200 |

**Precision of a class:** the diagonal cell divided by its **row** total (everything the system put in that class).
- $P_{urgent} = 8/(8+10+1) = 0.42$
- $P_{normal} = 60/(5+60+50) = 0.52$
- $P_{spam} = 200/(3+30+200) = 0.86$

**Recall of a class:** the diagonal cell divided by its **column** total (everything that truly belongs to that class).
- $R_{urgent} = 8/(8+5+3) = 0.50$
- $R_{normal} = 60/(10+60+30) = 0.60$
- $R_{spam} = 200/(1+50+200) = 0.80$

Off-diagonal cells show *which* classes get confused, e.g. 50 spam emails labelled normal. The per-class values are then combined by **micro** or **macro** averaging.

---

### CONCEPT-NB-27 · comparison · Microaveraging vs macroaveraging
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 65-66*

**Student:** What is the difference between microaveraging and macroaveraging precision?

Both combine per-class results into one number, in different ways.

**Macroaveraging:** compute the metric **for each class**, then take the **plain average**.
- Slides: $P_{urgent} = .42$, $P_{normal} = .52$, $P_{spam} = .86$.
- Macro precision $= (.42 + .52 + .86)/3 = .60$.

**Microaveraging:** **pool the counts** of all classes into one binary confusion matrix, then compute the metric once.
- Pooled: $tp = 8 + 60 + 200 = 268$ and $fp = 11 + 55 + 33 = 99$.
- Micro precision $= 268 / (268 + 99) = .73$.

| | Micro | Macro |
|---|---|---|
| Each class weighted by | its size (number of items) | equally |
| Dominated by | the most frequent class (here spam) | no class |
| Use when | overall item-level performance matters | **performance on every class matters equally** |

Here micro (.73) is higher than macro (.60) because the large spam class has the best precision. Macroaveraging reveals that the small urgent class does much worse.

---

### CONCEPT-NB-28 · explanation · Representational harms in classification
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 68-69*

**Student:** What are representational harms in text classification? Is there a concrete example?

Classifiers, like any NLP system and whatever the algorithm, can cause harm. **Representational harms** are caused by a system that **demeans a social group**, for example by perpetuating negative stereotypes about it.

**Example: Kiritchenko and Mohammad (2018).**
- They tested **200 sentiment analysis systems** on pairs of sentences that were **identical except for a name**, either a common African American name or a common European American name: "I talked to **Shaniqua** yesterday" vs "I talked to **Stephanie** yesterday".
- **Result:** systems assigned **lower sentiment and more negative emotion** to sentences with African American names.

The sentences say nothing positive or negative about anyone. The difference comes entirely from **associations the systems learned from their training data**.

**Downstream harm:**
- it perpetuates stereotypes about African Americans,
- African Americans are treated differently by tools that use sentiment analysis, which is widely used in marketing research, mental health studies and more.

This is why systems should be evaluated not only for accuracy but also on **controlled tests** like these name-swap pairs.

---

### CONCEPT-NB-29 · explanation · Causes of harm in classification
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 72*

**Student:** Where do harms in text classifiers come from, and can they be fixed?

**Causes:**
- **The data:** NLP systems learn, and often **amplify**, biases present in their training data. If a group is described negatively more often in the corpus, the model learns that association.
- **The labels:** annotators bring their own judgements. Dialect may be labelled "toxic" more often, for example.
- **The algorithm:** what the model is trained to optimise. Maximising overall accuracy can sacrifice performance on small groups.

**Prevalence:** these are not Naive Bayes problems. The same issues occur **throughout NLP, including large language models**.

**Solutions:** there are **no general mitigations**. But:
- harm mitigation is an active research area,
- there are **standard benchmarks and tools** to *measure* some harms (e.g. name-swap tests, disaggregated accuracy per dialect or group),
- documenting data (datasheets, Chapter 2) helps identify where problems may come from.

The practical lesson: evaluate classifiers not only on aggregate accuracy, but also **per group and per variety of language**, before deploying them.

---

### CONCEPT-LR-01 · comparison · Generative vs discriminative classifiers
*Chapter 05_Logistic Regression (slides), p. 4-8*

**Student:** What's the difference between a generative classifier like Naive Bayes and a discriminative one like logistic regression?

The slides use the example of telling **cat images from dog images**.

**Generative classifier (Naive Bayes):**
- Builds a **model of what each class looks like**: a cat model that knows about whiskers, ears, eyes, and assigns any image a probability ("how cat-y is this?"). Then a separate dog model.
- To classify, **run both models** and see which one fits the new image better.
- Formally: $\hat{c} = \operatorname{argmax}_c P(d \mid c)\, P(c)$, likelihood times prior.

**Discriminative classifier (logistic regression):**
- Doesn't model what cats or dogs look like. It **just tries to distinguish them**.
- If all dog images happen to have collars, it may learn "collar means dog" and ignore everything else.
- Formally: $\hat{c} = \operatorname{argmax}_c P(c \mid d)$, computed directly.

| | Generative | Discriminative |
|---|---|---|
| Models | how the data is produced | the boundary between classes |
| Correlated features | double-counts them (independence assumption) | handles them: weights adjust |
| Small data | often better | needs more data |

Logistic regression is a baseline tool for classification and the **foundation of neural networks**.

---

### CONCEPT-LR-02 · explanation · Components of a probabilistic classifier
*Chapter 05_Logistic Regression (slides), p. 9-10*

**Student:** What are the components of a probabilistic machine learning classifier like logistic regression?

Given $m$ training pairs $(x^{(i)}, y^{(i)})$, there are **four components**:

1. **A feature representation of the input.** Each observation $x^{(i)}$ becomes a vector of features $[x_1, x_2, \dots, x_n]$ (feature $i$ of input $j$ is $x_i^{(j)}$, sometimes written $f_i(x)$).
2. **A classification function** that computes $\hat{y}$, the estimated class, via $p(y \mid x)$. Logistic regression uses the **sigmoid** (two classes) or the **softmax** (several classes).
3. **An objective function for learning**: the **cross-entropy loss**, which measures how far predictions are from the true labels.
4. **An algorithm for optimising the objective**: **stochastic gradient descent**.

**Two phases:**
- **Training:** learn the weights $w$ and bias $b$ with SGD and cross-entropy loss.
- **Test:** given a new $x$, compute $p(y \mid x)$ with the learned $w$ and $b$, and return the label ($y = 1$ or $y = 0$) with higher probability.

The same four components describe neural networks (Chapter 7): only the classification function becomes more complex.

---

### CONCEPT-LR-03 · explanation · Feature weights in logistic regression
*Chapter 05_Logistic Regression (slides), p. 16-18*

**Student:** In logistic regression, what does a feature weight mean, and how is the score z computed?

Each feature $x_i$ has a **weight $w_i$** that says **how important the feature is, and in which direction**:

- $x_i$ = "review contains *awesome*": $w_i = +10$, strong evidence for positive.
- $x_j$ = "review contains *abysmal*": $w_j = -10$, strong evidence for negative.
- $x_k$ = "review contains *mediocre*": $w_k = -2$, weak evidence for negative.

The sign gives the direction, the magnitude gives the strength. Weights are sometimes written $\theta = [\theta_1, \dots, \theta_n]$.

**The score** is a weighted sum of the features plus a **bias** $b$ (intercept):

$$z = \left(\sum_{i=1}^{n} w_i x_i\right) + b = \mathbf{w} \cdot \mathbf{x} + b$$

High $z$ means evidence for class 1, low $z$ means evidence for class 0.

**Problem:** $z$ is not a probability. It can be any real number, from $-\infty$ to $+\infty$. To get a probability between 0 and 1, logistic regression passes $z$ through the **sigmoid** function.

---

### CONCEPT-LR-04 · explanation · The sigmoid function
*Chapter 05_Logistic Regression (slides), p. 18-19*

**Student:** Why does logistic regression use the sigmoid function, and what are its properties?

The score $z = \mathbf{w} \cdot \mathbf{x} + b$ is an arbitrary real number. We need a function that maps it into $[0, 1]$ so it can be a **probability**. The **sigmoid** (or **logistic**) function does this:

$$\sigma(z) = \frac{1}{1 + e^{-z}} = \frac{1}{1 + \exp(-z)}$$

**Properties:**
- Output is always strictly **between 0 and 1**.
- $\sigma(0) = 0.5$: no evidence either way.
- Large positive $z$ gives values close to 1; large negative $z$ gives values close to 0.
- **S-shaped**: nearly linear around 0, then it squashes outliers towards 0 or 1.
- Differentiable everywhere, which gradient descent needs.
- $1 - \sigma(z) = \sigma(-z)$, so the two class probabilities sum to 1:

$$P(y=1 \mid x) = \sigma(\mathbf{w} \cdot \mathbf{x} + b), \qquad P(y=0 \mid x) = 1 - \sigma(\mathbf{w} \cdot \mathbf{x} + b)$$

The name *logistic regression* comes from this function. The same sigmoid reappears as an activation function in neural networks.

---

### CONCEPT-LR-05 · explanation · Decision boundary
*Chapter 05_Logistic Regression (slides), p. 20-22*

**Student:** How does logistic regression turn a probability into a class decision?

It uses a **decision boundary** of 0.5:

$$\hat{y} = \begin{cases} 1 & \text{if } P(y=1 \mid x) > 0.5 \\ 0 & \text{otherwise} \end{cases}$$

**The same rule in terms of the score:** since $\sigma(z) > 0.5$ exactly when $z > 0$,

$$\hat{y} = \begin{cases} 1 & \text{if } \mathbf{w} \cdot \mathbf{x} + b > 0 \\ 0 & \text{if } \mathbf{w} \cdot \mathbf{x} + b \le 0 \end{cases}$$

**Consequences:**
- At test time we don't even need to compute the sigmoid to get the label: the **sign of $z$** is enough. The probability is useful when we want a confidence.
- The boundary $\mathbf{w} \cdot \mathbf{x} + b = 0$ is a **hyperplane** in feature space (a line in 2D). Logistic regression is therefore a **linear classifier**, like Naive Bayes in log space.
- The threshold 0.5 can be changed. Raising it gives higher precision and lower recall, which is useful when false positives are costly.

---

### CONCEPT-LR-06 · explanation · Logistic regression sentiment example
*Chapter 05_Logistic Regression (slides), p. 24-28*

**Student:** Can you walk through the logistic regression sentiment example with the 6 features and compute p(+|x)?

The review ("It's hokey. There are virtually no surprises... the cast is great... It sucked me in...") is represented by **6 features**:

| Feature | Definition | Value |
|---|---|---|
| $x_1$ | count of positive-lexicon words | 3 |
| $x_2$ | count of negative-lexicon words | 2 |
| $x_3$ | 1 if *no* is in the doc | 1 |
| $x_4$ | count of 1st and 2nd person pronouns | 3 |
| $x_5$ | 1 if "!" is in the doc | 0 |
| $x_6$ | log(word count) | $\ln 66 = 4.19$ |

Learned weights: $\mathbf{w} = [2.5, -5.0, -1.2, 0.5, 2.0, 0.7]$ and $b = 0.1$.

**Score:**

$$z = 2.5(3) - 5.0(2) - 1.2(1) + 0.5(3) + 2.0(0) + 0.7(4.19) + 0.1 = 7.5 - 10 - 1.2 + 1.5 + 0 + 2.93 + 0.1 = 0.833$$

**Probabilities:**

$$P(+ \mid x) = \sigma(0.833) = 0.70, \qquad P(- \mid x) = 1 - 0.70 = 0.30$$

So the review is classified as **positive**. The negative words weigh heavily ($-5.0$ each), but three positive words, the pronouns and the length outweigh them.

---

### CONCEPT-LR-07 · explanation · Designing features for logistic regression
*Chapter 05_Logistic Regression (slides), p. 29*

**Student:** How would I design logistic regression features for a task other than sentiment, like period disambiguation?

Features can encode **any property you think is useful**. Logistic regression then learns how much each one matters. For **period disambiguation** (end of sentence or not?), with $w_i$ the word before the period:

$$x_1 = \begin{cases} 1 & \text{if } Case(w_i) = \text{Lower} \\ 0 & \text{otherwise} \end{cases}$$

A lower-case word before the period ("...ends in a period.") suggests a sentence end: probably a **positive** weight.

$$x_2 = \begin{cases} 1 & \text{if } w_i \in AcronymDict \\ 0 & \text{otherwise} \end{cases}$$

Known abbreviations like *Inc.* or *Dr.* suggest the period belongs to the word: probably a **negative** weight.

$$x_3 = \begin{cases} 1 & \text{if } w_i = \text{St.} \text{ and } Case(w_{i-1}) = \text{Cap} \\ 0 & \text{otherwise} \end{cases}$$

"465 Main St." is a street, not a sentence end. This one is a **conjunction** of conditions.

**Key point:** we only guess the signs. The actual weights are **learned from data**. Unlike Naive Bayes, logistic regression handles overlapping or correlated features well, so you can add many such hand-designed cues.

---

### CONCEPT-LR-08 · explanation · Cross-entropy loss derivation
*Chapter 05_Logistic Regression (slides), p. 34-36*

**Student:** How is the cross-entropy loss for logistic regression derived?

**Goal:** choose $w, b$ that **maximise the probability of the correct label** $p(y \mid x)$.

**Step 1: write $p(y \mid x)$ for both labels in one formula.** With $\hat{y} = \sigma(\mathbf{w} \cdot \mathbf{x} + b)$:

$$p(y \mid x) = \hat{y}^{\,y}\, (1 - \hat{y})^{1-y}$$

If $y = 1$ this is $\hat{y}$; if $y = 0$ it is $1 - \hat{y}$.

**Step 2: take the log.** It is mathematically handier, and whatever maximises $\log p$ also maximises $p$:

$$\log p(y \mid x) = y \log \hat{y} + (1 - y) \log(1 - \hat{y})$$

**Step 3: flip the sign** to get something to **minimise**, a loss:

$$L_{CE}(\hat{y}, y) = -\log p(y \mid x) = -\left[y \log \hat{y} + (1 - y)\log(1 - \hat{y})\right]$$

Substituting $\hat{y}$:

$$L_{CE} = -\left[y \log \sigma(\mathbf{w} \cdot \mathbf{x} + b) + (1 - y)\log\left(1 - \sigma(\mathbf{w} \cdot \mathbf{x} + b)\right)\right]$$

This is the **negative log likelihood** of the correct label. It is near 0 when the model gives the correct label a probability near 1, and grows without bound as that probability approaches 0.

---

### CONCEPT-LR-09 · explanation · Cross-entropy loss on the sentiment example
*Chapter 05_Logistic Regression (slides), p. 37-40*

**Student:** Using the sentiment example where p(+|x) = 0.70, what is the cross-entropy loss if the true label is positive, and if it is negative?

We want the loss to be **small when the model is close to correct** and **large when it is confused**.

The model gives $P(+ \mid x) = \sigma(0.833) = 0.70$.

**Case 1: true label $y = 1$ (positive).** The second term of the loss vanishes:

$$L_{CE} = -\log \sigma(\mathbf{w} \cdot \mathbf{x} + b) = -\log(0.70) = 0.36$$

**Case 2: true label $y = 0$ (negative).** The first term vanishes:

$$L_{CE} = -\log\left(1 - \sigma(\mathbf{w} \cdot \mathbf{x} + b)\right) = -\log(0.30) = 1.2$$

**Comparison:** the loss is **0.36 when the model was right** and **1.2 when it was wrong**. Sure enough, the loss is bigger when the model is wrong.

Two more points (natural logs):
- If the model had said 0.99 for the correct class, the loss would be $-\log 0.99 \approx 0.01$.
- If it had said 0.01 for the correct class, the loss would be $-\log 0.01 \approx 4.6$.

Cross-entropy penalises **confident mistakes** especially heavily, which pushes the model to be well calibrated.

---

### CONCEPT-LR-10 · explanation · Gradient descent intuition
*Chapter 05_Logistic Regression (slides), p. 42-47*

**Student:** What is the intuition behind gradient descent, and what does the learning rate do?

**Goal:** find the weights $\theta = (w, b)$ that minimise the average loss over the training set:

$$\hat{\theta} = \operatorname{argmin}_{\theta} \frac{1}{m} \sum_{i=1}^{m} L_{CE}\left(f(x^{(i)}; \theta), y^{(i)}\right)$$

**Intuition:** you are on a hillside in fog and want to reach the bottom. Look around 360°, find the **direction of steepest slope** downward, take a step that way, and repeat.

**For a single weight $w$:** if the slope $\frac{d}{dw}L$ is positive, increasing $w$ increases the loss, so make $w$ smaller. If the slope is negative, make $w$ bigger. Always **move in the opposite direction from the slope**.

**How far to move:** the slope weighted by a **learning rate** $\eta$:

$$w^{t+1} = w^{t} - \eta \frac{d}{dw} L(f(x; w), y)$$

A higher learning rate moves $w$ faster.

**Why it works for logistic regression:** the cross-entropy loss is **convex**. It has a single minimum, so gradient descent from any starting point is guaranteed to find it. (The loss of multi-layer neural networks is **non-convex**, so there is no such guarantee.)

---

### CONCEPT-LR-11 · explanation · Gradient vector
*Chapter 05_Logistic Regression (slides), p. 48-51*

**Student:** With many weights, what exactly is the gradient and how is the update rule written?

With $N$ parameters, we must decide where to move in an **$N$-dimensional space**. The **gradient** is the vector that tells us.

- The gradient of a function of many variables **points in the direction of greatest increase** of the function.
- Its component $i$ is the **partial derivative** of the loss with respect to $w_i$: "how much would a small change in $w_i$ change the total loss?"

Writing $\hat{y} = f(x; \theta)$:

$$\nabla L(f(x;\theta), y) = \begin{bmatrix} \frac{\partial}{\partial w_1} L(f(x;\theta), y) \\ \vdots \\ \frac{\partial}{\partial w_n} L(f(x;\theta), y) \\ \frac{\partial}{\partial b} L(f(x;\theta), y) \end{bmatrix}$$

**Gradient descent** moves in the **opposite** direction:

$$\theta^{t+1} = \theta^{t} - \eta \nabla L(f(x;\theta), y)$$

With two parameters ($w$ and $b$), the loss is a surface and the gradient is a 2D arrow on the $w$-$b$ plane. Real models have thousands or millions of weights, so the gradient is a very long vector, but the update rule is the same.

---

### CONCEPT-LR-12 · explanation · Gradient of the cross-entropy loss
*Chapter 05_Logistic Regression (slides), p. 52*

**Student:** What is the derivative of the logistic regression cross-entropy loss with respect to a weight, and how do we interpret it?

The loss is

$$L_{CE} = -\left[y \log \sigma(\mathbf{w} \cdot \mathbf{x} + b) + (1 - y)\log\left(1 - \sigma(\mathbf{w} \cdot \mathbf{x} + b)\right)\right]$$

and its derivative has a remarkably simple form:

$$\frac{\partial L_{CE}}{\partial w_j} = \left[\sigma(\mathbf{w} \cdot \mathbf{x} + b) - y\right] x_j = (\hat{y} - y)\, x_j$$

For the bias, $x_j$ is replaced by 1: $\frac{\partial L_{CE}}{\partial b} = \hat{y} - y$.

**Interpretation:**
- $(\hat{y} - y)$ is the **prediction error**: how far the predicted probability is from the true label.
- Multiplying by $x_j$ makes the update proportional to **how active feature $j$ was**. A feature that is 0 in this example gets no update.

**Sign check:** if $y = 1$ and $\hat{y} = 0.7$, the error is $-0.3$. The gradient is negative for positive features, so gradient descent **increases** their weights, pushing $\hat{y}$ up towards 1. That is the right direction.

The derivation uses the chain rule and the sigmoid's derivative $\sigma'(z) = \sigma(z)(1 - \sigma(z))$.

---

### CONCEPT-LR-13 · explanation · Stochastic gradient descent algorithm
*Chapter 05_Logistic Regression (slides), p. 53*

**Student:** How does the stochastic gradient descent algorithm work, step by step?

**Inputs:** a loss function $L$, a model $f(\cdot; \theta)$, training inputs $x^{(1)}, \dots, x^{(m)}$ and labels $y^{(1)}, \dots, y^{(m)}$.

```
theta <- 0
repeat until done:
    for each training pair (x(i), y(i)), in random order:
        1. (optional, for reporting)
           compute y_hat = f(x(i); theta)       # our estimate
           compute loss L(y_hat, y(i))          # how far off are we?
        2. g <- gradient of L w.r.t. theta      # direction that INCREASES loss
        3. theta <- theta - eta * g             # so go the other way
return theta
```

**Why "stochastic":** it updates the parameters after **each single example**, chosen in **random order**, instead of after computing the gradient over the whole training set. Each step uses a noisy estimate of the true gradient, but steps are cheap and frequent.

**"Until done"** usually means until the loss stops improving on a held-out set, or for a fixed number of passes (epochs) over the data.

Step 1 is optional because the update in steps 2 and 3 doesn't need the loss value itself, only its gradient.

---

### CONCEPT-LR-14 · explanation · One step of gradient descent: worked example
*Chapter 05_Logistic Regression (slides), p. 56-58*

**Student:** Can you compute one step of gradient descent for the mini sentiment example with x1 = 3, x2 = 2?

**Setup:** true label $y = 1$. Features $x_1 = 3$ (positive-lexicon count) and $x_2 = 2$ (negative-lexicon count). Initial parameters $w_1 = w_2 = b = 0$. Learning rate $\eta = 0.1$.

**1. Prediction:** $z = 0 \cdot 3 + 0 \cdot 2 + 0 = 0$, so $\hat{y} = \sigma(0) = 0.5$.

**2. Gradient** using $\frac{\partial L}{\partial w_j} = (\hat{y} - y)\, x_j$ and $\frac{\partial L}{\partial b} = \hat{y} - y$:

$$\nabla = \begin{bmatrix} (0.5 - 1) \cdot 3 \\ (0.5 - 1) \cdot 2 \\ 0.5 - 1 \end{bmatrix} = \begin{bmatrix} -1.5 \\ -1.0 \\ -0.5 \end{bmatrix}$$

**3. Update:** move opposite to the gradient:

$$\theta^1 = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix} - 0.1 \begin{bmatrix} -1.5 \\ -1.0 \\ -0.5 \end{bmatrix} = \begin{bmatrix} 0.15 \\ 0.10 \\ 0.05 \end{bmatrix}$$

**Observation:** $w_2$, the weight for *negative*-lexicon words, went **up** after this example, because the example was positive and contained negative words. Seeing enough negative examples would eventually make $w_2$ negative. One example gives a noisy signal; the average over many examples gives the right direction.

---

### CONCEPT-LR-15 · comparison · Stochastic vs batch vs mini-batch training
*Chapter 05_Logistic Regression (slides), p. 59*

**Student:** What is the difference between stochastic, batch and mini-batch gradient descent?

They differ in **how many examples are used to compute each gradient** before updating the parameters.

| | Examples per update | Pros | Cons |
|---|---|---|---|
| **Stochastic (SGD)** | 1, chosen at random | cheap, frequent updates | **choppy**, noisy movements |
| **Batch** | the **entire** training set | exact gradient, smooth | one update per pass; slow and memory-hungry on big data |
| **Mini-batch** | $m$ examples (e.g. 512 or 1024) | stable and efficient | batch size is one more choice |

**Why mini-batch is the most common:**
- Averaging over $m$ examples gives a **less noisy** gradient than a single example.
- The examples in a mini-batch can be **vectorised**: stacked into a matrix and **processed in parallel** on the hardware, then the loss is accumulated. That isn't possible with single examples, and the full dataset usually doesn't fit in memory.
- The size is chosen according to the **computational resources** (e.g. GPU memory).

The update rule stays $\theta \leftarrow \theta - \eta g$; only $g$ changes, becoming the **average gradient over the mini-batch**.

---

### CONCEPT-LR-16 · explanation · Hyperparameters and the learning rate
*Chapter 05_Logistic Regression (slides), p. 54*

**Student:** What is a hyperparameter, and what happens if the learning rate is too high or too low?

**Hyperparameters** are settings that are **not learned** by the training algorithm from the data, like the weights are. They are **chosen by the designer**, often by trying several values (e.g. grid search) and keeping the one that does best on a development set.

**The learning rate $\eta$** is the classic example. It scales every step:

$$\theta^{t+1} = \theta^{t} - \eta \nabla L$$

- **Too high:** the learner takes big steps and **overshoots** the minimum. The loss oscillates, or even diverges.
- **Too low:** the steps are tiny and training **takes too long** to reach the minimum.

Other hyperparameters in this chapter:
- the **regularisation strength** $\alpha$,
- the **mini-batch size**,
- the number of epochs.

In Naive Bayes, the smoothing constant $\alpha$ played the same role. Neural networks (Chapter 7) add many more: number of layers, hidden sizes, dropout rate and so on.

---

### CONCEPT-LR-17 · explanation · Overfitting
*Chapter 05_Logistic Regression (slides), p. 61-63*

**Student:** What is overfitting and how can it happen in logistic regression for text?

**Overfitting** happens when a model fits the training data **so exactly** that it models the noise and **fails to generalise** to unseen test data.

**How it happens with text:**
- A **random word that perfectly predicts the label**, because it happens to occur only in one class in the training set, gets a **very high weight**. On test data without that word, or where it appears in the other class, the model fails.
- **Overly specific features** memorise the training set. From the slides' two reviews:
  - Useful features: *this*, *movie*, *hated*, *drew me in*.
  - Memorising 4-gram features: *the same to you*, *tell you how much*.

A **4-gram model on tiny data** simply memorises it, giving **100% training accuracy**. But it is surprised by the new 4-grams in the test data, giving **low test accuracy**.

**General rule:** models that are too powerful for the amount of data overfit.

**Remedies:**
- **regularisation** in logistic regression,
- **dropout** in neural networks,
- more training data, or simpler features.

---

### CONCEPT-LR-18 · explanation · Regularisation
*Chapter 05_Logistic Regression (slides), p. 64*

**Student:** How does regularisation prevent overfitting in logistic regression?

**Idea:** add a penalty term $R(\theta)$ to the objective that **penalises large weights**. Written as maximising log probability:

$$\hat{\theta} = \operatorname{argmax}_{\theta} \sum_{i=1}^{m} \log P(y^{(i)} \mid x^{(i)}) - \alpha R(\theta)$$

- The first term rewards **fitting the training data**.
- The second term **punishes big weights**.
- $\alpha$ is a **hyperparameter** that sets the balance. $\alpha = 0$ means no regularisation; a large $\alpha$ forces the weights towards zero.

**Why it helps:** overfitting shows up as a few **huge weights** on features that happen to predict the training labels perfectly. Regularisation encodes a preference: fitting the data well with lots of big weights is **worse** than fitting it a little less well with small weights.

The model then relies on **many moderately useful features** rather than a few memorised ones, which generalises better.

The two standard choices of $R(\theta)$ are **L2** (the sum of squared weights) and **L1** (the sum of absolute weights).

---

### CONCEPT-LR-19 · comparison · L1 vs L2 regularisation
*Chapter 05_Logistic Regression (slides), p. 65-67*

**Student:** What's the difference between L1 and L2 regularization?

**L2 regularisation (ridge regression):** penalise the **sum of squared weights**, the squared L2 norm (Euclidean distance of $\theta$ from the origin):

$$R(\theta) = \|\theta\|_2^2 = \sum_{j=1}^{n} \theta_j^2$$

**L1 regularisation (lasso regression):** penalise the **sum of absolute weights**, the L1 norm (Manhattan distance):

$$R(\theta) = \|\theta\|_1 = \sum_{j=1}^{n} |\theta_j|$$

| | L2 | L1 |
|---|---|---|
| Optimisation | **easier**: the derivative of $\theta^2$ is just $2\theta$ | harder: the derivative of $|\theta|$ is discontinuous at 0 |
| Preferred solution | **many small weights** | **sparse**: some larger weights, many exactly 0 |
| Effect on features | keeps all features, shrinks them | **selects features**: far fewer active ones |

**Why the difference:** L2's penalty becomes tiny near zero ($0.01^2 = 0.0001$), so there is little pressure to reach exactly 0. L1's penalty keeps a constant slope all the way to 0, so small weights are pushed to exactly zero.

Both are commonly used in language processing. Choose L1 when you want a smaller, more interpretable model.

---

### CONCEPT-LR-20 · explanation · Multinomial logistic regression
*Chapter 05_Logistic Regression (slides), p. 69, 76*

**Student:** How does logistic regression handle more than two classes?

Many tasks have more than two classes:
- sentiment: positive, negative, neutral,
- parts of speech: noun, verb, adjective, adverb, preposition...,
- routing emergency SMS messages into different actionable classes.

For these we use **multinomial logistic regression**, also called **softmax regression** (or multinomial logit in economics). "Logistic regression" alone then means the binary case.

**What changes:**
- Each class $c$ gets its **own weight vector $\mathbf{w}_c$ and bias $b_c$**, so there are $K$ scores: $z_c = \mathbf{w}_c \cdot \mathbf{x} + b_c$.
- The sigmoid is replaced by the **softmax**, which turns the $K$ scores into a probability distribution:

$$p(y = c \mid x) = \frac{\exp(\mathbf{w}_c \cdot \mathbf{x} + b_c)}{\sum_{j=1}^{K} \exp(\mathbf{w}_j \cdot \mathbf{x} + b_j)}$$

- The prediction is the class with the highest probability.

The input is still a dot product between a weight vector and the feature vector, and training still uses cross-entropy loss and gradient descent.

---

### CONCEPT-LR-21 · explanation · The softmax function
*Chapter 05_Logistic Regression (slides), p. 73-75*

**Student:** What does the softmax function do? Can you show it on an example vector?

**Softmax** generalises the sigmoid to $k$ classes. It takes a vector $z = [z_1, \dots, z_k]$ of **arbitrary real values** and returns a **probability distribution**: every value in $[0, 1]$, all summing to 1.

$$\operatorname{softmax}(z_i) = \frac{\exp(z_i)}{\sum_{j=1}^{k} \exp(z_j)}, \quad 1 \le i \le k$$

The exponential makes every value positive; the denominator **normalises** them so they sum to 1.

**The slides' example:** $z = [0.6, 1.1, -1.5, 1.2, 3.2, -1.1]$.

- Exponentials: $[1.82, 3.00, 0.22, 3.32, 24.5, 0.33]$, summing to about 33.2.
- Softmax: $[0.055, 0.090, 0.0067, 0.10, 0.74, 0.010]$.

**Observations:**
- The **order is preserved**: the largest score (3.2) gets the largest probability.
- The exponential **exaggerates differences**. A score 2 points above the next one gets 0.74 vs 0.10. That is why it is called a "soft" max: it is a smooth version of picking the maximum.
- With $P(\text{positive}) + P(\text{negative}) + P(\text{neutral}) = 1$, the classes compete for the probability mass.

---

### CONCEPT-LR-22 · explanation · Cross-entropy loss for multinomial logistic regression
*Chapter 05_Logistic Regression (slides), p. 70-72*

**Student:** How does the cross-entropy loss generalise to K classes, and what is its gradient?

**Labels become vectors.** The true label $\mathbf{y}$ is a **one-hot vector** of $K$ elements: $y_c = 1$ for the correct class $c$, 0 elsewhere. The model outputs $\hat{\mathbf{y}}$, with $\hat{y}_k = p(y_k = 1 \mid x)$ from the softmax.

**Loss:**

$$L_{CE}(\hat{\mathbf{y}}, \mathbf{y}) = -\sum_{k=1}^{K} y_k \log \hat{y}_k = -\log \hat{y}_c$$

All terms except the correct class are multiplied by 0. So the loss is simply **minus the log of the probability assigned to the correct class**:

$$L_{CE} = -\log \frac{\exp(\mathbf{w}_c \cdot \mathbf{x} + b_c)}{\sum_{j=1}^{K} \exp(\mathbf{w}_j \cdot \mathbf{x} + b_j)}$$

That is why it is also called the **negative log likelihood loss**. With $K = 2$ it reduces to the binary formula.

**Gradient** for the weight of feature $i$ in class $k$:

$$\frac{\partial L_{CE}}{\partial w_{k,i}} = -(y_k - \hat{y}_k)\, x_i$$

This has the same form as the binary case: **(prediction − truth) × feature value**, now computed for every class.

---

### CONCEPT-LR-23 · comparison · Feature weights in binary vs multinomial logistic regression
*Chapter 05_Logistic Regression (slides), p. 77*

**Student:** How do feature weights differ between binary and multinomial logistic regression?

**Binary logistic regression:** **one weight per feature**.
- A positive weight pushes towards $y = 1$; a negative weight pushes towards $y = 0$.
- Example: $x_5 = 1$ if "!" is in the doc, with $w_5 = 3.0$: an exclamation mark is evidence for positive.

**Multinomial logistic regression:** **one weight per feature per class**.
- Each class has its own weight vector, so each feature has $K$ weights.
- Example with classes $+$, $-$, $0$ (neutral):

| Feature | $w_{5,+}$ | $w_{5,-}$ | $w_{5,0}$ |
|---|---|---|---|
| $f_5(x)$ = 1 if "!" in doc | 3.5 | 3.1 | −5.3 |

**Interpretation:** an exclamation mark is evidence for **both** positive and negative, since strong emotion goes either way, and strong evidence **against neutral**. A single binary weight couldn't express "emotional, but either polarity".

| | Binary | Multinomial |
|---|---|---|
| Weights per feature | 1 | $K$ |
| Output function | sigmoid | softmax |
| Meaning of a weight | evidence for class 1 vs class 0 | evidence for each class separately |

---

### CONCEPT-LR-24 · comparison · Logistic regression vs Naive Bayes
*Chapter 05_Logistic Regression (slides), p. 4, 8, 61*

**Student:** When would I choose logistic regression over Naive Bayes for text classification?

**Naive Bayes:**
- Generative: $\operatorname{argmax}_c P(d \mid c) P(c)$.
- Assumes features are **conditionally independent** given the class.
- Training is just counting: very fast, and works with **very little data**.

**Logistic regression:**
- Discriminative: models $P(c \mid d)$ directly.
- Learns weights with cross-entropy loss and gradient descent.
- **Handles correlated features**: if two features carry the same evidence, it splits the weight between them. Naive Bayes counts the evidence twice and becomes overconfident.
- Accepts **arbitrary, overlapping features** such as lexicon counts, pronoun counts, log length or conjunctions of conditions.
- Can be **regularised** to control overfitting.

| | Naive Bayes | Logistic regression |
|---|---|---|
| Tiny datasets | often better | may overfit |
| Larger datasets | plateaus | usually **more accurate** |
| Correlated features | double-counts | handles well |
| Training cost | one counting pass | iterative optimisation |

**Rule of thumb:** use Naive Bayes as a fast, reliable baseline, especially with little data. Use logistic regression as the default when you have a reasonable amount of data and rich features. It is also the building block of neural networks.

---

### CONCEPT-VEC-01 · explanation · Why words need a meaning representation
*Chapter 06_Vector Semantics and Embeddings (slides), p. 3*

**Student:** In N-gram models and Naive Bayes, words are just strings. Why is that a problem, and why isn't a logic symbol like DOG enough?

**Words as strings or indices.** In the methods seen so far, a word is a string or an index $w_i$ in a vocabulary list. *Cat* and *dog* are as different as *cat* and *democracy*: nothing says the first two are related. A model that has learned something about *terrible* knows nothing about *awful*.

**Words as logic symbols.** In introductory logic, the meaning of *dog* is the symbol DOG, and we can write rules like $\forall x\, \text{DOG}(x) \rightarrow \text{MAMMAL}(x)$. But this only moves the problem: the symbol DOG is still an atom with no internal structure. Barbara Partee's 1967 joke makes the point:

> Q: What's the meaning of life? A: LIFE.

**What we want from a theory of word meaning** (from lexical semantics):
- words have **senses**, and one word can have several,
- senses are related: **synonymy, antonymy, similarity, relatedness**, hierarchy,
- words carry **connotation** (positive or negative feeling).

**Vector semantics** addresses many of these: a word becomes a vector, so similarity becomes measurable as closeness in space.

---

### CONCEPT-VEC-02 · comparison · Lemma vs sense
*Chapter 06_Vector Semantics and Embeddings (slides), p. 5*

**Student:** What's the difference between a lemma and a word sense? What does it mean for a lemma to be polysemous?

**Lemma:** the base or canonical form of a word, from which all its inflected forms are derived. It is the dictionary headword: *mouse* is the lemma of *mouse* and *mice*.

**Sense** (or **concept**): a **meaning component** of a word. One lemma can have several senses. The slides' dictionary entry for *mouse* (noun):

1. any of numerous small rodents...
2. a hand-operated device that controls a cursor...

A lemma with multiple senses is **polysemous**.

| | Lemma | Sense |
|---|---|---|
| Level | form | meaning |
| *mouse* | one lemma | at least two senses (animal, device) |

**Why it matters:**
- The relation between words and concepts is **many-to-many**. One lemma can have several senses, and one concept can be expressed by several lemmas (synonyms).
- Meaning relations like synonymy and antonymy hold between **senses**, not lemmas.
- A single vector per word (a static embedding) **mixes all the senses** of a polysemous lemma. Contextual embeddings later address this.

---

### CONCEPT-VEC-03 · explanation · Synonymy and the principle of contrast
*Chapter 06_Vector Semantics and Embeddings (slides), p. 6-9*

**Student:** Are there true synonyms? What is the principle of contrast?

**Synonyms** have the same meaning **in some or all contexts**: *filbert / hazelnut*, *couch / sofa*, *big / large*, *automobile / car*, *vomit / throw up*, *water / H₂O*.

**But there are probably no perfect synonyms.** Even when many aspects of meaning are identical, words still differ in **politeness, slang, genre** and so on:
- *H₂O* would be odd in a surfing guide; it belongs to scientific contexts.
- *My big sister* (older) ≠ *my large sister* (physically large). *Big* has a sense that *large* lacks.

**The principle of contrast**, a fundamental tenet of semantics:

> A difference in form implies a difference in meaning.

If a language has two different words, they differ in *something*: register, connotation, or contexts of use. The idea is old. In 1718, the Abbé Gabriel Girard wrote: *"je ne crois pas qu'il y ait de mot synonyme dans aucune langue"* ("I do not believe there is a synonymous word in any language").

**For NLP:** "synonymy" in practice means "substitutable in many contexts". That graded notion is what distributional vectors capture.

---

### CONCEPT-VEC-04 · comparison · Word similarity vs word relatedness
*Chapter 06_Vector Semantics and Embeddings (slides), p. 10-12*

**Student:** What's the difference between word similarity and word relatedness? Coffee and cup seem connected.

**Similarity:** words with **similar meanings**. Not synonyms, but sharing some element of meaning.
- *car, bicycle* (both vehicles), *cow, horse* (both farm animals).
- *coffee, tea*: **similar**, both hot drinks.

**Relatedness** (called **word association** in psychology): words connected **in any way**, for example through a semantic frame or field, without having similar meanings.
- *coffee, cup*: **related, not similar**. A cup is not a kind of drink, but the two go together.
- *surgeon, scalpel*, *waiter, menu*.

| | Similar | Related |
|---|---|---|
| coffee / tea | ✓ | ✓ |
| coffee / cup | ✗ | ✓ |
| car / bicycle | ✓ | ✓ |

Similar words are always related, but not the other way round.

**Why it matters for vectors:** distributional vectors capture *both*, depending on the context window. Small windows favour **similarity** (words that can replace each other), large windows favour **relatedness** (words of the same topic). Similarity helps compute how similar two phrases or sentences are.

---

### CONCEPT-VEC-05 · explanation · Semantic fields
*Chapter 06_Vector Semantics and Embeddings (slides), p. 13*

**Student:** What is a semantic field?

A **semantic field** is a set of words that
- **cover a particular semantic domain**, and
- **bear structured relations with each other**.

Examples from the slides:
- **hospitals:** *surgeon, scalpel, nurse, anaesthetic, hospital*
- **restaurants:** *waiter, menu, plate, food, chef*
- **houses:** *door, roof, kitchen, family, bed*

The words in a field are **related but not similar**: a surgeon is not a kind of scalpel. They belong together because they appear in the same situations and talk about the same topic.

**Why it matters for NLP:**
- **Relatedness:** words in the same field are strongly associated, which helps with topic modelling and document classification. A text mentioning *scalpel*, *nurse* and *anaesthetic* is about hospitals.
- **Embeddings:** vectors trained with **large context windows** place words of the same semantic field close together. In the slides' example, with a ±5 window the neighbours of *Hogwarts* are *Dumbledore*, *half-blood* and *Malfoy*: the Harry Potter "field".

---

### CONCEPT-VEC-06 · explanation · Antonymy
*Chapter 06_Vector Semantics and Embeddings (slides), p. 14*

**Student:** What makes two words antonyms, and why are antonyms said to be very similar?

**Antonyms** are senses that are **opposites with respect to only one feature of meaning**. In every other respect they are **very similar**.

*Hot / cold* are both temperatures, both adjectives, used in the same contexts ("the water is ___"). They differ only in the position on the temperature scale.

Examples: *dark/light, short/long, fast/slow, rise/fall, hot/cold, up/down, in/out*.

**Two kinds, more formally:**
- **Binary opposition, or opposite ends of a scale:** *long/short*, *fast/slow*.
- **Reversives:** opposite directions of change or motion: *rise/fall*, *up/down*.

**The consequence for vector semantics:** because antonyms occur in **nearly identical contexts** ("the movie was really good/bad"), distributional vectors often place them **close together**. *Good* and *bad* can have high cosine similarity even though they mean opposite things.

This is one known limitation of purely distributional meaning. It matters for tasks like sentiment analysis, where the one feature in which antonyms differ is exactly the one we care about.

---

### CONCEPT-VEC-07 · explanation · Superordinate and subordinate senses
*Chapter 06_Vector Semantics and Embeddings (slides), p. 15*

**Student:** What do superordinate and subordinate mean for word senses?

They describe **hierarchical** (class / subclass) relations between senses.

- **Subordinate** (also called a *hyponym*): a sense is subordinate to another if it is **more specific**, denoting a subclass. *Car* is a subordinate of *vehicle*; *mango* is a subordinate of *fruit*.
- **Superordinate** (a *hypernym*): the converse, the more general sense. *Vehicle* is a superordinate of *car*; *fruit* of *mango*.

| Superordinate | vehicle | fruit | furniture |
|---|---|---|---|
| Subordinate | car | mango | chair |

**Properties:**
- The relation is about **senses**, not word forms. *Mouse* as a device is subordinate to *device*; *mouse* as an animal to *rodent*.
- It is **transitive**: a *rocking chair* is a *chair*, which is *furniture*, so a rocking chair is furniture.
- Everything true of the superordinate is (normally) true of the subordinate: if vehicles have wheels, so do cars.

**For NLP:** these relations support inference ("I bought a mango" implies "I bought a fruit"), query expansion in search, and question answering. Resources like WordNet encode them explicitly; distributional vectors capture them only indirectly.

---

### CONCEPT-VEC-08 · explanation · The distributional hypothesis
*Chapter 06_Vector Semantics and Embeddings (slides), p. 24-28*

**Student:** What is the distributional hypothesis? How can we guess what 'ongchoi' means without a dictionary?

**The idea:** define a word's meaning by **how it is used**, i.e. by its **distribution**: the neighbouring words and grammatical environments it appears in.

- **Wittgenstein:** "The meaning of a word is its use in the language." Meaning is not fixed and intrinsic, but determined by use in context.
- **Zellig Harris (1954):** if A and B have almost identical environments, they are synonyms.

**The ongchoi example.** Suppose you see:
- *Ong choi is delicious sautéed with garlic.*
- *Ong choi is superb over rice.*
- *Ong choi leaves with salty sauces...*

and elsewhere:
- *...spinach sautéed with garlic over rice*
- *Chard stems and leaves are delicious*
- *Collard greens and other salty leafy greens*

Ongchoi shares contexts (*leaves*, *delicious*, *sautéed*, *garlic*, *rice*, *salty*) with spinach, chard and collard greens. So **ongchoi is probably a leafy green** like them. Indeed it is *Ipomoea aquatica*, "water spinach".

**Why it is powerful:** contexts can be counted automatically from raw text, with no dictionary or annotation. That is the basis of every vector model in this chapter, from tf-idf to word2vec.

---

### CONCEPT-VEC-09 · explanation · Embeddings: meaning as a point in space
*Chapter 06_Vector Semantics and Embeddings (slides), p. 29-32*

**Student:** What is a word embedding, and why is it called that?

Vector semantics combines **two ideas**:

1. **Meaning from distribution:** a word is defined by the contexts it occurs in.
2. **Meaning as a point in space** (Osgood et al., 1957): a word can be located along several dimensions. Osgood used three affective ones: valence (pleasantness), arousal (intensity) and dominance (control). For example *love* has valence 1.0 and *toxic* 0.008, so a word's connotation is a vector in 3-dimensional space.

**Combined:** each word is a **vector**, not just a symbol like "good" or $w_{45}$, built automatically from its contexts in text. **Similar words are nearby in semantic space.** In the slides' 2D projection of 60-dimensional sentiment embeddings, *good*, *nice*, *wonderful*, *amazing* cluster together, far from *bad*, *worst*, *dislike*.

**Why "embedding":** in mathematics, an embedding is a mapping from one space or structure into another. Here words are mapped (embedded) into a vector space.

**Status:** this is the **standard way to represent meaning in NLP**. Every modern NLP algorithm uses embeddings, and they give a fine-grained model of similarity.

---

### CONCEPT-VEC-10 · comparison · Word-identity features vs embedding features
*Chapter 06_Vector Semantics and Embeddings (slides), p. 33*

**Student:** Why are embeddings better features than word identities, for example in sentiment analysis?

**With word identities** (as in Naive Bayes or basic logistic regression), a feature is a word:
- Feature 5: "the previous word was *terrible*".
- It fires **only for that exact word**. To be useful at test time, the same word must have appeared in training.
- *Awful* or *dreadful* in the test set gets no benefit from what was learned about *terrible*.

**With embeddings**, the feature is the word's **vector**:
- "The previous word was $[35, 22, 17, \dots]$."
- At test time we may see a **similar** vector $[34, 21, 14, \dots]$ for *awful*, which never appeared in training.
- Since the classifier's computation is a function of the vector values, similar vectors give similar outputs. **We generalise to similar but unseen words.**

| | Word identity | Embedding |
|---|---|---|
| Representation | one-hot (one dimension per word) | dense vector of 50-1000 numbers |
| Similar words | unrelated | nearby |
| Unseen-in-training words | no information | inherit what was learned for their neighbours |

This is the main reason neural NLP uses embeddings as its input layer.

---

### CONCEPT-VEC-11 · comparison · tf-idf vs word2vec
*Chapter 06_Vector Semantics and Embeddings (slides), p. 34, 67*

**Student:** The chapter covers two kinds of embeddings, tf-idf and word2vec. How do they differ?

**tf-idf**
- **Counting-based:** a word is represented by (a simple function of) the counts of the words or documents it occurs with.
- **Sparse:** long vectors, $|V|$ = 20,000 to 50,000 dimensions, mostly zeros.
- Each dimension is interpretable: a specific document or context word.
- The workhorse of **information retrieval** and a common baseline.

**word2vec**
- **Prediction-based:** train a classifier to **predict whether a word is likely to appear near another**, then keep the learned weights as the embedding.
- **Dense:** short vectors (50 to 1000 dimensions), mostly non-zero.
- Dimensions are not individually interpretable.
- Captures similarity better in practice.

| | tf-idf | word2vec |
|---|---|---|
| Method | count and weight | predict (self-supervised classifier) |
| Vector | long, sparse | short, dense |
| Synonyms | separate, unrelated dimensions | close vectors |
| Typical use | document retrieval and similarity | features for neural models |

Both are **static**: one vector per word type. Their later extension, **contextual embeddings** (ELMo, BERT), gives each occurrence its own vector.

---

### CONCEPT-VEC-12 · explanation · Term-document matrix
*Chapter 06_Vector Semantics and Embeddings (slides), p. 37-41*

**Student:** What is a term-document matrix and how can it tell us which Shakespeare plays are similar?

A **term-document matrix** is a co-occurrence matrix: **rows are words, columns are documents**, and each cell counts how often the word occurs in the document.

| | As You Like It | Twelfth Night | Julius Caesar | Henry V |
|---|---|---|---|---|
| battle | 1 | 0 | 7 | 13 |
| good | 114 | 80 | 62 | 89 |
| fool | 36 | 58 | 1 | 4 |
| wit | 20 | 15 | 2 | 3 |

**Documents as vectors:** each column is a document vector. *As You Like It* is $[1, 114, 36, 20]$ and *Julius Caesar* is $[7, 62, 1, 2]$. With a real vocabulary, document vectors have $|V|$ dimensions, so each document is a point in $|V|$-dimensional space.

**Document similarity:** similar documents use similar words, so their column vectors are similar. Here the two **comedies** (*As You Like It*, *Twelfth Night*) have many *fools* and much *wit* and few *battles*; the history plays are the opposite.

This is why term-document matrices were first used for **information retrieval**: find the documents whose vectors are closest to the query's vector.

The **rows** are also vectors: *battle* is "the kind of word that occurs in *Julius Caesar* and *Henry V*".

---

### CONCEPT-VEC-13 · comparison · Term-document vs term-context matrix
*Chapter 06_Vector Semantics and Embeddings (slides), p. 42-44*

**Student:** What's the difference between a term-document matrix and a word-word (term-context) matrix?

**Term-document matrix:** $|V| \times |D|$ (words × documents).
- A cell counts how often the word occurs in the document.
- A word's vector (row) says **which documents** it appears in. *Fool* is "a word of comedies".
- Mainly used to represent **documents** and compare them, as in information retrieval.

**Word-word (term-context) matrix:** $|V| \times |V|$ (target words × context words).
- A cell counts how often the row word and the column word **co-occur** in some context in a corpus.
- The context *could* be the whole document, but it is most commonly a **small window**, e.g. 4 words to the left and 4 to the right.
- Mainly used to represent **word meaning**: two words are similar if their context vectors are similar.

The slides' example:

| | computer | data | result | pie | sugar |
|---|---|---|---|---|---|
| cherry | 2 | 8 | 9 | 442 | 25 |
| strawberry | 0 | 0 | 1 | 60 | 19 |
| digital | 1670 | 1683 | 85 | 5 | 4 |
| information | 3325 | 3982 | 378 | 5 | 13 |

*Cherry* and *strawberry* both co-occur with *pie* and *sugar*; *digital* and *information* with *computer* and *data*. Small windows capture **finer, more local** meaning than whole documents.

---

### CONCEPT-VEC-14 · comparison · Dot product vs cosine similarity
*Chapter 06_Vector Semantics and Embeddings (slides), p. 47-49*

**Student:** Why do we use cosine instead of the raw dot product to measure similarity between word vectors?

**Dot product:**

$$\mathbf{v} \cdot \mathbf{w} = \sum_{i=1}^{N} v_i w_i$$

It is high when the two vectors have **large values in the same dimensions**, so it is a natural similarity measure.

**The problem: it favours long vectors.** A vector with larger values in any dimension gets a higher dot product with everything. The vector length is

$$|\mathbf{v}| = \sqrt{\sum_{i=1}^{N} v_i^2}$$

**Frequent words** (*of*, *the*, *you*) co-occur many times with many words, so they have **long vectors**. The raw dot product would make them look similar to everything.

**Cosine:** normalise the dot product by both lengths:

$$\cos(\mathbf{v}, \mathbf{w}) = \frac{\mathbf{v} \cdot \mathbf{w}}{|\mathbf{v}|\,|\mathbf{w}|} = \frac{\sum_i v_i w_i}{\sqrt{\sum_i v_i^2}\,\sqrt{\sum_i w_i^2}}$$

This follows from $\mathbf{a} \cdot \mathbf{b} = |\mathbf{a}|\,|\mathbf{b}| \cos\theta$: cosine measures the **angle** between the vectors, ignoring their lengths. It is the same as the dot product of the two **unit vectors** $\frac{\mathbf{v}}{|\mathbf{v}|} \cdot \frac{\mathbf{w}}{|\mathbf{w}|}$.

So cosine compares the **direction** of the context distributions, not how frequent the words are.

---

### CONCEPT-VEC-15 · explanation · Interpreting cosine values
*Chapter 06_Vector Semantics and Embeddings (slides), p. 50-51*

**Student:** What range of values can cosine similarity take, and can you show the cherry / digital / information example?

**Range:**
- **+1:** vectors point in the same direction.
- **0:** vectors are orthogonal (nothing in common).
- **−1:** vectors point in opposite directions.

For **count-based** vectors (raw frequencies, tf-idf, PPMI), all values are non-negative, so the cosine ranges from **0 to 1**. Dense embeddings can have negative values, so their cosines can be negative.

**Example** with the dimensions *pie*, *data*, *computer*:

| | pie | data | computer |
|---|---|---|---|
| cherry | 442 | 8 | 2 |
| digital | 5 | 1683 | 1670 |
| information | 5 | 3982 | 3325 |

$$\cos(\text{cherry}, \text{information}) = \frac{442 \cdot 5 + 8 \cdot 3982 + 2 \cdot 3325}{\sqrt{442^2 + 8^2 + 2^2}\,\sqrt{5^2 + 3982^2 + 3325^2}} = 0.017$$

$$\cos(\text{digital}, \text{information}) = \frac{5 \cdot 5 + 1683 \cdot 3982 + 1670 \cdot 3325}{\sqrt{5^2 + 1683^2 + 1670^2}\,\sqrt{5^2 + 3982^2 + 3325^2}} = 0.996$$

*Digital* and *information* point in almost the same direction, while *cherry* is nearly orthogonal to *information*. Note that *information*'s vector is much longer than *digital*'s; cosine ignores that.

---

### CONCEPT-VEC-16 · explanation · Why raw frequency is a poor weighting
*Chapter 06_Vector Semantics and Embeddings (slides), p. 54*

**Student:** Why isn't raw co-occurrence frequency a good value for the cells of a co-occurrence matrix?

It is **a paradox**: frequency is both useful and misleading.

- **Useful:** if *sugar* appears a lot near *apricot*, that tells us something real about *apricot*.
- **Misleading:** very frequent words like *the*, *it* or *they* appear near **every** word. They have huge counts in every row, but they are **not informative** about the meaning of any particular word.

With raw counts, these uninformative dimensions dominate the vectors, and therefore the cosine. Two unrelated words look similar just because both co-occur often with *the*.

**What we want:** a weighting that rewards a context word for being **frequent with this target** but penalises it for being **frequent with everything**.

**Two common solutions:**
- **tf-idf:** usually used when the dimensions are **documents**. It multiplies term frequency by inverse document frequency, so words that appear in all documents (like *good* in Shakespeare) get weight 0.
- **PMI / PPMI:** usually used when the dimensions are **context words**. It asks whether two words co-occur **more than expected by chance**, i.e. $\log \frac{P(w_1, w_2)}{P(w_1)P(w_2)}$.

---

### CONCEPT-VEC-17 · explanation · Term frequency in tf-idf
*Chapter 06_Vector Semantics and Embeddings (slides), p. 56*

**Student:** In tf-idf, why is term frequency computed as 1 + log10(count) instead of the raw count?

We could use the raw count, $tf_{t,d} = count(t, d)$. But usually we **squash** it with a log:

$$tf_{t,d} = \begin{cases} 1 + \log_{10} count(t, d) & \text{if } count(t, d) > 0 \\ 0 & \text{otherwise} \end{cases}$$

| count | tf |
|---|---|
| 0 | 0 |
| 1 | 1 |
| 10 | 2 |
| 100 | 3 |
| 1000 | 4 |

**Why the log:** a word occurring 100 times in a document is more important for it than a word occurring once, but **not 100 times more important**. The log gives **diminishing returns**: each tenfold increase in count adds just 1.

**Why "1 +":** $\log_{10} 1 = 0$, so without the 1 a word occurring once would get the same weight as a word that doesn't occur at all. The $+1$ keeps a single occurrence distinct from none.

**Why the special case for 0:** $\log 0$ is undefined, and absent words must have weight 0.

Example: *battle* occurs 7 times in *Julius Caesar*, so $tf = 1 + \log_{10} 7 = 1.845$.

---

### CONCEPT-VEC-18 · comparison · Document frequency vs collection frequency
*Chapter 06_Vector Semantics and Embeddings (slides), p. 57*

**Student:** What is the difference between document frequency and collection frequency, and why does tf-idf use document frequency?

**Collection frequency:** the **total count** of a term across all documents.

**Document frequency** $df_t$: the **number of documents** the term occurs in, regardless of how many times in each.

The slides' Shakespeare example (37 plays):

| | Collection frequency | Document frequency |
|---|---|---|
| Romeo | 113 | 1 |
| action | 113 | 31 |

Both words occur 113 times in total, so collection frequency can't tell them apart. But:
- *Romeo* appears in **one** play. It is highly **distinctive**: it tells you which document you are in.
- *Action* is spread over **31** plays. It says little about any particular one.

**Why tf-idf uses df:** the goal of the idf weight is to reward words that **discriminate between documents**. Document frequency measures exactly that, i.e. how widely spread a word is. Collection frequency mixes spread with how often the word is repeated inside the documents where it occurs.

So $idf_t = \log_{10}(N / df_t)$ is high for *Romeo* ($\log_{10} 37 = 1.57$) and low for *action*.

---

### CONCEPT-VEC-19 · explanation · Inverse document frequency
*Chapter 06_Vector Semantics and Embeddings (slides), p. 58-59*

**Student:** How is inverse document frequency computed, and what does it do to words like 'good' in Shakespeare?

$$idf_t = \log_{10} \left( \frac{N}{df_t} \right)$$

$N$ is the total number of documents in the collection and $df_t$ the number of documents containing term $t$. The fewer documents a word appears in, the higher its idf.

For the 37 Shakespeare plays:

| word | df | idf |
|---|---|---|
| Romeo | 1 | 1.57 |
| salad | 2 | 1.27 |
| Falstaff | 4 | 0.967 |
| forest | 12 | 0.489 |
| battle | 21 | 0.246 |
| wit | 34 | 0.037 |
| fool | 36 | 0.012 |
| good, sweet | 37 | **0** |

**Words appearing in every document get idf 0**: $\log_{10}(37/37) = 0$. They cannot help distinguish documents, so they are switched off completely.

**Why the log:** collections can contain a very large number of documents, so the raw ratio $N/df$ would vary enormously. The log compresses it.

**What counts as a document?** Anything: a play, a Wikipedia article, or often **each paragraph**. The choice changes the df counts and therefore the weights.

---

### CONCEPT-VEC-20 · explanation · tf-idf worked example
*Chapter 06_Vector Semantics and Embeddings (slides), p. 60-61*

**Student:** Can you show how the tf-idf weights for battle, good, fool and wit are computed in the Shakespeare example?

$$w_{t,d} = tf_{t,d} \times idf_t, \qquad tf_{t,d} = 1 + \log_{10} count(t,d)$$

**battle** ($idf = 0.246$):
- *As You Like It*: count 1, $tf = 1$, so $w = 0.246$.
- *Julius Caesar*: count 7, $tf = 1.845$, so $w = 0.454$.
- *Henry V*: count 13, $tf = 2.114$, so $w = 0.520$.
- *Twelfth Night*: count 0, so $w = 0$.

**good** ($idf = 0$, it is in all 37 plays): every weight is **0**, even though its raw counts (114, 80, 62, 89) were the largest in the table.

**fool** ($idf = 0.012$): weights 0.030, 0.033, 0.0012, 0.0019: **vastly reduced**.

**wit** ($idf = 0.037$): weights 0.085, 0.081, 0.048, 0.054.

| | AYLI | 12th Night | J. Caesar | Henry V |
|---|---|---|---|---|
| battle | 0.246 | 0 | 0.454 | 0.520 |
| good | 0 | 0 | 0 | 0 |
| fool | 0.030 | 0.033 | 0.0012 | 0.0019 |
| wit | 0.085 | 0.081 | 0.048 | 0.054 |

**Lesson:** idf has eliminated the ubiquitous *good* and nearly eliminated *fool*. tf-idf favours words that are **distinctive** of a document, like *battle* for the history plays.

---

### CONCEPT-VEC-21 · comparison · tf-idf vs PMI weighting
*Chapter 06_Vector Semantics and Embeddings (slides), p. 55, 62-63*

**Student:** When do we use tf-idf and when do we use PMI or PPMI to weight co-occurrence counts?

Both fix the same problem (frequent, uninformative words dominating raw counts), for different matrix types.

**tf-idf:** usually used when the **dimensions are documents** (term-document matrix).

$$w_{t,d} = tf_{t,d} \times idf_t$$

It rewards words frequent **in this document** but rare **across documents**. Words like *the* or *it* get very low idf.

**PMI (pointwise mutual information):** usually used when the **dimensions are words** (term-term matrix).

$$PMI(w_1, w_2) = \log \frac{P(w_1, w_2)}{P(w_1)\,P(w_2)}$$

It asks whether two words co-occur **more often than expected by chance** if they were independent. Does *good* appear with *great* more than chance would predict? **PPMI** (positive PMI) replaces negative values with 0, because negative PMI estimates are unreliable.

| | tf-idf | PPMI |
|---|---|---|
| Matrix | term-document | term-term |
| Question | is this word distinctive of this document? | do these two words attract each other? |

In both cases the result is **long, sparse** vectors, and similarity between words is the **cosine** of their weighted vectors.

---

### CONCEPT-VEC-22 · explanation · Document vectors and their applications
*Chapter 06_Vector Semantics and Embeddings (slides), p. 64-65*

**Student:** How can we build a vector for a whole document from word vectors, and what can we use it for?

A simple and common method: take the vectors of **all the words in the document** and compute their **centroid** (mean). Given $k$ word vectors $w_1, \dots, w_k$:

$$d = \frac{w_1 + w_2 + \dots + w_k}{k}$$

**Document similarity:** for two documents, compute $d_1$ and $d_2$ and use $\cos(d_1, d_2)$.

**Applications:**
- **Information retrieval:** rank documents by their cosine with the query vector.
- **Plagiarism detection:** suspiciously high similarity between submissions.
- **News recommender systems:** recommend articles similar to those a user has read.
- **Digital humanities:** compare different versions of a text to see which are closest.

**Word-level uses** of tf-idf or PPMI vectors:
- finding **paraphrases** or the 10 most similar words to a given word (nearest neighbours by cosine),
- **tracking changes in word meaning** over time.

**Limitation:** averaging ignores word order. "Dog bites man" and "man bites dog" get the same vector. Later models (RNNs, transformers) build sentence representations that are sensitive to order.

---

### CONCEPT-VEC-23 · comparison · Sparse vs dense vectors
*Chapter 06_Vector Semantics and Embeddings (slides), p. 67-68*

**Student:** Why do we prefer short dense vectors over long sparse ones like tf-idf?

**Sparse vectors** (tf-idf, PPMI): **long** (length $|V|$, 20,000 to 50,000) and **sparse** (most elements are zero).

**Dense vectors** (word2vec, GloVe, SVD): **short** (50 to 1000 dimensions) and **dense** (most elements non-zero).

**Why dense vectors:**
- **Fewer weights to tune.** As features for machine learning, 300 inputs need far fewer weights than 50,000.
- **Better generalisation.** Fewer parameters, less overfitting.
- **Better at capturing synonymy.** In a sparse vector, the dimensions for *car* and *automobile* are **distinct and unrelated**. A word that has *car* as a neighbour and a word that has *automobile* as a neighbour should be similar, but their sparse vectors don't overlap on those dimensions. Dense dimensions are learned combinations, so *car* and *automobile* end up sharing them.
- **In practice, dense vectors work better.**

| | Sparse | Dense |
|---|---|---|
| Length | $|V|$ | 50-1000 |
| Dimensions | interpretable (a word or document) | not individually interpretable |
| Synonyms | separate dimensions | close vectors |

The trade-off is interpretability: you can read a sparse vector, but not a dense one.

---

### CONCEPT-VEC-24 · comparison · Static vs contextual embeddings
*Chapter 06_Vector Semantics and Embeddings (slides), p. 69-70*

**Student:** What is the difference between static embeddings like word2vec and contextual embeddings like BERT?

**Static embeddings:** learn **one fixed vector for each vocabulary word**.
- Methods: neural-LM-inspired models such as **word2vec** (skip-gram, CBOW) and **GloVe**, and **SVD** of a co-occurrence matrix.
- Pre-trained vectors can be downloaded (word2vec by Mikolov et al., GloVe by Pennington, Socher and Manning).
- Limitation: a polysemous word gets **one vector that mixes all its senses**. *Bank* has the same vector in "river bank" and "bank account".

**Contextual (dynamic) embeddings:** compute a **different vector for each occurrence** of a word, depending on its context.
- Methods: **ELMo**, **BERT** and other transformer models (Chapters 9-11).
- *Bank* near *river* and *bank* near *loan* get different vectors, so word senses are distinguished.

| | Static | Contextual |
|---|---|---|
| Vectors per word type | 1 | one per occurrence |
| Computed by | a lookup table | running a network over the sentence |
| Polysemy | merged | resolved by context |
| Cost | very cheap | needs a large model |

Static embeddings are still useful as cheap features and as the **input layer** of neural models. Contextual embeddings are what modern NLP systems build on.

---

### CONCEPT-VEC-25 · explanation · Word2vec and self-supervision
*Chapter 06_Vector Semantics and Embeddings (slides), p. 71-73*

**Student:** What is the main idea of word2vec, and why is it called self-supervised?

**Idea: predict rather than count.** Instead of counting how often each word $w$ occurs near *apricot*:

- **Train a classifier on a binary prediction task:** is $w$ likely to show up near *apricot*?
- **We don't actually care about this task.** We keep the **learned classifier weights as the word embeddings**.

**The approach (skip-gram with negative sampling):**
1. Treat the target word $t$ and a neighbouring context word $c$ as **positive examples**.
2. **Randomly sample** other words from the lexicon to get **negative examples**.
3. Use **logistic regression** to train a classifier to distinguish the two cases.
4. Use the learned weights as the embeddings.

**Self-supervision:** a word that actually occurs near *apricot* in the corpus **acts as the gold "correct answer"**. The labels come from the text itself, so there is **no need for human labels**, and any amount of raw text can be used. This idea goes back to neural language models (Bengio et al., 2003; Collobert et al., 2011).

word2vec is popular because it is **very fast to train**, the code is freely available, and its vectors work well.

---

### CONCEPT-VEC-26 · explanation · Skip-gram classifier
*Chapter 06_Vector Semantics and Embeddings (slides), p. 75-79*

**Student:** How does the skip-gram classifier compute the probability that a word c is a real context word of w?

**Goal:** given a candidate pair such as (*apricot*, *jam*) or (*apricot*, *aardvark*), assign the probability $P(+ \mid w, c)$ that $c$ is a real context word of $w$, with $P(- \mid w, c) = 1 - P(+ \mid w, c)$.

**Intuition:** a word is likely to occur near the target if its **embedding is similar** to the target's. Similarity is measured by the **dot product**: $\text{Similarity}(w, c) \approx \mathbf{c} \cdot \mathbf{w}$.

**Turn it into a probability** with the sigmoid, since a dot product isn't a probability (and neither is cosine):

$$P(+ \mid w, c) = \sigma(\mathbf{c} \cdot \mathbf{w}) = \frac{1}{1 + \exp(-\mathbf{c} \cdot \mathbf{w})}$$

$$P(- \mid w, c) = \sigma(-\mathbf{c} \cdot \mathbf{w}) = \frac{1}{1 + \exp(\mathbf{c} \cdot \mathbf{w})}$$

**A whole window** of $L$ context words: assume independence and multiply:

$$P(+ \mid w, c_{1:L}) = \prod_{i=1}^{L} \sigma(\mathbf{c}_i \cdot \mathbf{w}), \qquad \log P(+ \mid w, c_{1:L}) = \sum_{i=1}^{L} \log \sigma(\mathbf{c}_i \cdot \mathbf{w})$$

So the classifier has **no parameters other than the embeddings**. To compute everything, we just need a vector for every word.

---

### CONCEPT-VEC-27 · explanation · Skip-gram training data and negative sampling
*Chapter 06_Vector Semantics and Embeddings (slides), p. 82-83*

**Student:** How are positive and negative training examples built for skip-gram with negative sampling?

Take the sentence "...lemon, a [tablespoon of **apricot** jam, a] pinch..." with a **±2 word window** around the target *apricot*.

**Positive examples:** the target paired with each real context word:
(*apricot*, *tablespoon*), (*apricot*, *of*), (*apricot*, *jam*), (*apricot*, *a*).

**Negative examples:** for **each** positive example, take $k$ **noise words** sampled from the lexicon. With $k = 2$ that gives 8 negatives, e.g.

| positive | negatives |
|---|---|
| apricot / tablespoon | apricot / aardvark, apricot / seven |
| apricot / of | apricot / my, apricot / forever |
| apricot / jam | apricot / where, apricot / dear |
| apricot / a | apricot / coaxial, apricot / if |

The noise words are sampled **according to their frequency**, so common words like *my*, *where* and *if* appear often as negatives. In practice the frequencies are raised to a power below 1 (0.75 in the original word2vec) so that rare words are sampled a bit more often.

**Why negative sampling:** the classifier needs examples of both classes. Pairs that really co-occur are free from the corpus; random pairs are almost always non-neighbours. It avoids normalising over the whole vocabulary, which is why training is fast.

---

### CONCEPT-VEC-28 · explanation · Skip-gram loss function
*Chapter 06_Vector Semantics and Embeddings (slides), p. 84-86*

**Student:** What loss does skip-gram with negative sampling minimise for one target word?

**Goal of learning:** adjust the embeddings to
- **maximise** the similarity of the target $w$ with its real context word $c_{pos}$, and
- **minimise** its similarity with the $k$ sampled noise words $c_{neg_1}, \dots, c_{neg_k}$.

For one target with one positive and $k$ negatives, the loss is the negative log probability of getting all labels right:

$$L_{CE} = -\log \left[ P(+ \mid w, c_{pos}) \prod_{i=1}^{k} P(- \mid w, c_{neg_i}) \right]$$

$$= -\left[ \log P(+ \mid w, c_{pos}) + \sum_{i=1}^{k} \log P(- \mid w, c_{neg_i}) \right]$$

$$= -\left[ \log \sigma(\mathbf{c}_{pos} \cdot \mathbf{w}) + \sum_{i=1}^{k} \log \sigma(-\mathbf{c}_{neg_i} \cdot \mathbf{w}) \right]$$

- The first term is small when $\mathbf{c}_{pos} \cdot \mathbf{w}$ is **large** (target and real neighbour similar).
- Each negative term is small when $\mathbf{c}_{neg} \cdot \mathbf{w}$ is **very negative** (target and noise word dissimilar).

This is the **cross-entropy loss** of logistic regression from Chapter 5, applied to $1 + k$ binary decisions. It is minimised with **stochastic gradient descent** over the whole training set.

---

### CONCEPT-VEC-29 · explanation · Skip-gram gradient updates
*Chapter 06_Vector Semantics and Embeddings (slides), p. 89-91*

**Student:** What are the gradients and SGD update rules for the skip-gram loss?

From

$$L_{CE} = -\left[\log \sigma(\mathbf{c}_{pos} \cdot \mathbf{w}) + \sum_{i=1}^{k} \log \sigma(-\mathbf{c}_{neg_i} \cdot \mathbf{w})\right]$$

the derivatives are:

$$\frac{\partial L_{CE}}{\partial \mathbf{c}_{pos}} = [\sigma(\mathbf{c}_{pos} \cdot \mathbf{w}) - 1]\, \mathbf{w}$$

$$\frac{\partial L_{CE}}{\partial \mathbf{c}_{neg}} = [\sigma(\mathbf{c}_{neg} \cdot \mathbf{w})]\, \mathbf{w}$$

$$\frac{\partial L_{CE}}{\partial \mathbf{w}} = [\sigma(\mathbf{c}_{pos} \cdot \mathbf{w}) - 1]\, \mathbf{c}_{pos} + \sum_{i=1}^{k} [\sigma(\mathbf{c}_{neg_i} \cdot \mathbf{w})]\, \mathbf{c}_{neg_i}$$

**SGD updates** (learning rate $\eta$):

$$\mathbf{c}_{pos}^{t+1} = \mathbf{c}_{pos}^{t} - \eta [\sigma(\mathbf{c}_{pos}^{t} \cdot \mathbf{w}^{t}) - 1]\, \mathbf{w}^{t}$$

$$\mathbf{c}_{neg}^{t+1} = \mathbf{c}_{neg}^{t} - \eta [\sigma(\mathbf{c}_{neg}^{t} \cdot \mathbf{w}^{t})]\, \mathbf{w}^{t}$$

**Interpretation:**
- $\sigma(\mathbf{c}_{pos} \cdot \mathbf{w}) - 1$ is negative, so $\mathbf{c}_{pos}$ moves **towards** $\mathbf{w}$, and $\mathbf{w}$ moves towards $\mathbf{c}_{pos}$.
- $\sigma(\mathbf{c}_{neg} \cdot \mathbf{w})$ is positive, so $\mathbf{c}_{neg}$ moves **away from** $\mathbf{w}$.
- The step is large when the model is wrong and small when it is already right: the same "(prediction − truth) × input" pattern as logistic regression.

---

### CONCEPT-VEC-30 · comparison · Target embeddings vs context embeddings
*Chapter 06_Vector Semantics and Embeddings (slides), p. 80, 90, 92-93*

**Student:** Skip-gram learns two embedding matrices, W and C. What is the difference, and which one do we keep?

Skip-gram with negative sampling learns **two vectors per word**:

- **Target embedding** (matrix $W$): the vector of the word when it is the **target** $w$.
- **Context embedding** (matrix $C$): the vector of the word when it appears as a **context** word $c$.

Each matrix has $|V|$ rows of dimension $d$. They are separate because a word's role as a target differs from its role as a context. Also, with a single matrix, a word would be its own best context ($\mathbf{w} \cdot \mathbf{w}$ is always large), which is not what we want.

**Training:** start both from random $d$-dimensional vectors. For each positive pair, move $\mathbf{w}$ (from $W$) and $\mathbf{c}_{pos}$ (from $C$) towards each other; push $\mathbf{w}$ and the negatives (from $C$) apart.

**After training, two common options:**
- **Add them:** represent word $i$ as $\mathbf{w}_i + \mathbf{c}_i$.
- **Keep only $W$:** throw away $C$ and use $\mathbf{w}_i$.

Either way, the classifier itself is thrown away. Only the embeddings are kept.

The **context window size** $L$ also affects the resulting embeddings, and it is often tuned on a development set.

---

### CONCEPT-VEC-31 · comparison · Small vs large context windows
*Chapter 06_Vector Semantics and Embeddings (slides), p. 95*

**Student:** How does the context window size change what word embeddings capture?

**Small windows (±2 words):** the nearest neighbours are **syntactically similar** words from the **same taxonomy**, i.e. words that could **replace** the target.
- Neighbours of *Hogwarts*: other fictional schools, such as *Sunnydale*, *Evernight*, *Blandings*.

**Large windows (±5 words):** the nearest neighbours are **related words from the same semantic field**, i.e. words that occur in the **same topic**.
- Neighbours of *Hogwarts*: the Harry Potter world, such as *Dumbledore*, *half-blood*, *Malfoy*.

**Why:** with a small window, the context is mostly the immediate grammatical environment ("studied at ___", "the ___ school"), which is shared by words of the same type. With a large window, the context includes the whole topic of the passage, which is shared by words that appear together.

| | Small window | Large window |
|---|---|---|
| Captures | **similarity** (substitutability) | **relatedness** (topic) |
| Neighbours of *Hogwarts* | Sunnydale, Evernight | Dumbledore, Malfoy |

So the window size $L$ is a **hyperparameter**: choose it according to the task, and tune it on a development set.

---

### CONCEPT-VEC-32 · explanation · Analogies with the parallelogram method
*Chapter 06_Vector Semantics and Embeddings (slides), p. 96-99*

**Student:** How do word embeddings solve analogies like 'apple is to tree as grape is to ?'

**The parallelogram model** (Rumelhart and Abrahamson, 1973): the relation between *apple* and *tree* is a **vector offset**, $\textit{tree} - \textit{apple}$. Adding the same offset to *grape* should land near the answer:

$$\textit{tree} - \textit{apple} + \textit{grape} \approx \textit{vine}$$

**General method** for $a : a^* :: b : b^*$:

$$\hat{b}^* = \operatorname{argmin}_{x}\; \text{distance}(x, \; a^* - a + b)$$

i.e. the word whose vector is **closest** to $a^* - a + b$, usually measured with cosine (so equivalently argmax cosine similarity), excluding the three input words. (The slide writes *argmax distance*; it should be argmin distance, or argmax similarity.)

It works with both **sparse** and **dense** embeddings (Turney and Littman, 2005; Mikolov et al., 2013). GloVe space shows clear structure, e.g. a consistent offset from countries to their capitals.

**Caveats:** it only seems to work for **frequent words, small distances and certain relations**: countries and capitals, or grammatical relations such as parts of speech. It fails for many others (Linzen, 2016; Gladkova et al., 2016; Ethayarajh et al., 2019). Understanding analogy in embeddings is still an open research area.

---

### CONCEPT-NN-01 · explanation · The neural unit
*Chapter 07_Neural Networks (slides), p. 5-7*

**Student:** What does a single neural network unit compute?

A neural unit does two things.

**1. A weighted sum of its inputs, plus a bias:**

$$z = \left(\sum_{i=1}^{n} w_i x_i\right) + b = \mathbf{w} \cdot \mathbf{x} + b$$

**2. A non-linear activation function** $f$ applied to $z$:

$$y = a = f(z)$$

With the **sigmoid** as activation, the unit computes

$$y = \sigma(\mathbf{w} \cdot \mathbf{x} + b) = \frac{1}{1 + \exp(-(\mathbf{w} \cdot \mathbf{x} + b))}$$

which is **exactly logistic regression**. A single sigmoid unit is a binary logistic regression classifier.

**Vocabulary:**
- $\mathbf{w}$: the weights, one per input.
- $b$: the bias.
- $z$: the pre-activation (weighted sum).
- $a$ or $y$: the **activation**, i.e. the unit's output, which can be the input to other units.

The unit is only loosely inspired by biological neurons ("this is not in your brain"). Its power comes from connecting many of them in layers, with **non-linear** activations so that the network can represent functions a single linear model cannot.

---

### CONCEPT-NN-02 · explanation · Computing a unit's output: example
*Chapter 07_Neural Networks (slides), p. 9-11*

**Student:** A unit has w = [0.2, 0.3, 0.9] and b = 0.5. What does it output for x = [0.5, 0.6, 0.1] with a sigmoid?

**Step 1: weighted sum plus bias.**

$$\mathbf{w} \cdot \mathbf{x} = 0.2 \times 0.5 + 0.3 \times 0.6 + 0.9 \times 0.1 = 0.10 + 0.18 + 0.09 = 0.37$$

$$z = \mathbf{w} \cdot \mathbf{x} + b = 0.37 + 0.5 = 0.87$$

**Step 2: sigmoid activation.**

$$y = \sigma(0.87) = \frac{1}{1 + e^{-0.87}} = \frac{1}{1 + 0.419} \approx 0.70$$

So the unit outputs **0.70**.

**Interpretation:** if this unit were a classifier, it would give 70% probability to class 1. Inside a larger network, 0.70 is simply this unit's activation, which is passed on as an input to the next layer.

**Notice:** the input $x_3 = 0.1$ has the largest weight (0.9) but contributes little (0.09) because its value is small. A unit's response depends on **weights and inputs together**, not on the weights alone.

---

### CONCEPT-NN-03 · comparison · Sigmoid vs tanh activation
*Chapter 07_Neural Networks (slides), p. 6, 12*

**Student:** What's the difference between the sigmoid and tanh activation functions?

Both are smooth, S-shaped, non-linear functions. They differ in their **output range**.

**Sigmoid:**

$$\sigma(z) = \frac{1}{1 + e^{-z}}, \qquad \text{range } (0, 1)$$

- Natural for **probabilities**, so it is used at the **output** of binary classifiers (logistic regression).
- $\sigma(0) = 0.5$, so its outputs are **not centred on zero**.

**Tanh (hyperbolic tangent):**

$$\tanh(z) = \frac{e^{z} - e^{-z}}{e^{z} + e^{-z}}, \qquad \text{range } (-1, 1)$$

- **Zero-centred**: $\tanh(0) = 0$, and outputs can be negative.
- It is a rescaled sigmoid: $\tanh(z) = 2\sigma(2z) - 1$.
- Usually works **better than the sigmoid in hidden layers**: zero-centred activations make the next layer's gradient updates better balanced.

**Shared weakness: saturation.** For large $|z|$, both curves become flat, so their derivatives are close to 0. Gradients passing through saturated units **vanish**, which slows learning in deep networks. This is one reason **ReLU** became the most common choice for hidden layers.

---

### CONCEPT-NN-04 · comparison · Perceptron vs sigmoid unit
*Chapter 07_Neural Networks (slides), p. 15*

**Student:** What's the difference between a perceptron and a neural unit with a sigmoid activation?

**Perceptron:** a very simple neural unit with a **binary output** and **no non-linear activation function**: it just thresholds the weighted sum.

$$y = \begin{cases} 0 & \text{if } \mathbf{w} \cdot \mathbf{x} + b \le 0 \\ 1 & \text{if } \mathbf{w} \cdot \mathbf{x} + b > 0 \end{cases}$$

**Sigmoid unit:** outputs a **real value** between 0 and 1:

$$y = \sigma(\mathbf{w} \cdot \mathbf{x} + b)$$

| | Perceptron | Sigmoid unit |
|---|---|---|
| Output | 0 or 1 | continuous, in $(0, 1)$ |
| Interpretable as probability | no | yes |
| Differentiable | no (a step function) | yes, everywhere |
| Trainable by gradient descent | no | yes |
| Decision boundary | a line (hyperplane) | the same line, at $\sigma = 0.5$ |

**What they share:** both are **linear classifiers**. The boundary $\mathbf{w} \cdot \mathbf{x} + b = 0$ is a line in 2D, so neither can compute a non-linearly-separable function like XOR on its own.

**Why the difference matters:** the step function's derivative is 0 almost everywhere, so there is no gradient to learn from. Smooth activations allow multi-layer networks to be trained with backpropagation.

---

### CONCEPT-NN-05 · explanation · Building AND and OR with perceptrons
*Chapter 07_Neural Networks (slides), p. 14, 16*

**Student:** How can a perceptron compute AND and OR? Can you give the weights?

Recall the perceptron: output 1 if $w_1 x_1 + w_2 x_2 + b > 0$, else 0.

**AND** (1 only when both inputs are 1): $w_1 = 1$, $w_2 = 1$, $b = -1$.

| $x_1$ | $x_2$ | $x_1 + x_2 - 1$ | $y$ |
|---|---|---|---|
| 0 | 0 | −1 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | **1** |

**OR** (1 when at least one input is 1): $w_1 = 1$, $w_2 = 1$, $b = 0$.

| $x_1$ | $x_2$ | $x_1 + x_2$ | $y$ |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | **1** |
| 1 | 0 | 1 | **1** |
| 1 | 1 | 2 | **1** |

(Remember $\le 0$ gives 0, so $z = 0$ outputs 0.)

**Why these work:** in both cases, a **single straight line** separates the inputs labelled 1 from those labelled 0. The bias shifts the line: $b = -1$ requires both inputs to be on, $b = 0$ needs only one.

The question Minsky and Papert (1969) raised: can such simple units compute *every* simple logical function? XOR shows they cannot.

---

### CONCEPT-NN-06 · explanation · The XOR problem
*Chapter 07_Neural Networks (slides), p. 17-19*

**Student:** Why can't a single perceptron compute XOR?

**XOR** outputs 1 when exactly one input is 1:

| $x_1$ | $x_2$ | XOR |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

**A perceptron is a linear classifier.** For two inputs, its decision boundary

$$w_1 x_1 + w_2 x_2 + b = 0, \quad \text{i.e.} \quad x_2 = \left(-\frac{w_1}{w_2}\right) x_1 + \left(-\frac{b}{w_2}\right)$$

is a **straight line**: inputs on one side get 0, inputs on the other side get 1.

**XOR is not linearly separable.** Plot the four points: the 1s are at $(0,1)$ and $(1,0)$, on one diagonal, and the 0s at $(0,0)$ and $(1,1)$, on the other. No single straight line puts both 1s on one side and both 0s on the other. Any line that separates $(0,1)$ from $(0,0)$ also puts $(1,1)$ on the wrong side, or $(1,0)$.

**Historical importance:** Minsky and Papert (1969) pointed this out, and it contributed to reduced interest in neural networks for years.

**The solution:** a **layered network**, which XOR can be computed by.

---

### CONCEPT-NN-07 · explanation · Solving XOR with a hidden layer
*Chapter 07_Neural Networks (slides), p. 20-21*

**Student:** How does a two-layer network compute XOR?

A **hidden layer** transforms the input into a new representation in which the problem becomes linearly separable.

A classic solution with ReLU hidden units:

$$h_1 = \text{ReLU}(x_1 + x_2), \qquad h_2 = \text{ReLU}(x_1 + x_2 - 1), \qquad y = h_1 - 2h_2$$

| $x_1$ | $x_2$ | $h_1$ | $h_2$ | $y$ |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | **1** |
| 1 | 0 | 1 | 0 | **1** |
| 1 | 1 | 2 | 1 | 0 |

**What happened:** in the original $x$ space, $(0,1)$ and $(1,0)$ are on one diagonal and can't be separated from the others by a line. In the **hidden $h$ space**, both map to the **same point** $(1, 0)$, while $(0,0)$ maps to $(0,0)$ and $(1,1)$ to $(2,1)$. Now one line separates the 1s from the 0s.

**The general lesson:** hidden layers **learn new representations** of the input. Here the weights were chosen by hand, but in practice they are **learned** by backpropagation. This idea, learning useful intermediate representations, is the real power of deep learning.

---

### CONCEPT-NN-08 · explanation · Feedforward neural networks
*Chapter 07_Neural Networks (slides), p. 23-25, 27-30*

**Student:** What is a feedforward neural network, and what are its layers?

A **feedforward network** is a multi-layer network in which units are connected **without cycles**: the outputs of each layer feed only into the next layer. For historical reasons it is also called a **multi-layer perceptron (MLP)**, although its units are not perceptrons.

**Typical structure (a 2-layer network):**
- **input layer** $\mathbf{x}$ (not counted as a layer),
- **hidden layer** $\mathbf{h}$: units with a non-linear activation (sigmoid, tanh, ReLU),
- **output layer**: a single sigmoid node for binary output, or a **softmax** over several nodes for multi-class output.

Layers are usually **fully connected**: every unit in one layer is connected to every unit in the next.

**Counting layers:** the input layer is not counted, so a network with one hidden layer and one output layer is a **2-layer network**.

**Computation:** each layer multiplies its input by a weight matrix, adds a bias and applies an activation: $\mathbf{h} = g(W\mathbf{x} + \mathbf{b})$, then $\mathbf{z} = U\mathbf{h}$ and $\hat{\mathbf{y}} = \text{softmax}(\mathbf{z})$ (or a sigmoid for one output).

**Why hidden layers:** the hidden units let the model combine the inputs **non-linearly** before the final classification, which is what lets it solve problems like XOR.

---

### CONCEPT-NN-09 · explanation · Multi-layer notation
*Chapter 07_Neural Networks (slides), p. 31-32*

**Student:** What does the notation z[1] = W[1] a[0] + b[1] mean in multi-layer networks?

Superscripts in square brackets give the **layer number**.

For a 2-layer network with input $\mathbf{x} = a^{[0]}$:

$$z^{[1]} = W^{[1]} a^{[0]} + b^{[1]}, \qquad a^{[1]} = g^{[1]}(z^{[1]})$$

$$z^{[2]} = W^{[2]} a^{[1]} + b^{[2]}, \qquad a^{[2]} = g^{[2]}(z^{[2]}), \qquad \hat{y} = a^{[2]}$$

- $W^{[i]}$: the weight matrix of layer $i$. Row $j$ holds the weights of unit $j$.
- $b^{[i]}$: the bias vector of layer $i$.
- $z^{[i]}$: the vector of weighted sums (pre-activations).
- $g^{[i]}$: the activation function of layer $i$, e.g. ReLU for hidden layers, sigmoid or softmax at the output.
- $a^{[i]}$: the activations (outputs) of layer $i$, which are the inputs of layer $i+1$.

**General $n$-layer network:**

```
for i in 1..n:
    z[i] = W[i] a[i-1] + b[i]
    a[i] = g[i](z[i])
y_hat = a[n]
```

Each layer is just "multiply by a matrix, add a bias, apply a function". This uniform structure makes networks easy to stack and to compute efficiently with matrix operations.

---

### CONCEPT-NN-10 · explanation · Replacing the bias with a dummy input
*Chapter 07_Neural Networks (slides), p. 33-35*

**Student:** What does it mean to replace the bias unit with a dummy node a0 = 1?

It is **just a notational change** that removes the separate bias term.

**Before:**

$$\mathbf{h} = \sigma(W\mathbf{x} + \mathbf{b}), \qquad h_j = \sigma\left(\sum_{i=1}^{n_0} W_{ji} x_i + b_j\right)$$

**The trick:**
1. Add a dummy node $a_0 = 1$ to each layer: the input becomes $\mathbf{x} = [x_0, x_1, \dots, x_{n_0}]$ with $x_0 = 1$.
2. The weight on that dummy input, $W_{j0}$, plays the role of the bias $b_j$.
3. Do the same for every layer: $a_0^{[1]} = 1$, $a_0^{[2]} = 1$, ...

**After:**

$$\mathbf{h} = \sigma(W\mathbf{x}), \qquad h_j = \sigma\left(\sum_{i=0}^{n_0} W_{ji} x_i\right)$$

The sum now starts at $i = 0$, and $W_{j0} \cdot 1 = b_j$.

**Why do it:** equations and code become shorter, since every layer is a single matrix multiplication followed by an activation. The bias is still there and is still learned like any other weight. Nothing about the model changes.

---

### CONCEPT-NN-11 · comparison · Hand-built features vs learned representations
*Chapter 07_Neural Networks (slides), p. 38-42*

**Student:** For sentiment analysis with a neural network, what's the difference between using hand-built features and using learned embeddings?

**Hand-built features**
- Use exactly the logistic-regression features: positive and negative lexicon counts, "contains *no*", pronoun count, "contains !", log of word count.
- Feed them into a feedforward network with a hidden layer, then a sigmoid or softmax output.
- The hidden layer allows **non-linear interactions** between features, which may improve on logistic regression (or not).
- The quality of the model is limited by **the features a human thought of**.

**Learned representations (representation learning)**
- Feed the network **word embeddings** (word2vec, GloVe) instead of engineered features.
- The network learns from data which aspects of the words matter.
- The slides call this **the real power of deep learning**: features are **learned from the data**, not human-engineered.

| | Hand-built | Learned embeddings |
|---|---|---|
| Who designs the features | a human | the training process |
| Generalises to unseen words | only through lexicons | yes, via similar embeddings |
| Needs | domain expertise | data and compute |

**Pretraining:** using embeddings learned by another algorithm on a large corpus (word2vec, GloVe, or contextual embeddings later) is one of the central ideas of deep learning.

---

### CONCEPT-NN-12 · comparison · Padding vs pooling for variable-length input
*Chapter 07_Neural Networks (slides), p. 43*

**Student:** Texts have different lengths but a feedforward network needs a fixed-size input. What are the options?

**Option 1: fix the length (padding and truncation).**
- Set the input length to that of the **longest** document in training.
- **Pad** shorter documents with zero embeddings.
- **Truncate** longer documents met at test time.
- **Pros:** keeps each word in its own position, so some order information survives.
- **Cons:** the input is very large ($n_{max} \times d$), most of it padding for short texts. Long texts lose their end. The same word at different positions uses different weights.

**Option 2: pooling.** Combine the $n$ word embeddings $e(w_1), \dots, e(w_n)$, each of dimension $d$, into **one** $d$-dimensional vector:
- **sum** the embeddings,
- take the **mean**: $\mathbf{x}_{mean} = \frac{1}{n} \sum_{i=1}^{n} e(w_i)$,
- take the **element-wise max**.

- **Pros:** fixed size $d$ regardless of length; simple; works for any length.
- **Cons:** **word order is lost**, like a bag of words.

| | Padding | Pooling |
|---|---|---|
| Input size | $n_{max} \times d$ | $d$ |
| Word order | partially kept | lost |
| Arbitrary lengths | truncated | yes |

These are simple solutions. More sophisticated ones are RNNs (Chapter 8) and transformers (Chapter 9), which process sequences of any length directly.

---

### CONCEPT-NN-13 · comparison · Mean pooling vs max pooling
*Chapter 07_Neural Networks (slides), p. 43*

**Student:** What's the difference between mean pooling and max pooling of word embeddings?

Both turn $n$ embeddings of dimension $d$ into one $d$-dimensional vector.

**Mean pooling:** average each dimension over the words:

$$\mathbf{x}_{mean} = \frac{1}{n} \sum_{i=1}^{n} e(w_i)$$

- Every word contributes **equally**.
- Represents the **overall content** of the text.
- A strong word can be **diluted** in a long text full of neutral words.

**Max pooling:** take, in each dimension, the **largest value** among the words:

$$\mathbf{x}_{max}[j] = \max_{i} \; e(w_i)[j]$$

- Each dimension keeps its **strongest signal**, possibly from a different word for each dimension.
- Good at detecting whether **some** word with a given property is present, whatever the text length.
- Ignores how many words share that property.

**Sum pooling** is like mean pooling without dividing by $n$, so longer texts get larger vectors.

**Example:** for sentiment in a long review with a single *brilliant*, max pooling preserves the strong positive dimensions of *brilliant*, while mean pooling averages them with dozens of neutral words. Mean pooling is the variant used in the slides' classifier. All three ignore word order.

---

### CONCEPT-NN-14 · explanation · Feedforward classifier with pooled embeddings
*Chapter 07_Neural Networks (slides), p. 44-45*

**Student:** What are the equations of a feedforward sentiment classifier that uses mean-pooled embeddings?

For one input text $w_1, \dots, w_n$, with 3 output classes (positive, negative, neutral):

```
x = mean(e(w_1), ..., e(w_n))     # pooling: one d-dim vector
h = sigma(W x + b)                # hidden layer
z = U h                           # output scores, one per class
y_hat = softmax(z)                # probability distribution over classes
```

**Shapes**, with $d$ the embedding size, $d_h$ the hidden size and $d_o = 3$ classes:
- $\mathbf{x}$: $d \times 1$
- $W$: $d_h \times d$, so $\mathbf{h}$ is $d_h \times 1$
- $U$: $d_o \times d_h$, so $\mathbf{z}$ and $\hat{\mathbf{y}}$ are $d_o \times 1$

**What each part does:**
- The **embeddings** $e(w_i)$ carry word meaning, and can be pretrained (word2vec, GloVe).
- **Mean pooling** turns a text of any length into a fixed-size vector.
- The **hidden layer** combines embedding dimensions non-linearly.
- **Softmax** turns the scores into class probabilities; the prediction is the argmax.

Training uses cross-entropy loss and backpropagation. It updates $W$, $b$ and $U$, and optionally the embeddings themselves.

---

### CONCEPT-NN-15 · explanation · Processing a whole batch with matrices
*Chapter 07_Neural Networks (slides), p. 46-47*

**Student:** How do we classify a whole test set at once with a feedforward network? What are the matrix shapes?

Instead of looping over examples, **pack them into a matrix** and use matrix multiplication.

**Input:** $X$ of shape $[m \times d]$: **row $i$** is the pooled embedding of example $x^{(i)}$.

**Equations:**

$$H = \sigma(X W^{\top} + \mathbf{b}), \qquad Z = H U^{\top}, \qquad \hat{Y} = \text{softmax}(Z)$$

(The slides write $Z = UH$; with examples stored as rows, $U$ must likewise be transposed so the shapes match.)

**Shapes:**
- $W$ is $[d_h \times d]$, so it is **transposed**: $X W^{\top}$ is $[m \times d]\,[d \times d_h] = [m \times d_h]$.
- The bias $\mathbf{b}$ is $[1 \times d_h]$ and is **replicated** (broadcast) to $[m \times d_h]$.
- $U$ is $[d_o \times d_h]$, so $H U^{\top}$ is $[m \times d_o]$.
- $\hat{Y}$ is $[m \times d_o]$: one probability distribution per row, e.g. $[m \times 3]$ for three sentiment classes. Softmax is applied **row by row**.

**Why:** one big matrix product is far faster than $m$ small ones, especially on GPUs. The same shape reasoning is needed when debugging PyTorch code: most errors are mismatched dimensions or a missing transpose.

---

### CONCEPT-NN-16 · comparison · N-gram language models vs neural language models
*Chapter 07_Neural Networks (slides), p. 49-50*

**Student:** How do neural language models compare with N-gram language models?

**Neural language models can:**
- **handle much longer histories**,
- **generalise better over contexts of similar words**, through embeddings,
- **predict words more accurately**.

**But neural LMs are:**
- **much more complex**,
- **slower and need more energy** to train,
- **less interpretable**: an N-gram probability is a ratio of counts you can inspect; a neural prediction comes from millions of weights.

| | N-gram LM | Neural LM |
|---|---|---|
| Word representation | identity (a count-table entry) | embedding vector |
| Unseen word combinations | zero count, so smoothing or backoff is needed | similar contexts give similar predictions |
| History length | fixed, short ($N-1$ words) | longer (fixed window for a FF LM; much more for RNNs and transformers) |
| Training | counting | gradient descent |
| Interpretability | high | low |

Neural LMs far outperform N-gram LMs. State-of-the-art ones are transformers, but even **simple feedforward neural LMs** do almost as well. Still, **for some smaller tasks N-gram LMs remain the right tool**: when data or compute is limited, or transparency matters.

---

### CONCEPT-NN-17 · explanation · Feedforward neural language model
*Chapter 07_Neural Networks (slides), p. 51-53*

**Student:** How does a feedforward neural language model deal with histories of arbitrary length?

**Task:** at each time step $t$, predict the probability of the next word $w_t$ given the previous words $w_{t-1}, w_{t-2}, w_{t-3}, \dots$

**Problem:** the history has **arbitrary length**, but a feedforward network needs a **fixed-size input**.

**Solution: a sliding window of fixed length**, i.e. the same Markov approximation as N-grams:

$$P(w_t \mid w_{1:t-1}) \approx P(w_t \mid w_{t-N+1:t-1})$$

The network looks only at the $N-1$ previous words. For a 4-gram-style model, it estimates

$$P(w_t = i \mid w_{t-3}, w_{t-2}, w_{t-1})$$

**Input:** a representation of those previous words. **Output:** a **probability distribution over the whole vocabulary** (a softmax with $|V|$ outputs).

**The key difference from an N-gram LM:** the context words are represented by their **embeddings**, not by their identities. So although the window is the same size, the model can **generalise to unseen contexts** that resemble seen ones. That is the main reason it outperforms an N-gram model with the same $N$.

---

### CONCEPT-NN-18 · explanation · Why neural LMs generalise better
*Chapter 07_Neural Networks (slides), p. 54*

**Student:** Why can a neural language model predict 'fed' after 'the dog gets' when it only saw 'the cat gets fed' in training?

**Training data:** "I have to make sure that the **cat** gets fed." The model has **never seen** "dog gets fed".

**Test:** "I forgot to make sure that the **dog** gets \_\_\_"

**N-gram LM:** it predicts from **counts of exact word sequences**. The trigram "dog gets fed" has count 0, so it has no evidence for *fed* in this context. Smoothing or backoff can only give *fed* a small generic probability.

**Neural LM:** it represents the context words by **embeddings**. *Cat* and *dog* occur in similar contexts in large corpora (pets, feeding, owners), so their embeddings are **close**. The network computes a function of the embedding values:
- the context "the cat gets" taught it to give *fed* a high probability,
- the context "the dog gets" produces a **similar input vector**,
- so the output is similar, and *fed* again gets a high probability.

**In general:** knowledge learned about one word **transfers to similar words**. N-gram models treat every word as an unrelated symbol and cannot share evidence. This is the same advantage embeddings give in classification: generalising to similar but unseen inputs.

---

### CONCEPT-NN-19 · explanation · Embedding lookup in a neural LM
*Chapter 07_Neural Networks (slides), p. 55-56, 59*

**Student:** In a feedforward neural LM, how is a context word turned into its embedding with the matrix E?

**1. One-hot vectors.** Each of the $N-1$ previous words is represented as a **one-hot vector** $\mathbf{x}_i$ of length $|V|$: all zeros except a 1 at the word's index.

**2. The embedding matrix $E$.** $E$ has **one column per vocabulary word**, each a $d$-dimensional embedding, so $E$ has shape $d \times |V|$.

**3. Multiplying selects a column.** Because $\mathbf{x}_i$ has a single 1 at position $i$:

$$E\mathbf{x}_i = \mathbf{e}_i$$

which is exactly **column $i$ of $E$**: the embedding of word $i$. In practice, implementations do a direct **lookup** by index instead of the multiplication.

**4. Concatenate.** With 3 context words, the three embeddings are concatenated into the **embedding layer**:

$$\mathbf{e} = [E\mathbf{x}_{t-3};\; E\mathbf{x}_{t-2};\; E\mathbf{x}_{t-1}]$$

of size $3d \times 1$.

**Example from the slides:** for "...**for** all the..." the word *for* has index 35. Its one-hot vector times $E$ gives column 35, the first $d$ entries of the embedding layer.

**The same $E$ is shared** by all positions in the window. It can be pretrained or learned along with the rest of the network.

---

### CONCEPT-NN-20 · explanation · Forward pass of a feedforward neural LM
*Chapter 07_Neural Networks (slides), p. 57-61*

**Student:** What are the full forward equations of a feedforward neural language model with a window of 3 words?

**Forward inference:** given the input, run the network to produce a probability distribution over the possible next words.

Given one-hot vectors $\mathbf{x}_{t-3}, \mathbf{x}_{t-2}, \mathbf{x}_{t-1}$:

$$\mathbf{e} = [E\mathbf{x}_{t-3};\; E\mathbf{x}_{t-2};\; E\mathbf{x}_{t-1}] \qquad \text{(embedding layer)}$$

$$\mathbf{h} = \sigma(W\mathbf{e} + \mathbf{b}) \qquad \text{(hidden layer; ReLU or another activation is also used)}$$

$$\mathbf{z} = U\mathbf{h} \qquad \text{(one score per vocabulary word)}$$

$$\hat{\mathbf{y}} = \text{softmax}(\mathbf{z}) \qquad \text{(probability distribution over } V\text{)}$$

**Shapes:** $E$ is $d \times |V|$, $\mathbf{e}$ is $3d \times 1$, $W$ is $d_h \times 3d$, $\mathbf{h}$ is $d_h \times 1$, $U$ is $|V| \times d_h$, and $\hat{\mathbf{y}}$ is $|V| \times 1$.

**Reading the output:** node $i$ of $\hat{\mathbf{y}}$ estimates

$$P(w_t = V_i \mid w_{t-3}, w_{t-2}, w_{t-1})$$

In the slides' example, output node 42 gives the probability that the next word is *fish*, word 42 of the vocabulary.

The **output layer is large**: one unit per vocabulary word, so computing the softmax is often the most expensive part.

---

### CONCEPT-NN-21 · comparison · Forward pass vs backward pass
*Chapter 07_Neural Networks (slides), p. 63-64*

**Student:** When training a neural network, what happens in the forward pass and what happens in the backward pass?

For every training example $(x, y)$, training alternates two passes.

**Forward pass:** compute the prediction.
- Feed $x$ through the network layer by layer: weighted sums, activations, output.
- Get the estimate $\hat{y}$ and compute the **loss** $L(\hat{y}, y)$ against the true label.
- Intermediate values ($z$ and $a$ of each layer) are **stored**, because the backward pass needs them.

**Backward pass:** compute how to change each weight.
- For every **output node**: compute the loss, and for each weight from the hidden layer to the output, compute its gradient and update it.
- For every **hidden node**: assess **how much blame it deserves** for the current answer, i.e. how much it contributed to the error. Then update each weight from the input layer to that hidden node.
- Gradients flow **from the loss back towards the input**, using the chain rule.

| | Forward | Backward |
|---|---|---|
| Direction | input → output | output → input |
| Computes | activations, $\hat{y}$, loss | gradients $\partial L / \partial w$ |
| Used at test time | yes | no |

The hard part is the backward pass for **hidden** weights: the loss is computed only at the output. **Backpropagation** solves this.

---

### CONCEPT-NN-22 · explanation · The chain rule for neural network gradients
*Chapter 07_Neural Networks (slides), p. 67, 76*

**Student:** How does the chain rule let us compute the derivative of the loss with respect to a weight?

**The chain rule** gives the derivative of a composition of functions.

If $f(x) = u(v(x))$:

$$\frac{df}{dx} = \frac{du}{dv} \cdot \frac{dv}{dx}$$

And for longer chains, $f(x) = u(v(w(x)))$:

$$\frac{df}{dx} = \frac{du}{dv} \cdot \frac{dv}{dw} \cdot \frac{dw}{dx}$$

**For a single unit**, the loss depends on a weight $w_i$ through a chain: $w_i \to z = \mathbf{w} \cdot \mathbf{x} + b \to y = \sigma(z) \to L(y)$. So

$$\frac{\partial L}{\partial w_i} = \underbrace{\frac{\partial L}{\partial y}}_{\text{derivative of the loss}} \cdot \underbrace{\frac{\partial y}{\partial z}}_{\text{derivative of the activation}} \cdot \underbrace{\frac{\partial z}{\partial w_i}}_{\text{derivative of the weighted sum}}$$

Each factor is simple:
- $\frac{\partial z}{\partial w_i} = x_i$,
- $\frac{\partial y}{\partial z} = \sigma(z)(1 - \sigma(z))$ for a sigmoid,
- $\frac{\partial L}{\partial y}$ depends on the loss.

For cross-entropy with a sigmoid, the product simplifies to $(\hat{y} - y)\, x_i$, the logistic regression gradient. **Deeper networks** simply have longer chains, which **computation graphs** organise systematically.

---

### CONCEPT-NN-23 · explanation · Computation graphs
*Chapter 07_Neural Networks (slides), p. 70-73*

**Student:** What is a computation graph, and why do we need one to train neural networks?

**The problem:** training needs the derivative of the loss with respect to **every weight in every layer**, but the loss is computed **only at the very end** of the network.

**The solution:** **error backpropagation** (Rumelhart, Hinton and Williams, 1986), a special case of **backward differentiation**, which relies on **computation graphs**.

**A computation graph** represents the process of computing an expression as a graph:
- **nodes** are operations (or input variables),
- **edges** carry the intermediate values.

**Example:** $L(a, b, c) = c(a + 2b)$ is broken into steps:

$$d = 2 \cdot b, \qquad e = a + d, \qquad L = c \cdot e$$

**Forward pass:** compute the nodes from left to right. With $a = 3$, $b = 1$, $c = -2$: $d = 2$, $e = 5$, $L = -10$.

**Why it helps:** every node is a **simple operation whose local derivative is known** (for a product, the derivative with respect to one factor is the other factor). The graph tells us how to chain these local derivatives together to get $\partial L / \partial a$, $\partial L / \partial b$, $\partial L / \partial c$. A neural network is just a very large computation graph.

---

### CONCEPT-NN-24 · explanation · Backward differentiation: worked example
*Chapter 07_Neural Networks (slides), p. 75-78*

**Student:** For L = c(a + 2b), how do we compute the derivatives of L with respect to a, b and c by backward differentiation?

**Graph:** $d = 2b$, $e = a + d$, $L = c \cdot e$. Take $a = 3$, $b = 1$, $c = -2$, so $d = 2$, $e = 5$, $L = -10$.

**Local derivatives** of each node:
- $L = c \cdot e$: $\frac{\partial L}{\partial e} = c$, $\frac{\partial L}{\partial c} = e$
- $e = a + d$: $\frac{\partial e}{\partial a} = 1$, $\frac{\partial e}{\partial d} = 1$
- $d = 2b$: $\frac{\partial d}{\partial b} = 2$

**Backward pass:** start at $L$ and multiply local derivatives along the path back to each input (chain rule):

$$\frac{\partial L}{\partial c} = e = 5$$

$$\frac{\partial L}{\partial a} = \frac{\partial L}{\partial e} \cdot \frac{\partial e}{\partial a} = c \cdot 1 = -2$$

$$\frac{\partial L}{\partial b} = \frac{\partial L}{\partial e} \cdot \frac{\partial e}{\partial d} \cdot \frac{\partial d}{\partial b} = c \cdot 1 \cdot 2 = -4$$

**Check:** $L = ca + 2cb$, so directly $\partial L/\partial a = c = -2$ and $\partial L/\partial b = 2c = -4$. ✓

**Key point:** $\frac{\partial L}{\partial e}$ is computed **once** and reused for both $a$ and $b$. In a network, gradients for a layer reuse the gradients already computed for the layer above, so all derivatives cost about as much as one forward pass.

---

### CONCEPT-NN-25 · comparison · Derivative of sigmoid vs derivative of ReLU
*Chapter 07_Neural Networks (slides), p. 82*

**Student:** What are the derivatives of the sigmoid and ReLU activations, and why does the difference matter for training?

**Sigmoid:**

$$\frac{d\sigma(z)}{dz} = \sigma(z)\,(1 - \sigma(z))$$

- Maximum value **0.25**, at $z = 0$.
- Close to **0** when $z$ is large positive or negative (the unit is **saturated**).

**ReLU:** $\text{ReLU}(z) = \max(0, z)$.

$$\frac{d\,\text{ReLU}(z)}{dz} = \begin{cases} 0 & z < 0 \\ 1 & z \ge 0 \end{cases}$$

(At exactly $z = 0$ the derivative is undefined; by convention it is set to 1, as on the slide, or to 0.)

| | Sigmoid | ReLU |
|---|---|---|
| Derivative range | $(0, 0.25]$ | 0 or 1 |
| Active region | shrinks the gradient | passes it **unchanged** |
| Inactive region | small but non-zero | exactly 0 |
| Cost | needs an exponential | a comparison |

**Why it matters:** backpropagation **multiplies** one activation derivative per layer. With sigmoids, each factor is at most 0.25, so gradients for early layers **shrink exponentially** with depth (vanishing gradients). With ReLU, active units multiply by 1, so gradients pass through intact. The cost is that units stuck at $z < 0$ get no gradient at all.

---

### CONCEPT-NN-26 · explanation · Gradient of cross-entropy with a sigmoid output
*Chapter 07_Neural Networks (slides), p. 84*

**Student:** In backpropagation for a sigmoid output with cross-entropy loss, how do we get dL/dz = a − y?

Write $a = a^{[2]} = \sigma(z)$ for the output and $z = z^{[2]}$ for its weighted sum. The loss is

$$L(a, y) = -\big(y \log a + (1 - y)\log(1 - a)\big)$$

**Chain rule:**

$$\frac{\partial L}{\partial z} = \frac{\partial L}{\partial a} \cdot \frac{\partial a}{\partial z}$$

**Derivative of the loss with respect to $a$:**

$$\frac{\partial L}{\partial a} = -\left(y \cdot \frac{1}{a} + (1 - y) \cdot \frac{1}{1 - a} \cdot (-1)\right) = -\left(\frac{y}{a} + \frac{y - 1}{1 - a}\right)$$

**Derivative of the sigmoid:**

$$\frac{\partial a}{\partial z} = a(1 - a)$$

**Multiply:**

$$\frac{\partial L}{\partial z} = -\left(\frac{y}{a} + \frac{y - 1}{1 - a}\right) a(1 - a) = -\big(y(1 - a) + (y - 1)a\big) = -(y - a) = a - y$$

**Result:** the error signal at the output is just **prediction minus truth**. Everything else in the backward pass starts from this value: $\frac{\partial L}{\partial W^{[2]}} = (a - y)\, a^{[1]}$, and then the gradient continues back through $W^{[2]}$ and the hidden ReLU into the first layer.

---

### CONCEPT-NN-27 · explanation · Why backpropagation is needed
*Chapter 07_Neural Networks (slides), p. 68, 85*

**Student:** The logistic regression gradient only updates the last layer. How do we get gradients for earlier layers in a deep network?

**The issue:** the logistic regression derivative $\frac{\partial L}{\partial w_j} = (\hat{y} - y)\, x_j$ only gives updates for **one weight layer, the last one**, whose inputs we know directly. Deeper networks raise new questions:
- The loss is computed **only at the very end**. How much does a weight in the first layer affect it?
- There are **many layers** and possibly **different activation functions** in each.

**The solution: backward differentiation (backpropagation).**
1. Represent the network as a **computation graph**.
2. Know the local derivative of every function in it: weighted sums, ReLU, sigmoid, softmax, loss.
3. Starting from the loss, apply the **chain rule** backwards, node by node, reusing each computed gradient for everything below it.

Given the graph and the local derivatives, the derivative of the loss with respect to **any** early weight can be computed **automatically**.

**In practice:** frameworks like PyTorch build the computation graph during the forward pass and run backpropagation with one call (`loss.backward()`). You define the forward computation; the gradients come for free.

This is what makes training networks with many layers feasible.

---

### CONCEPT-RNN-01 · comparison · Fixed windows vs recurrence for time
*Chapter 08_RNNs-LSTMs (slides), p. 3-4*

**Student:** How is the way an RNN handles time different from a feedforward network with a sliding window?

Language is **inherently temporal**: a sequence of events over time.

**Feedforward network with a sliding window**
- Assumes **simultaneous access** to its whole input.
- Models time only crudely: take a **fixed-size window** of words (e.g. the previous 3) and slide it over the input.
- Anything **outside the window is invisible**. The window size is an arbitrary limit.

**Recurrent neural network (RNN)**
- Processes the input **one element at a time**, in order.
- Represents the prior context in its **recurrent connections**: the hidden state from the previous step is an input to the current step.
- **No fixed-size window**: the decision at time $t$ can depend on information from hundreds of words earlier.

| | FF with window | RNN |
|---|---|---|
| Context | last $N-1$ words only | in principle, everything so far |
| Input size | fixed | any sequence length |
| Order inside the context | by position in the window | by processing order |

**Definition:** an RNN is any network that contains a **cycle** in its connections, so that the value of some unit depends, directly or indirectly, on its own earlier outputs.

---

### CONCEPT-RNN-02 · explanation · The simple recurrent network
*Chapter 08_RNNs-LSTMs (slides), p. 5-7*

**Student:** What are the equations of a simple RNN, and what does the hidden state represent?

In a simple RNN (an Elman network), the hidden layer has a **recurrent connection**: its input includes its own value from the previous time step.

$$\mathbf{h}_t = g(U\mathbf{h}_{t-1} + W\mathbf{x}_t)$$

$$\mathbf{y}_t = f(V\mathbf{h}_t)$$

- $\mathbf{x}_t$: the input at time $t$.
- $\mathbf{h}_{t-1}$: the hidden state from the previous step.
- $W$: weights from input to hidden; $U$: weights from the previous hidden state to the current one; $V$: weights from hidden to output.
- $g$: an activation such as tanh or ReLU; $f$: usually a softmax.

**The hidden state as memory.** $\mathbf{h}_{t-1}$ encodes everything processed so far, so it acts as a **memory or context**. Decisions at time $t$ can use information from earlier. There is **no fixed-length limit**: the context in $\mathbf{h}_{t-1}$ can in principle extend back to the start of the sequence.

**Weights are shared across time.** The same $U$, $V$, $W$ are used at every step; only the values of $\mathbf{h}$ and $\mathbf{y}$ change. So the number of parameters does not grow with the sequence length.

Once $\mathbf{h}_t$ is computed, the output is computed exactly as in a feedforward network.

---

### CONCEPT-RNN-03 · explanation · Forward inference in an RNN
*Chapter 08_RNNs-LSTMs (slides), p. 6-8*

**Student:** How does forward inference work in an RNN over a whole sequence?

**Forward inference** maps a sequence of inputs to a sequence of outputs. It is nearly identical to a feedforward network, applied **one time step at a time**:

```
function FORWARD_RNN(x, network):
    h_0 = 0
    for t in 1..length(x):
        h_t = g(U h_{t-1} + W x_t)
        y_t = f(V h_t)
    return y
```

- Start from an initial hidden state $\mathbf{h}_0$, usually a zero vector.
- At each step, combine the **current input** $\mathbf{x}_t$ with the **previous hidden state** $\mathbf{h}_{t-1}$.
- Produce an output $\mathbf{y}_t$ from the new hidden state.

**Key properties:**
- The **same matrices** $U$, $V$, $W$ are used at every step.
- The computation is **sequential**: $\mathbf{h}_t$ cannot be computed before $\mathbf{h}_{t-1}$. This makes RNNs slow to run on long sequences and hard to parallelise across time, a limitation transformers later remove.
- The output at step $t$ depends on **all inputs up to $t$**, through the chain of hidden states.

---

### CONCEPT-RNN-04 · explanation · Training RNNs by unrolling
*Chapter 08_RNNs-LSTMs (slides), p. 9*

**Student:** How do we train an RNN if the network has a cycle? Doesn't backpropagation need an acyclic graph?

**The trick: unroll the network in time.**

For a specific input sequence of length $n$, draw a **copy of the network for each time step**, and connect the hidden layer of step $t-1$ to the hidden layer of step $t$:

$$\mathbf{x}_1 \to \mathbf{h}_1 \to \mathbf{h}_2 \to \dots \to \mathbf{h}_n$$

with each $\mathbf{h}_t$ also receiving $\mathbf{x}_t$ and producing $\mathbf{y}_t$.

**Result:** an ordinary **feedforward computation graph** with no explicit recurrence. The copies **share** the same weights $U$, $V$, $W$.

**Training:** run forward inference over the unrolled graph, compute the loss (summed over the time steps that have outputs), and run **ordinary backpropagation**. Because the weights are shared, the gradient for $U$ (for example) is the **sum** of its gradients from all time steps. This is called **backpropagation through time**.

With modern frameworks and enough computing resources, **no specialised training algorithm is needed**: the framework builds the unrolled graph for each input and differentiates it automatically.

For very long sequences, the unrolled graph is often cut into shorter segments to save memory.

---

### CONCEPT-RNN-05 · comparison · Context in N-gram, feedforward and RNN language models
*Chapter 08_RNNs-LSTMs (slides), p. 11-12*

**Student:** How much context does an RNN language model use compared with N-gram and feedforward language models?

All three estimate $P(w_t \mid \text{history})$ and combine these with the chain rule:

$$P(w_{1:n}) = \prod_{i=1}^{n} P(w_i \mid w_{<i})$$

They differ in **how much history** they can use.

| Model | Context used | Why |
|---|---|---|
| N-gram LM | the $n-1$ previous words | counts of exact $n$-word sequences |
| Feedforward neural LM | the window size (e.g. 3 words) | fixed-size input layer |
| RNN LM | **all** preceding words, in principle | the hidden state summarises the whole prefix |

**RNN LMs don't have the limited-context problem.** They process the text one word at a time and predict the next word from the **current word** and the **previous hidden state**, which can represent information about everything before.

**"In principle"** matters: in practice the information in a simple RNN's hidden state tends to be fairly **local**, dominated by the most recent words, because of vanishing gradients. LSTMs, and later transformers, use long-range context much better.

The neural models also represent words by **embeddings**, so they generalise to unseen contexts, unlike N-grams.

---

### CONCEPT-RNN-06 · explanation · RNN language model equations
*Chapter 08_RNNs-LSTMs (slides), p. 13-15*

**Student:** What are the equations of an RNN language model, and how do we get the probability of a sentence?

**Input:** words as one-hot vectors $\mathbf{x}_t$ of size $|V| \times 1$.

**At each time step $t$:**

$$\mathbf{e}_t = E\mathbf{x}_t \qquad \text{(embedding lookup)}$$

$$\mathbf{h}_t = g(U\mathbf{h}_{t-1} + W\mathbf{e}_t) \qquad \text{(new hidden state)}$$

$$\mathbf{y}_t = \text{softmax}(V\mathbf{h}_t) \qquad \text{(distribution over the vocabulary)}$$

**Shapes:** $E$ is $d \times |V|$, $\mathbf{e}_t$ is $d \times 1$, $W$ is $d_h \times d$, $U$ is $d_h \times d_h$, $\mathbf{h}_t$ is $d_h \times 1$, $V$ is $|V| \times d_h$.

$V\mathbf{h}_t$ is a set of **scores over the vocabulary** given the evidence in $\mathbf{h}_t$; the softmax turns them into probabilities.

**Next-word probability:** component $k$ of $\mathbf{y}_t$:

$$P(w_{t+1} = k \mid w_1, \dots, w_t) = \mathbf{y}_t[k]$$

**Sentence probability:** the product of the probabilities of each true word:

$$P(w_{1:n}) = \prod_{i=1}^{n} P(w_i \mid w_{1:i-1}) = \prod_{i=1}^{n} \mathbf{y}_i[w_i]$$

where $\mathbf{y}_i[w_i]$ is the probability the model gave to the actual word at step $i$ (computed from the output of the previous step).

---

### CONCEPT-RNN-07 · explanation · Training an RNN language model
*Chapter 08_RNNs-LSTMs (slides), p. 16*

**Student:** How is an RNN language model trained? What is the loss at each time step?

**Self-supervision:** take a corpus of text. At each time step $t$, ask the model to **predict the next word**. The true next word is in the text, so no human labels are needed.

**Loss: cross-entropy.** It measures the difference between the predicted distribution $\hat{\mathbf{y}}_t$ and the correct distribution $\mathbf{y}_t$, which is one-hot on the actual next word. All terms except the correct word vanish, so the loss at time $t$ is just the **negative log probability** the model assigned to the true next word:

$$L_{CE}(\hat{\mathbf{y}}_t, \mathbf{y}_t) = -\log \hat{\mathbf{y}}_t[w_{t+1}]$$

**Over a sequence:** average the per-token losses over all positions, then backpropagate through the unrolled network to update $E$, $W$, $U$ and $V$.

**Example:** if at some step the true next word is *fed* and the model gave it probability 0.4, the loss there is $-\log 0.4 \approx 0.92$. If it had given 0.9, the loss would be $\approx 0.11$.

Minimising this loss is equivalent to maximising the probability of the training text, which also minimises its **perplexity**.

---

### CONCEPT-RNN-08 · explanation · Teacher forcing
*Chapter 08_RNNs-LSTMs (slides), p. 17, 49*

**Student:** What is teacher forcing when training an RNN language model?

**During training**, at each position $t$:
1. The model receives the **correct** sequence of tokens $w_{1:t}$.
2. It computes a distribution over the next word and its loss for the true token $w_{t+1}$.
3. For the next step, we **ignore what the model predicted** and feed it the **correct** token $w_{t+1}$, so that it estimates $w_{t+2}$ from the correct history $w_{1:t+1}$.

Using the **correct history** rather than the model's own best guess from the previous step is called **teacher forcing**.

**Why:**
- Early in training the model's predictions are mostly wrong. Feeding them back would mean learning from garbage histories, and errors would compound along the sequence.
- With the gold history, every position gives a clean training signal, and all positions can be trained efficiently.

**At inference time** there is no gold history, so the model feeds in its own generated words instead.

Teacher forcing is used the same way in the decoder of **encoder-decoder** models for machine translation.

---

### CONCEPT-RNN-09 · comparison · Sequence labelling vs sequence classification with RNNs
*Chapter 08_RNNs-LSTMs (slides), p. 19-21, 40*

**Student:** How is an RNN used differently for sequence labelling, like POS tagging, and for sequence classification, like sentiment?

**Sequence labelling:** assign a label from a small fixed set to **each element** of the sequence.
- Example: part-of-speech tagging.
- Input: (pretrained) word embeddings, one per step.
- Output: a **softmax at every time step** gives a distribution over tags, $\mathbf{y}_t = \text{softmax}(V\mathbf{h}_t)$.
- **Loss at every position**, summed or averaged over the sequence.

**Sequence classification:** assign **one label to the entire sequence**.
- Example: sentiment of a review, spam detection.
- Pass the text through the RNN one word at a time.
- Use the **final hidden state** $\mathbf{h}_n$ as a compressed representation of the whole sequence, and feed it to a feedforward classifier with a softmax.
- **No intermediate outputs**, so no loss terms for earlier words. The loss comes **only from the final classification**, and its error signal is backpropagated through the classifier and then through all three RNN weight matrices.

| | Labelling | Classification |
|---|---|---|
| Outputs | one per token | one per sequence |
| Loss | at every step | only at the end |
| Uses | every $\mathbf{h}_t$ | $\mathbf{h}_n$ (or a pooling of all $\mathbf{h}_t$) |

**Alternative for classification:** instead of only $\mathbf{h}_n$, **pool** all hidden states, e.g. $\mathbf{h}_{mean} = \frac{1}{n}\sum_{i=1}^{n} \mathbf{h}_i$.

---

### CONCEPT-RNN-10 · comparison · Last hidden state vs mean pooling for classification
*Chapter 08_RNNs-LSTMs (slides), p. 20-21*

**Student:** For RNN text classification, should I use the last hidden state or the mean of all hidden states?

**Last hidden state $\mathbf{h}_n$**
- In principle it summarises the **whole** sequence, since it was computed from all previous states.
- In practice, a simple RNN's state is dominated by the **most recent** words. In a long review, early words can be largely forgotten.
- Natural for a **unidirectional** RNN: it is the only state that has seen every word.

**Mean pooling** $\mathbf{h}_{mean} = \frac{1}{n}\sum_{i=1}^{n} \mathbf{h}_i$
- Every position contributes **equally**, so early words aren't lost.
- Each $\mathbf{h}_i$ is already a **contextualised** representation (it has seen the left context), so this is richer than averaging raw word embeddings.
- Gradients reach every time step directly through the average, not only through the long chain from $\mathbf{h}_n$, which helps training.

| | $\mathbf{h}_n$ | Mean pooling |
|---|---|---|
| Bias | towards the end of the text | none by position |
| Long texts | early content may fade | all content represented |
| Gradient paths | one long chain | short path to every step |

Element-wise **max pooling** is another option. With a **bidirectional** RNN, the final states of the forward and backward passes are combined, so both ends of the text are well represented.

---

### CONCEPT-RNN-11 · explanation · Autoregressive generation with an RNN
*Chapter 08_RNNs-LSTMs (slides), p. 22-23*

**Student:** How is an RNN language model used to generate text?

**Autoregressive generation:** generate text by **repeatedly sampling the next word conditioned on the previous choices**.

1. Feed the beginning-of-sentence marker `<s>` as the first input.
2. **Sample** a word from the softmax distribution the model outputs.
3. Use the **embedding of that sampled word** as the input at the next time step.
4. Sample the next word in the same way.
5. Continue until the end-of-sentence marker `</s>` is sampled, or a fixed length limit is reached.

"Autoregressive" means that each output becomes part of the input for the next step.

**Why it matters:** text generation underlies any task where a system must produce text: question answering, machine translation, summarisation, dialogue. This area is now often called **generative AI**.

**Priming with context:** instead of starting from `<s>` alone, give the model a **task-appropriate context** first:
- for translation, the source-language sentence,
- for summarisation, the long text to summarise.

The model then generates a continuation conditioned on that context. This is the idea behind encoder-decoder models, and also behind prompting modern LLMs.

---

### CONCEPT-RNN-12 · explanation · Stacked RNNs
*Chapter 08_RNNs-LSTMs (slides), p. 25*

**Student:** What is a stacked RNN and why would we use one?

**Stacked RNNs** use the **entire sequence of outputs of one RNN as the input sequence of another**:

- layer 1 reads the word embeddings $\mathbf{x}_1, \dots, \mathbf{x}_n$ and produces hidden states $\mathbf{h}^{(1)}_1, \dots, \mathbf{h}^{(1)}_n$,
- layer 2 reads $\mathbf{h}^{(1)}_1, \dots, \mathbf{h}^{(1)}_n$ and produces $\mathbf{h}^{(2)}_1, \dots, \mathbf{h}^{(2)}_n$,
- and so on. The output of the last layer is the final output.

**Why stack:**
- Stacked RNNs **generally outperform single-layer networks**.
- The initial layers can **induce representations that serve as useful abstractions** for later layers: for example lower layers capturing local, word-level properties and higher layers more abstract, sentence-level ones. Such representations might be hard to learn in a single RNN.

**The cost:** as the number of stacked layers grows, **training costs rise quickly**: more parameters, more computation at every time step, and longer gradient paths.

In practice, two to four layers are common, and stacked bidirectional LSTMs (biLSTMs) were for years the standard encoder for many NLP tasks.

---

### CONCEPT-RNN-13 · explanation · Bidirectional RNNs
*Chapter 08_RNNs-LSTMs (slides), p. 26-27*

**Student:** What is a bidirectional RNN and when do we need it?

A standard RNN uses only the **left context** to make its prediction at time $t$. But many tasks benefit from the **right context** too. To tag *duck* in "I made her duck **quickly**", the words after it help.

A **bidirectional RNN** combines **two independent RNNs**:
- a **forward** RNN that reads from the start to the end,
- a **backward** RNN that reads from the end to the start.

$$\mathbf{h}^f_t = RNN_{forward}(\mathbf{x}_1, \dots, \mathbf{x}_t)$$

$$\mathbf{h}^b_t = RNN_{backward}(\mathbf{x}_t, \dots, \mathbf{x}_n)$$

$$\mathbf{h}_t = [\mathbf{h}^f_t;\ \mathbf{h}^b_t]$$

The two states are **concatenated** (element-wise addition or multiplication are other options), so $\mathbf{h}_t$ captures **both the left and right context** at each position.

**For sequence classification:** combine the **final** hidden states of the forward and backward passes to represent the whole sequence, and feed that to the classifier.

**When not to use it:** **language modelling and generation**. Predicting the next word must not see the future; a backward pass would read the very word being predicted. Bidirectional RNNs are for tasks where the **whole input is available**: tagging, classification, encoding a source sentence.

---

### CONCEPT-RNN-14 · explanation · Distant information and the limits of simple RNNs
*Chapter 08_RNNs-LSTMs (slides), p. 29*

**Student:** Why do simple RNNs struggle with sentences like 'The flights the airline was canceling were full'?

**Distant information** is critical in many language applications, but simple RNNs find it hard to use information **far from the current point** of processing. Although they have access to the entire preceding sequence, the information in their hidden states tends to be fairly **local**, dominated by the most recent input.

**The example:** *The **flights** the **airline** was canceling **were** full.*

- Predicting **was** after *airline* is easy: the singular *airline* is right there, a strong **local** cue for singular agreement.
- Predicting **were** is hard. The verb must agree with the plural *flights*, which is **distant**, while the singular *airline* is **closer**. The local evidence points the wrong way.

**What we want:** a network that **retains** the distant information (*the subject is plural*) until it is needed, while still processing the intervening words (*the airline was canceling*) correctly.

**The solution:** architectures that **explicitly manage context**, learning to forget information that is no longer needed and to keep information needed later. **LSTMs** are the main example. They are effective for tasks with long-term dependencies such as language modelling, speech recognition and time-series forecasting.

---

### CONCEPT-RNN-15 · explanation · Why RNNs fail to carry information forward
*Chapter 08_RNNs-LSTMs (slides), p. 30*

**Student:** What are the two reasons simple RNNs can't carry critical information forward? What is the vanishing gradient problem?

**1. The hidden layer has two jobs at once.** The same weights must
- provide information useful for the **current decision**, and
- **update and carry forward** information required for **future** decisions.

These goals conflict: what matters now may push out what will matter later.

**2. Vanishing gradients.** Training must backpropagate the error **back through time**. The hidden layer at time $t$ contributes to the loss at later steps, so its gradient passes through every later step.

In the backward pass, the gradient is **multiplied repeatedly**, once per time step, by the recurrent weights and the activation derivatives. Over long sequences, these repeated multiplications usually drive the gradient **towards zero**. This is the **vanishing gradient problem**. (If the factors are large, gradients can instead **explode**.)

**Consequence:** the error signal from a word that needs distant information barely reaches the early time steps, so the network **never learns** to keep that information.

**The fix:** architectures that **explicitly manage the context over time**, learning to **forget** what is no longer needed and to **remember** what will be needed: the **LSTM**, with a separate context (cell) state and gates.

---

### CONCEPT-RNN-16 · explanation · LSTMs and context management
*Chapter 08_RNNs-LSTMs (slides), p. 31*

**Student:** How do LSTMs solve the problem of managing context over long sequences?

**Long short-term memory (LSTM)** networks are extensions of RNNs designed to solve the **context management problem**.

**They split the problem into two subproblems:**
1. **Removing** information that is no longer needed from the context.
2. **Adding** information likely to be needed for later decisions.

**How:**
- An **explicit context layer** (the **cell state** $\mathbf{c}_t$) is added alongside the hidden layer $\mathbf{h}_t$. The cell state is the long-term memory. It is updated mostly by **element-wise** operations rather than full matrix multiplications, so information and gradients can flow along it over many steps without vanishing.
- **Gates** control the flow of information into and out of the units. Each gate has its own weights, applied to the current input and the previous hidden state.

**The three gates:**
- **forget gate:** what to erase from the cell state,
- **input (add) gate:** what new information to write to it,
- **output gate:** what part of the cell state to expose as the hidden state $\mathbf{h}_t$.

This removes the conflict of the simple RNN: the **cell state** carries long-term information, while the **hidden state** serves the current decision.

---

### CONCEPT-RNN-17 · explanation · The design pattern of LSTM gates
*Chapter 08_RNNs-LSTMs (slides), p. 32*

**Student:** What do all the gates in an LSTM have in common, and why do they use a sigmoid?

Every LSTM gate follows the **same design pattern**:

1. a **feedforward layer** over the previous hidden state and the current input,
2. followed by a **sigmoid** activation,
3. followed by a **pointwise (element-wise) multiplication** with the layer being gated.

$$\text{gate} = \sigma(W_g\,[\mathbf{h}_{t-1}; \mathbf{x}_t] + \mathbf{b}_g), \qquad \text{gated output} = \text{gate} \odot \text{layer}$$

**Why the sigmoid:** it pushes its outputs towards **0 or 1**. Multiplying a layer element-wise by the sigmoid output therefore acts like a **binary mask**:
- values aligned with mask entries near **1** pass through **nearly unchanged**,
- values aligned with entries near **0** are **essentially erased**,
- intermediate values let through a fraction.

**Why it matters:**
- The mask is computed from the current input and state, so the network **learns when to keep and when to discard** each dimension of its memory.
- Because the sigmoid is smooth, the gates are **differentiable** and are trained with ordinary backpropagation, like every other weight.

The same mechanism, with different weights, implements the forget, input and output gates.

---

### CONCEPT-RNN-18 · explanation · LSTM forget gate: worked example
*Chapter 08_RNNs-LSTMs (slides), p. 34-36*

**Student:** Can you work through the LSTM forget gate example with c = [1,1,1], h = [1,1] and x = [4]?

**Forget gate:**

$$\mathbf{f}_t = \sigma(W^{(f)} \cdot \mathbf{hx}_t), \qquad \mathbf{c}^{\ddagger}_t = \mathbf{c}_{t-1} \odot \mathbf{f}_t$$

where $\mathbf{hx}_t$ is the previous hidden state and the current input concatenated, augmented with a **bias input 1**.

**Inputs:** $\mathbf{c}_{t-1} = [1, 1, 1]$, $\mathbf{h}_{t-1} = [1, 1]$, $\mathbf{x}_t = [4]$, so $\mathbf{hx}_t = [1, 1, 1, 4]$ (bias first).

$$W^{(f)} = \begin{bmatrix} 0 & 1 & 1 & 1 \\ 0 & -1 & -1 & -1 \\ 0 & 0 & 0 & 0 \end{bmatrix}$$

(the first column holds the biases, all 0).

**1. Linear layer:** $W^{(f)} \cdot \mathbf{hx}_t = [1 + 1 + 4,\; -1 - 1 - 4,\; 0] = [6, -6, 0]$

**2. Sigmoid:** $\mathbf{f}_t = [\sigma(6), \sigma(-6), \sigma(0)] = [0.9975, 0.0025, 0.5]$

**3. Mask the cell state:** $\mathbf{c}^{\ddagger}_t = [1, 1, 1] \odot [0.9975, 0.0025, 0.5] = [0.9975, 0.0025, 0.5]$

**Interpretation:** the first memory cell is **kept** almost entirely, the second is **erased** almost entirely, and the third is **halved**. Different cells of memory are forgotten to different degrees, as decided by the learned weights.

---

### CONCEPT-RNN-19 · explanation · LSTM forward pass equations
*Chapter 08_RNNs-LSTMs (slides), p. 37*

**Student:** What is the full sequence of LSTM forward-pass equations?

Using the slides' notation, with $\mathbf{hx}_t$ the concatenation of the previous hidden state and the current input (plus bias):

**1. Forget gate:** decide what to erase from the cell state.

$$\mathbf{f}_t = \sigma(W^{(f)}\mathbf{hx}_t), \qquad \mathbf{c}^{\ddagger}_t = \mathbf{c}_{t-1} \odot \mathbf{f}_t$$

**2. Input gate:** decide what to add.

$$\mathbf{i}^{\dagger}_t = \sigma(W^{(i\dagger)}\mathbf{hx}_t) \quad \text{(how much to write)}$$

$$\mathbf{i}^{\ddagger}_t = \tanh(W^{(i\ddagger)}\mathbf{hx}_t) \quad \text{(candidate values, in } [-1, 1])$$

$$\mathbf{i}_t = \mathbf{i}^{\dagger}_t \odot \mathbf{i}^{\ddagger}_t$$

**3. Update the cell state:**

$$\mathbf{c}_t = \mathbf{c}^{\ddagger}_t + \mathbf{i}_t$$

**4. Output gate:** decide what to expose.

$$\mathbf{o}^{\dagger}_t = \sigma(W^{(o\dagger)}\mathbf{hx}_t), \qquad \mathbf{o}^{\ddagger}_t = \tanh(\mathbf{c}_t), \qquad \mathbf{o}_t = \mathbf{o}^{\dagger}_t \odot \mathbf{o}^{\ddagger}_t$$

**5. New hidden state:** $\mathbf{o}_t$ becomes the hidden state passed to the next step (written $\mathbf{h}_{t+1}$ in the slides' notation).

The cell update in step 3 is **additive**, which is what lets information and gradients survive over many time steps.

---

### CONCEPT-RNN-20 · comparison · LSTM cell state vs hidden state
*Chapter 08_RNNs-LSTMs (slides), p. 31, 37*

**Student:** In an LSTM, what's the difference between the cell state c and the hidden state h?

**Cell state $\mathbf{c}_t$: the long-term memory (the "explicit context layer").**
- Updated by **forgetting** (element-wise multiplication by the forget gate) and **adding** (element-wise addition of new gated information): $\mathbf{c}_t = \mathbf{c}_{t-1} \odot \mathbf{f}_t + \mathbf{i}_t$.
- No full matrix multiplication or squashing on the path from $\mathbf{c}_{t-1}$ to $\mathbf{c}_t$, so information can be carried **unchanged** for many steps if the forget gate stays near 1. This also lets gradients flow back without vanishing.
- **Internal**: not passed directly to the output layer.

**Hidden state $\mathbf{h}_t$: the working output.**
- Computed from the cell state through the output gate: $\mathbf{h} = \sigma(\cdot) \odot \tanh(\mathbf{c}_t)$.
- **Used for the current decision**: it feeds the output layer (prediction, tag, next word) and the gates at the next step.
- Exposes only the parts of memory relevant **now**.

| | Cell state | Hidden state |
|---|---|---|
| Role | carry information forward | serve the current prediction |
| Update | additive, gated | output gate × tanh(cell) |
| Visible to the next layer | no | yes |

This separation solves the simple RNN's problem of one hidden layer doing **both** jobs at once.

---

### CONCEPT-RNN-21 · comparison · Four RNN architectures for NLP tasks
*Chapter 08_RNNs-LSTMs (slides), p. 40*

**Student:** What are the four ways RNNs are arranged for different NLP tasks?

| Architecture | Input → output | Example task |
|---|---|---|
| **Sequence labelling** | each input token $x_i$ → an output token $y_i$ | part-of-speech tagging |
| **Sequence classification** | the whole input sequence → one class | sentiment analysis |
| **Language modelling** | previous tokens → the next token | text generation |
| **Encoder-decoder** | input sequence → output sequence of a **different length** | machine translation |

**Details:**
- **Labelling:** one output per time step, same length as the input; loss at every step.
- **Classification:** one output at the end, from the final hidden state or a pooling of all states.
- **Language modelling:** one output per step, but each output predicts the **next** input; trained with teacher forcing and used autoregressively to generate.
- **Encoder-decoder:** **two separate RNNs**. The first maps the input sequence to an intermediate representation called the **context**; the second maps from the context to the output sequence.

The first three use a single network and differ only in **where outputs and losses are attached**. The encoder-decoder is needed when input and output lengths differ and the correspondence between their tokens is indirect.

---

### CONCEPT-RNN-22 · explanation · The encoder-decoder architecture
*Chapter 08_RNNs-LSTMs (slides), p. 41-42*

**Student:** What is the encoder-decoder (sequence-to-sequence) architecture and what are its components?

An **encoder-decoder** (or **sequence-to-sequence**) model takes an input sequence and produces an output sequence **of a different length**. It is used for summarisation, question answering and dialogue, and is particularly popular for **machine translation**, where
- input and output lengths differ, and
- the mapping between input and output tokens can be very **indirect** (word order changes, one word becomes three...).

**Three conceptual components:**

1. **Encoder:** accepts the input $x_{1:n}$ and generates a sequence of **contextualised representations** $h_{1:n}$. LSTMs and transformers can be used.
2. **Context vector** $\mathbf{c}$: a function of $h_{1:n}$ that conveys the **essence of the input** to the decoder.
3. **Decoder:** accepts $\mathbf{c}$ and generates a sequence of hidden states $h_{1:m}$ of **arbitrary length**, from which the output tokens $y_{1:m}$ are produced. It can also be any sequence architecture (RNN, LSTM, transformer).

**Key idea:** separate **understanding** the input (encoder) from **producing** the output (decoder), and connect them through the context. In the basic RNN version, the context is simply the encoder's **final hidden state**.

---

### CONCEPT-RNN-23 · explanation · Basic RNN encoder-decoder for translation
*Chapter 08_RNNs-LSTMs (slides), p. 43-47*

**Student:** How does the basic RNN encoder-decoder translate a sentence?

**Setup:** the source and target sentences are **concatenated with a separator token** between them.

**Encoder:** an RNN (often a stacked biLSTM) reads the source sentence. Its **final hidden state** $\mathbf{h}^e_n$ is the **context** $\mathbf{c}$, the representation of the whole input.

**Decoder:**
- Uses $\mathbf{c}$ to **initialise its first hidden state**: $\mathbf{h}^d_0 = \mathbf{c}$.
- In the improved version, the context is also **made available at every decoder step**, so it is not forgotten:

$$\mathbf{h}^d_t = g(\hat{y}_{t-1}, \mathbf{h}^d_{t-1}, \mathbf{c})$$

- Each hidden state is conditioned on the **previous hidden state** and the **output generated at the previous step**.
- At each step, a softmax over the vocabulary gives the output distribution, and the most likely word is chosen:

$$\hat{y}_t = \operatorname{argmax}_{w \in V} P(w \mid y_1, \dots, y_{t-1}, x)$$

- Generation continues until an **end-of-sequence** marker is produced.

**Limitation:** everything the decoder knows about the source must pass through the single vector $\mathbf{c}$. For long sentences this is a **bottleneck**, which attention addresses.

---

### CONCEPT-RNN-24 · explanation · Training an encoder-decoder
*Chapter 08_RNNs-LSTMs (slides), p. 48-49*

**Student:** How is an encoder-decoder model trained for machine translation?

**End to end:** the encoder and decoder are trained **together**, as one network, with a single loss.

**Training data:** tuples of **paired strings**, a source and a target. For MT these are sentence pairs and their translations from standard aligned corpora. Each pair is **concatenated with a separator token**.

**Procedure:**
1. The network is given the **source text**.
2. Starting with the separator token, it is trained **autoregressively** to predict the next word of the target.
3. At each target position, the softmax distribution over the vocabulary is used to compute the **cross-entropy loss** for the correct target token.
4. The per-token losses are **averaged** to get the loss for the sentence, and gradients flow back through the decoder **and the encoder**.

**Teacher forcing:** during training, the decoder's input at each step is the **correct gold token**, not its own softmax prediction $\hat{y}_t$. This gives a clean signal at every position.

**At inference time** there is no gold target, so the decoder feeds in **its own** previous output. The difference between training and inference conditions is one reason decoding strategies (such as beam search) matter.

---

### CONCEPT-RNN-25 · explanation · Attention in encoder-decoder models
*Chapter 08_RNNs-LSTMs (slides), p. 51-52*

**Student:** What problem does attention solve in RNN encoder-decoders, and how?

**The bottleneck problem:** if the context $\mathbf{c}$ is only the encoder's **final hidden state**, all information about the source sentence must pass through that **single fixed vector**. For long sentences, information about early words is weakened or lost.

**Attention** lets the decoder get information from **all the encoder's hidden states**, not just the last one.

**How:**
- The context is still a single **fixed-length** vector, but it is a **weighted sum** of all encoder hidden states: $\mathbf{c} = f(\mathbf{h}^e_1, \dots, \mathbf{h}^e_n)$.
- The weights **focus on ("attend to")** the part of the source that is **relevant to the token the decoder is currently producing**.
- So the context is **no longer static**: each decoding step $i$ gets its own dynamic context $\mathbf{c}_i$:

$$\mathbf{h}^d_i = g(\hat{y}_{i-1}, \mathbf{h}^d_{i-1}, \mathbf{c}_i)$$

**Example:** when translating "the black cat" into French, while producing *chat* the weights concentrate on the encoder state for *cat*; while producing *noir*, on *black*.

Attention made neural MT work well on long sentences. It became the central mechanism of the **transformer** (Chapter 9), which keeps attention and drops the recurrence.

---

### CONCEPT-RNN-26 · explanation · Computing attention weights
*Chapter 08_RNNs-LSTMs (slides), p. 53-54*

**Student:** How are the attention weights and the context vector c_i computed in an RNN encoder-decoder?

**Step 1: score relevance.** Compare the previous decoder state $\mathbf{h}^d_{i-1}$ with each encoder state $\mathbf{h}^e_j$. The simplest scoring function is **dot-product attention**, which treats relevance as similarity:

$$\text{score}(\mathbf{h}^d_{i-1}, \mathbf{h}^e_j) = \mathbf{h}^d_{i-1} \cdot \mathbf{h}^e_j$$

**Step 2: normalise with a softmax** to get weights $\alpha_{ij}$, the proportional relevance of each encoder state $j$ for decoder step $i$:

$$\alpha_{ij} = \text{softmax}_j\big(\text{score}(\mathbf{h}^d_{i-1}, \mathbf{h}^e_j)\big) = \frac{\exp(\text{score}(\mathbf{h}^d_{i-1}, \mathbf{h}^e_j))}{\sum_k \exp(\text{score}(\mathbf{h}^d_{i-1}, \mathbf{h}^e_k))}$$

The weights are positive and sum to 1.

**Step 3: weighted average** of the encoder states gives a fixed-length context for the current decoder step:

$$\mathbf{c}_i = \sum_j \alpha_{ij}\, \mathbf{h}^e_j$$

**Step 4:** use $\mathbf{c}_i$ as one of the inputs to the next decoder state, $\mathbf{h}^d_i = g(\hat{y}_{i-1}, \mathbf{h}^d_{i-1}, \mathbf{c}_i)$.

The process repeats at every decoding step with new weights. More complex scoring functions add learned parameters, e.g. $\mathbf{h}^d_{i-1} W_s \mathbf{h}^e_j$.

---

### CONCEPT-TRF-01 · explanation · Overview of the transformer
*Chapter 09_The Transformer (slides), p. 3, 8-9*

**Student:** What are the main components of a transformer language model?

The transformer is the standard architecture for large language models. A left-to-right (causal) transformer LM has **three major components**:

**1. Input encoding.** Each input token becomes a vector using
- an **embedding matrix** $E$ (token embeddings), and
- a mechanism for encoding **token position**.

**2. Columns of transformer blocks.** For each input position $i$ there is a column of stacked blocks (from 12 to 96 or more). Each block is a multilayer network containing
- a **multi-head (self-)attention** layer,
- a **feedforward** network,
- **layer normalisation** (and residual connections).

The blocks map an entire context window of input vectors $(\mathbf{x}_1, \dots, \mathbf{x}_n)$ to output vectors $(\mathbf{h}_1, \dots, \mathbf{h}_n)$ **of the same length**.

**3. A language-modelling head** on top of each column. It takes the output of the final block, multiplies it by an **unembedding matrix**, and applies a **softmax over the vocabulary** to predict the next token.

The key ingredient is **self-attention**: a way to build a contextual representation of each token by attending to, and integrating information from, the surrounding tokens.

---

### CONCEPT-TRF-02 · comparison · Static vs contextual embeddings
*Chapter 09_The Transformer (slides), p. 10-13*

**Student:** Why aren't static embeddings like word2vec enough? What is a contextual embedding?

**Static embeddings** give each word **one fixed vector**, whatever its context.

Compare:
1. *The chicken didn't cross the road because **it** was too tired.*
2. *The chicken didn't cross the road because **it** was too wide.*

A static vector for *it* can at best encode "a pronoun used for animals and inanimate things". But in sentence 1, *it* means **the chicken**; in sentence 2, **the road**. The word's meaning depends on context, and a static vector can't show that.

**Contextual embeddings** give each word a **different vector in each context**, expressing its meaning given the surrounding words. The vector for *it* in sentence 1 should be close to *chicken*; in sentence 2, close to *road*.

| | Static (word2vec, GloVe) | Contextual (transformer) |
|---|---|---|
| Vectors per word type | 1 | one per occurrence |
| *bank* (river vs money) | same vector | different vectors |
| How computed | lookup table | a network reading the whole context |

**How to compute them:** with **attention**. At each layer, a token's representation is updated by integrating information from the relevant neighbouring tokens.

---

### CONCEPT-TRF-03 · explanation · Attention: intuition and definition
*Chapter 09_The Transformer (slides), p. 14-17*

**Student:** What is the intuition behind attention, and how is it defined formally?

**The observation:** the words that determine a word's meaning in context can be **far away**:
- *The chicken didn't cross the road because **it** was too tired*: *it* depends on *chicken*.
- *The **keys** to the cabinet **are** on the table*: *are* agrees with *keys*, not with the closer *cabinet*.

**The intuition:** build up a word's contextual embedding by **selectively integrating information from all the neighbouring words**. A word "**attends to**" some neighbours more than others. When computing *it*, the model should attend strongly to *chicken*.

**Layer by layer:** at each layer, the representation of token $i$ combines **information about $i$ from the previous layer** with **information about neighbouring tokens**. Representations become richer and more contextual as they go up the stack.

**Formal definition:** attention is a mechanism that computes the embedding for a token by selectively attending to and integrating information from surrounding tokens (at the previous layer). More formally, it is **a method for computing a weighted sum of vectors**, where the weights express how relevant each vector is to the current token.

In a causal language model, a token can attend only to itself and the tokens **before** it.

---

### CONCEPT-TRF-04 · explanation · Simplified self-attention
*Chapter 09_The Transformer (slides), p. 18-19*

**Student:** What is the simplified version of attention that just uses dot products between the input vectors?

Given token embeddings $\mathbf{x}_1, \mathbf{x}_2, \dots, \mathbf{x}_i$, produce for position $i$ an output $\mathbf{a}_i$ that is a **weighted sum of the vectors up to $i$**, weighted by their **similarity to $\mathbf{x}_i$**.

**1. Score** each preceding token (and $\mathbf{x}_i$ itself) by its dot product with $\mathbf{x}_i$:

$$\text{score}(\mathbf{x}_i, \mathbf{x}_j) = \mathbf{x}_i \cdot \mathbf{x}_j$$

**2. Normalise** the scores with a softmax over $j \le i$:

$$\alpha_{ij} = \text{softmax}(\text{score}(\mathbf{x}_i, \mathbf{x}_j)) \quad \forall j \le i$$

**3. Weighted sum:**

$$\mathbf{a}_i = \sum_{j \le i} \alpha_{ij}\, \mathbf{x}_j$$

**Attention is left to right:** the sums run only over $j \le i$, so a token never uses information from tokens after it. That is what makes it usable for language modelling.

**Limitation:** each vector $\mathbf{x}_j$ is used in three different roles: to be compared as the current token, to be compared as a previous token, and to be summed. Real attention heads give each role its **own learned projection**: queries, keys and values.

---

### CONCEPT-TRF-05 · explanation · Queries, keys and values
*Chapter 09_The Transformer (slides), p. 20-23*

**Student:** What are the query, key and value vectors in attention, and why do we need three of them?

In attention, each input vector $\mathbf{x}_i$ plays **three separate roles**:

- **Query:** as the **current element**, being compared to the preceding inputs. "What am I looking for?"
- **Key:** as a **preceding input**, being compared to the current element to determine a similarity. "What do I offer to be matched against?"
- **Value:** the content of a preceding element that **gets weighted and summed**. "What information do I pass on if selected?"

Each role gets its **own learned projection matrix**:

$$\mathbf{q}_i = \mathbf{x}_i W^Q, \qquad \mathbf{k}_i = \mathbf{x}_i W^K, \qquad \mathbf{v}_i = \mathbf{x}_i W^V$$

Then:
- similarity between the current element $i$ and a prior element $j$ is the dot product $\mathbf{q}_i \cdot \mathbf{k}_j$,
- instead of summing the raw $\mathbf{x}_j$, we sum the **values** $\mathbf{v}_j$.

**Why three:** using $\mathbf{x}$ directly forces one vector to serve all purposes. With separate projections, the model can learn that what makes a token *relevant* (its key) differs from what it should *contribute* (its value), and from what the current token is *searching for* (its query). For *it*, the query might look for "an animate noun earlier in the sentence".

---

### CONCEPT-TRF-06 · explanation · Equations of one attention head
*Chapter 09_The Transformer (slides), p. 24-25*

**Student:** What are the complete equations for one causal self-attention head?

For the current position $i$ and each prior position $j \le i$:

**1. Projections:**

$$\mathbf{q}_i = \mathbf{x}_i W^Q, \qquad \mathbf{k}_j = \mathbf{x}_j W^K, \qquad \mathbf{v}_j = \mathbf{x}_j W^V$$

**2. Scaled dot-product scores:**

$$\text{score}(\mathbf{x}_i, \mathbf{x}_j) = \frac{\mathbf{q}_i \cdot \mathbf{k}_j}{\sqrt{d_k}}$$

**3. Attention weights** (softmax over the allowed positions):

$$\alpha_{ij} = \text{softmax}(\text{score}(\mathbf{x}_i, \mathbf{x}_j)) \quad \forall j \le i$$

**4. Output:** weighted sum of the values:

$$\mathbf{a}_i = \sum_{j \le i} \alpha_{ij}\, \mathbf{v}_j$$

**Example (computing $\mathbf{a}_3$):** form $\mathbf{q}_3$; compare it with $\mathbf{k}_1, \mathbf{k}_2, \mathbf{k}_3$; scale by $\sqrt{d_k}$; softmax to get $\alpha_{31}, \alpha_{32}, \alpha_{33}$; output $\mathbf{a}_3 = \alpha_{31}\mathbf{v}_1 + \alpha_{32}\mathbf{v}_2 + \alpha_{33}\mathbf{v}_3$.

**Shapes:** $\mathbf{x}$ is $[1 \times d]$; $W^Q$ and $W^K$ are $[d \times d_k]$; $W^V$ is $[d \times d_v]$. So $\mathbf{a}_i$ has dimension $d_v$.

---

### CONCEPT-TRF-07 · explanation · Why attention scores are scaled by the square root of d_k
*Chapter 09_The Transformer (slides), p. 24, 29, 68*

**Student:** Why do we divide the attention score q·k by the square root of d_k?

$$\text{score}(\mathbf{x}_i, \mathbf{x}_j) = \frac{\mathbf{q}_i \cdot \mathbf{k}_j}{\sqrt{d_k}}$$

**The problem:** a dot product sums $d_k$ products, $\mathbf{q} \cdot \mathbf{k} = \sum_{m=1}^{d_k} q_m k_m$. If the components are roughly independent with mean 0 and variance 1, the dot product has **variance $d_k$**, so its typical size grows like $\sqrt{d_k}$. With $d_k = 64$, scores of ±8 or more are common.

**Why large scores are harmful:** the softmax exponentiates them. With large differences between scores, the softmax becomes **extremely peaked**: almost all the weight goes to one position. In that saturated region its **gradients are tiny**, so learning becomes slow and unstable.

**The fix:** divide by $\sqrt{d_k}$. This brings the variance back to about 1, whatever the head size, so the softmax stays in a range where it gives useful gradients and can spread attention over several tokens.

**About $d_k$:** it is a **hyperparameter**, fixed before training and usually smaller than the model dimension $d$. For example, with $d = 512$ and 8 heads, $d_k = 64$. Larger $d_k$ means larger matrices and more computation.

---

### CONCEPT-TRF-08 · explanation · How the attention matrices are learned
*Chapter 09_The Transformer (slides), p. 26-30*

**Student:** How are the matrices W^Q, W^K and W^V learned?

They are **ordinary learnable parameters**, learned during training by **backpropagation**, like every other weight in the network.

**The process:**
1. **Forward pass:** compute queries, keys and values from the embeddings, the attention weights $\text{softmax}(\mathbf{q}_i \cdot \mathbf{k}_j / \sqrt{d_k})$, and the outputs (weighted sums of values). Continue through the rest of the network to the prediction.
2. **Loss:** typically **cross-entropy**. For language modelling, it is the negative log probability of the actual next token.
3. **Backward pass:** compute the gradients of the loss with respect to all parameters, including $\frac{\partial L}{\partial W^Q}$, $\frac{\partial L}{\partial W^K}$, $\frac{\partial L}{\partial W^V}$.
4. **Update** with stochastic gradient descent or a variant such as **Adam**: $W^Q \leftarrow W^Q - \eta \frac{\partial L}{\partial W^Q}$, and likewise for $W^K$ and $W^V$.

**What they learn:** nobody tells the model which tokens to attend to. The projections end up making queries and keys **align** for pairs of tokens where attending helps reduce the loss, such as a pronoun and its antecedent, or a verb and its subject.

For language models, the training labels come from the text itself (the next token), so training is **self-supervised**.

---

### CONCEPT-TRF-09 · explanation · Multi-head attention
*Chapter 09_The Transformer (slides), p. 31, 33, 67*

**Student:** What is multi-head attention and how are the heads combined?

Instead of one attention head, a transformer layer has **$h$ heads**, each with **its own** query, key and value matrices. For head $c$ ($1 \le c \le h$):

$$\mathbf{q}^c_i = \mathbf{x}_i W^{Qc}, \qquad \mathbf{k}^c_j = \mathbf{x}_j W^{Kc}, \qquad \mathbf{v}^c_j = \mathbf{x}_j W^{Vc}$$

$$\alpha^c_{ij} = \text{softmax}\left(\frac{\mathbf{q}^c_i \cdot \mathbf{k}^c_j}{\sqrt{d_k}}\right) \quad \forall j \le i, \qquad \text{head}^c_i = \sum_{j \le i} \alpha^c_{ij}\, \mathbf{v}^c_j$$

**Combining the heads:** **concatenate** their outputs and apply an output projection $W^O$:

$$\mathbf{a}_i = (\text{head}^1 \oplus \text{head}^2 \oplus \dots \oplus \text{head}^h)\, W^O$$

**Dimensions:** each head outputs $d_v$ values, so the concatenation has $h \cdot d_v$ dimensions. $W^O$ has shape $[h d_v \times d]$ and **projects back down to the model dimension $d$**, so the output can be added to the residual stream.

**Why it helps:** each head computes its own attention pattern, so different heads can capture **different relationships** at the same time. The concatenation and $W^O$ let the model combine their distinct insights.

---

### CONCEPT-TRF-10 · explanation · Why use several attention heads
*Chapter 09_The Transformer (slides), p. 32*

**Student:** Why do transformers use multiple attention heads instead of one big one?

Because **each head can learn to attend for a different purpose**. A single head produces one set of attention weights per token, i.e. one way of deciding what is relevant. Language involves many relationships at once.

The slides' examples of what different heads might learn:
- **Local dependencies:** attend to nearby words, e.g. an adjective and its noun.
- **Long-range dependencies:** relationships between tokens far apart, e.g. a verb agreeing with a distant subject (*the keys to the cabinet ... are*).
- **Syntax or semantics:** grammatical relations (subject, object) or meaning-related patterns.
- **Word alignment** across phrases or languages, e.g. in translation.

**Why not one large head?** One softmax per token must spread a **single** distribution over the context. If it focuses on the subject, it can't focus on the previous word at the same time. With $h$ heads, the token gets $h$ independent distributions.

**Cost:** each head usually works in a smaller dimension ($d_k = d/h$, e.g. 64 for $d = 512$, $h = 8$), so multi-head attention costs about the same as a single full-size head.

These roles are **not assigned**: they emerge from training, and in practice heads are often only partly interpretable.

---

### CONCEPT-TRF-11 · explanation · Inside the transformer block
*Chapter 09_The Transformer (slides), p. 36, 41-42*

**Student:** What layers make up a transformer block?

A transformer block contains four kinds of component:

1. **A self-attention layer** (multi-head): the core of the block, and the only part that combines information **across tokens**.
2. **A feedforward layer**: a 2-layer network applied to each token separately, adding non-linearity.
3. **Residual connections**: the input of each sublayer is **added** to its output.
4. **Layer normalisation** ("layer norm"): keeps the vectors in a stable range.

**A transformer is a stack of these blocks.** All the vectors throughout the stack have the **same dimensionality $d$** (the model dimension). That is what allows the blocks to be stacked: the output of one block is a valid input to the next, and every component can add its output to the residual stream.

**Per token:** for a single position $i$, the block maps an input vector $\mathbf{x}_i$ (shape $[1 \times d]$) to an output vector $\mathbf{h}_i$ (shape $[1 \times d]$). Across a sequence, it maps $N$ inputs to $N$ outputs.

Large models simply stack many more blocks (dozens) with larger $d$ and more heads.

---

### CONCEPT-TRF-12 · explanation · The residual stream
*Chapter 09_The Transformer (slides), p. 37-38*

**Student:** What is the residual stream view of a transformer block?

The **residual stream** view treats the processing of one token $i$ as a **single stream of $d$-dimensional vectors** flowing up through the layers.

- The stream **starts with the original input vector** $\mathbf{x}_i$ (token embedding + position embedding).
- Each component **reads its input from the stream** and **adds its output back into the stream**.

**Within one block (as described on the slides):**
1. The vector for token $i$ passes through a **layer norm** and the **attention** layer.
2. The result is **added back** into the stream, i.e. to the original $\mathbf{x}_i$.
3. This summed vector passes through another **layer norm** and the **feedforward** layer.
4. That output is **added back** into the stream.
5. The result is $\mathbf{h}_i$, the block's output for token $i$, which starts the stream for the next block.

**Why it matters:**
- Each component makes an **additive update**, so information from lower layers is preserved unless explicitly changed.
- The addition gives gradients a **direct path** back to early layers, which makes deep stacks trainable.

In earlier descriptions, the same additions were called **residual connections**.

---

### CONCEPT-TRF-13 · explanation · The feedforward layer in a transformer
*Chapter 09_The Transformer (slides), p. 39*

**Student:** What does the feedforward layer in a transformer block do, and how big is it?

$$\text{FFN}(\mathbf{x}_i) = \text{ReLU}(\mathbf{x}_i W_1 + \mathbf{b}_1)\, W_2 + \mathbf{b}_2$$

- A **fully connected 2-layer network** with one hidden layer.
- **Why it is needed:** attention outputs are weighted sums of value vectors, which are linear operations apart from the softmax weights. The FFN adds **non-linearity**, letting the model transform each token's representation in complex ways.
- **Weights are shared across positions** within a layer: the same $W_1$, $W_2$ are applied to every token independently. They **differ from layer to layer**.
- **The hidden layer is wider than the model:** its dimension $d_{ff}$ is commonly larger than $d$. In the original transformer, $d = 512$ and $d_{ff} = 2048$.

**Shapes:** $W_1$ is $[d \times d_{ff}]$, $W_2$ is $[d_{ff} \times d]$. The output is back in dimension $d$, so it can be added to the residual stream.

**Size:** with $d = 512$ and $d_{ff} = 2048$, the FFN has about $2 \times 512 \times 2048 \approx 2.1$ million weights, twice the roughly $4d^2 \approx 1$ million of the attention projections. A large share of a transformer's parameters sit in these FFN layers.

---

### CONCEPT-TRF-14 · explanation · Layer normalisation
*Chapter 09_The Transformer (slides), p. 40*

**Student:** How does layer normalisation work in a transformer?

Layer norm normalises **a single vector** (one token's hidden representation) so that its components have **mean 0 and standard deviation 1**, then rescales it with learned parameters.

For a vector $\mathbf{x}$ of dimension $d$:

$$\mu = \frac{1}{d} \sum_{i=1}^{d} x_i, \qquad \sigma = \sqrt{\frac{1}{d} \sum_{i=1}^{d} (x_i - \mu)^2}$$

$$\hat{\mathbf{x}} = \frac{\mathbf{x} - \mu}{\sigma}$$

$$\text{LayerNorm}(\mathbf{x}) = \gamma\, \frac{\mathbf{x} - \mu}{\sigma} + \beta$$

where $\gamma$ (gain) and $\beta$ (offset) are **two learnable parameter vectors**. They let the network undo or adjust the normalisation where useful. (In practice a small $\epsilon$ is added to $\sigma$ to avoid division by zero.)

**Notes:**
- The statistics are computed **over the $d$ dimensions of one token's vector**, not over a batch, so the result doesn't depend on the other examples or tokens.
- In a transformer block, the vector is normalised **twice**: around the attention sublayer and around the feedforward sublayer.

**Why:** keeping activations in a consistent range across many stacked layers makes training **more stable and faster**.

---

### CONCEPT-TRF-15 · comparison · Post-norm vs pre-norm transformer blocks
*Chapter 09_The Transformer (slides), p. 38, 55*

**Student:** Where does layer norm go in a transformer block? The slides seem to show it in two different places.

There are two common arrangements, and the slides show both.

**Post-norm** (original 2017 transformer; the equations on slide 55): normalise **after** adding the residual.

$$\mathbf{O} = \text{LayerNorm}(\mathbf{X} + \text{MultiHeadAttention}(\mathbf{X}))$$

$$\mathbf{H} = \text{LayerNorm}(\mathbf{O} + \text{FFN}(\mathbf{O}))$$

**Pre-norm** (most modern LLMs; the residual-stream description on slide 38): normalise the **input of each sublayer**, and add the sublayer's output to the un-normalised stream.

$$\mathbf{T} = \mathbf{X} + \text{MultiHeadAttention}(\text{LayerNorm}(\mathbf{X}))$$

$$\mathbf{H} = \mathbf{T} + \text{FFN}(\text{LayerNorm}(\mathbf{T}))$$

| | Post-norm | Pre-norm |
|---|---|---|
| Residual path | passes through every LayerNorm | **clean**: pure additions from input to output |
| Training deep stacks | harder; needs learning-rate warm-up | more stable |
| Used in | original transformer, BERT | GPT-2 onwards, most LLMs |

(The step-by-step version on slide 55 writes $T^5 = T^4 + T^3$; in the post-norm formula above, the residual added around the FFN is $\mathbf{O}$, which is the $T^3$ there, so they agree.)

Both contain the same components. Pre-norm is usually preferred because the uninterrupted residual stream gives gradients a direct path through very deep models.

---

### CONCEPT-TRF-16 · explanation · Parallel attention with matrices
*Chapter 09_The Transformer (slides), p. 45-48*

**Student:** How is self-attention computed for all tokens at once using matrices?

The attention computation for each token is **independent** of the computation for the other tokens (given the previous layer), and so is the rest of the block. So the whole sequence can be processed **in parallel** with matrix multiplications.

**1. Pack the inputs.** Put the $N$ token vectors as rows of $X$, shape $[N \times d]$. ($N$ can be 1K to 32K tokens or more.)

**2. Project all tokens at once:**

$$Q = XW^Q, \qquad K = XW^K, \qquad V = XW^V$$

**3. All scores in one product:** $QK^{\top}$ has shape $[N \times N]$. Entry $(i, j)$ is $\mathbf{q}_i \cdot \mathbf{k}_j$.

**4. Scale, mask, softmax, weight:**

$$A = \text{softmax}\left(\text{mask}\left(\frac{QK^{\top}}{\sqrt{d_k}}\right)\right) V$$

The softmax is applied **row by row**. $A$ has shape $[N \times d_v]$: one attention output per token.

The entire self-attention step for one head over the whole sequence reduces to this single formula. That is the main practical advantage over RNNs: during training, all positions are computed **simultaneously** on a GPU instead of one after another.

---

### CONCEPT-TRF-17 · explanation · Causal masking
*Chapter 09_The Transformer (slides), p. 49-50*

**Student:** What does the mask do in causal self-attention, and why is it implemented with minus infinity?

**The problem:** $QK^{\top}$ contains a score for **every query with every key**, including keys of tokens that come **after** the query. For a language model, that would let position $i$ see the word it is supposed to predict. Guessing the next word is easy if you already know it.

**The mask:** set every entry in the **upper triangle** (key position $j >$ query position $i$) to $-\infty$ **before** the softmax:

| | $k_1$ | $k_2$ | $k_3$ | $k_4$ |
|---|---|---|---|---|
| $q_1$ | $q_1 \cdot k_1$ | $-\infty$ | $-\infty$ | $-\infty$ |
| $q_2$ | $q_2 \cdot k_1$ | $q_2 \cdot k_2$ | $-\infty$ | $-\infty$ |
| $q_3$ | $q_3 \cdot k_1$ | $q_3 \cdot k_2$ | $q_3 \cdot k_3$ | $-\infty$ |
| $q_4$ | $q_4 \cdot k_1$ | $q_4 \cdot k_2$ | $q_4 \cdot k_3$ | $q_4 \cdot k_4$ |

**Why $-\infty$:** $e^{-\infty} = 0$, so the softmax gives those positions **exactly zero weight**, and the remaining weights of each row still **sum to 1**. Setting the scores to 0 instead would not work: $e^0 = 1$, so future tokens would still get weight.

**Result:** row $i$ attends only to positions $1..i$. This is what keeps parallel training equivalent to left-to-right processing, and lets every position be trained at once.

---

### CONCEPT-TRF-18 · explanation · Quadratic cost of attention
*Chapter 09_The Transformer (slides), p. 51*

**Student:** Why is attention said to be quadratic in the input length, and what does that imply?

The score matrix $QK^{\top}$ has **one entry for every pair of tokens**: for a sequence of $N$ tokens it is $N \times N$.

- Computing it takes on the order of $N^2 d_k$ operations.
- Storing it (and the softmax of it) takes $N^2$ memory per head per layer.

So **doubling the input length quadruples** the cost of attention.

| $N$ | entries in $QK^{\top}$ |
|---|---|
| 1,000 | 1 million |
| 4,000 | 16 million |
| 32,000 | about 1 billion |

**Implication:** attention over **very long documents**, such as entire novels, is **expensive**. This limits the **context window** of a transformer.

By contrast, the feedforward layers and the projections cost only **linearly** in $N$, since each token is processed independently.

**Nonetheless,** modern LLMs manage to use quite long contexts: thousands to tens of thousands of tokens, or more, thanks to efficient implementations and variants of attention designed to reduce this cost.

---

### CONCEPT-TRF-19 · explanation · Multi-head attention in parallel
*Chapter 09_The Transformer (slides), p. 53-55*

**Student:** With matrices, how is multi-head attention computed for the whole sequence, and what are the shapes?

**For each head $i$**, with its own projection matrices:

$$Q^i = XW^{Qi}, \qquad K^i = XW^{Ki}, \qquad V^i = XW^{Vi}$$

$$\text{head}_i = \text{softmax}\left(\text{mask}\left(\frac{Q^i K^{i\top}}{\sqrt{d_k}}\right)\right) V^i$$

**Combine the heads:**

$$\text{MultiHeadAttention}(X) = (\text{head}_1 \oplus \text{head}_2 \oplus \dots \oplus \text{head}_h)\, W^O$$

**Shapes**, with $N$ tokens, model dimension $d$ and $h$ heads:

| Matrix | Shape |
|---|---|
| $X$ | $N \times d$ |
| $W^{Qi}$, $W^{Ki}$ | $d \times d_k$ |
| $W^{Vi}$ | $d \times d_v$ |
| $\text{head}_i$ | $N \times d_v$ |
| concatenation of $h$ heads | $N \times h d_v$ |
| $W^O$ | $h d_v \times d$ |
| output $A$ | $N \times d$ |

The final projection $W^O$ **reshapes back to dimension $d$**, so the output can be added to the residual stream and passed to the feedforward layer. The FFN is then applied **in parallel to each of the $N$ token vectors**.

---

### CONCEPT-TRF-20 · explanation · Token embeddings in a transformer
*Chapter 09_The Transformer (slides), p. 57-58*

**Student:** How are input tokens turned into vectors at the bottom of a transformer?

The input matrix $X$ (shape $[N \times d]$) has one vector per token in the context. Each vector is the **sum of two embeddings**: a **token embedding** and a **positional embedding**.

**Token embeddings** come from an embedding matrix $E$ of shape $[|V| \times d]$: one row per token in the vocabulary, each a $d$-dimensional row vector.

**Example** with the string "Thanks for all the":
1. **Tokenise** it (e.g. with BPE) and convert to vocabulary indices: $w = [5, 4000, 10532, 2224]$.
2. **Select the corresponding rows** of $E$: rows 5, 4000, 10532 and 2224. Each row is that token's embedding.

Equivalently, represent each token as a **one-hot** vector and multiply it by $E$; this selects the same row. Real implementations just index.

**Notes:**
- $E$ is **learned** with the rest of the model.
- The units are **subword tokens**, not words, so the vocabulary is fixed (e.g. 50,000 entries) and any string can be encoded.
- The same $E$ is often reused, transposed, in the **language-modelling head** (weight tying).

---

### CONCEPT-TRF-21 · explanation · Absolute position embeddings
*Chapter 09_The Transformer (slides), p. 59-60*

**Student:** Why does a transformer need position embeddings, and how do learned absolute position embeddings work?

**Why:** self-attention is a weighted sum over the context. Without extra information, it treats the input as a **set**: "dog bites man" and "man bites dog" would give the same attention computations. Order must be added explicitly.

**Learned absolute position embeddings** (the simplest method):
- Create a position embedding matrix $E_{pos}$ with **one row per position**, up to a maximum length $N$: shape $[N \times d]$. (The slide writes $[1 \times N]$, but each position needs a $d$-dimensional vector to be added to a token embedding.)
- Start with **random** embeddings, one for each integer up to the maximum length. Just as there is an embedding for the token *fish*, there is one for position 3 and one for position 17.
- They are **learned** along with all other parameters during training.

**Composite input embedding:** for each input token, **add** its token embedding and the embedding of its position:

$$\mathbf{x}_i = E[w_i] + E_{pos}[i]$$

The resulting vector carries both **what** the token is and **where** it is. Since every block keeps dimension $d$, this information travels up the residual stream.

---

### CONCEPT-TRF-22 · comparison · Learned vs sinusoidal position embeddings
*Chapter 09_The Transformer (slides), p. 61*

**Student:** What is the drawback of learned absolute position embeddings, and how do sinusoidal position encodings differ?

**Learned absolute position embeddings**
- One trainable vector per position, up to a maximum length.
- **Problem:** there are plenty of training examples for the **initial** positions, since every sequence has a position 1, 2, 3..., but **fewer for positions near the length limit**. Those embeddings may be **poorly trained and generalise badly** at test time.
- Positions beyond the maximum length have no embedding at all.
- Nothing tells the model that position 4 is "closer" to 5 than to 17; it must learn that.

**Sinusoidal (static) position encodings** (original transformer)
- A **fixed function**, not learned, maps each integer position to a real-valued vector.
- It uses **sine and cosine functions with different frequencies** in different dimensions.
- It captures **relationships between positions**: nearby positions get similar vectors, so position 4 is more closely related to 5 than to 17.
- It is defined for any position, including ones longer than those seen in training.

| | Learned | Sinusoidal |
|---|---|---|
| Parameters | $N_{max} \times d$ | none |
| Rare far positions | poorly trained | same quality as any other |
| Relation between positions | must be learned | built in |

More complex methods encode **relative** position instead of absolute position.

---

### CONCEPT-TRF-23 · explanation · The language modelling head
*Chapter 09_The Transformer (slides), p. 62-64*

**Student:** How does the language modelling head turn the final transformer output into next-word probabilities?

**Job:** take the output of the **final transformer layer** at the **last token** $N$ and predict the token at position $N+1$.

**1. Unembedding.** A linear layer projects $\mathbf{h}^L_N$ (shape $[1 \times d]$) to a **logit vector** $\mathbf{u}$, one score per vocabulary entry (shape $[1 \times |V|]$). With weight tying, this layer is the transpose of the embedding matrix:

$$\mathbf{u} = \mathbf{h}^L_N\, E^{\top}$$

**2. Softmax** turns the logits into a probability distribution over the vocabulary:

$$\mathbf{y} = \text{softmax}(\mathbf{u})$$

$\mathbf{y}[k]$ is the probability that the next token is vocabulary item $k$.

**The context:** for a transformer LM, the conditioning context is everything in the **context window**, which can be large: 2K, 4K, even 32K tokens or more for very large models. Compare an N-gram model's $N-1$ words.

**During training,** the head is applied at **every** position $i$, predicting token $i+1$ from $\mathbf{h}^L_i$. All positions are trained in parallel, with causal masking guaranteeing that each one sees only earlier tokens.

---

### CONCEPT-TRF-24 · explanation · Weight tying
*Chapter 09_The Transformer (slides), p. 63*

**Student:** What is weight tying in a transformer language model?

**Weight tying** means using **the same weights for two different matrices**: the input **embedding matrix** $E$ and the output **unembedding** layer of the language-modelling head.

- **Embedding:** $E$ has shape $[|V| \times d]$ and maps a token to a $d$-dimensional vector (row lookup).
- **Unembedding:** maps a $d$-dimensional vector to $|V|$ scores. With tying, it is simply $E^{\top}$, of shape $[d \times |V|]$:

$$\mathbf{u} = \mathbf{h}^L_N\, E^{\top}$$

So the logit for token $k$ is the **dot product** between the final hidden state and token $k$'s own embedding. The model predicts tokens whose embeddings are **similar** to its output vector.

**During training,** $E$ is optimised to be good at **both** mappings at once: representing input tokens, and scoring output tokens.

**Why do it:**
- **Saves parameters:** $|V| \times d$ is huge. With $|V| = 50{,}000$ and $d = 768$, that is about 38 million weights saved.
- **Consistency:** a token's input and output representations live in the same space.
- It often **improves** language-model quality, especially for less frequent tokens.

---

### CONCEPT-TRF-25 · comparison · RNNs vs transformers
*Chapter 09_The Transformer (slides), p. 6, 45, 51*

**Student:** What are the main differences between RNNs and transformers for language modelling?

**RNN / LSTM**
- Processes tokens **one at a time**; context is carried in a **hidden state** passed from step to step.
- Distant information must survive many state updates, so it tends to fade (vanishing gradients), even with LSTMs.
- **Sequential**: step $t$ needs step $t-1$, so training can't be parallelised across positions.
- Cost per token is constant, so the total is **linear** in the sequence length.

**Transformer**
- Every token **attends directly** to every earlier token through self-attention. The path between any two positions is a **single step**.
- Long-range dependencies (pronoun and antecedent, verb and distant subject) are easy to capture.
- All positions are computed **in parallel** with matrix multiplications and causal masking, which makes training on huge corpora feasible.
- Attention cost is **quadratic** in the context length, which limits the context window.

| | RNN | Transformer |
|---|---|---|
| Access to distant tokens | indirect, through the state | direct, by attention |
| Parallel training over positions | no | yes |
| Cost in sequence length | linear | quadratic (attention) |
| Order information | built into processing | added with position embeddings |

The 2017 transformer paper showed that self-attention could **replace recurrence**, offering better scalability and performance. It became the foundation of modern LLMs.

---

### CONCEPT-TRF-26 · explanation · Choosing d_k
*Chapter 09_The Transformer (slides), p. 68*

**Student:** How is the key dimension d_k chosen in a transformer?

$d_k$, the dimension of the query and key vectors (and usually of the values, $d_v$), is a **hyperparameter**: chosen **before training** and kept **fixed**.

**Typical choice:** smaller than the model dimension $d$. Usually $d_k = d / h$, where $h$ is the number of heads. For example, with $d = 512$, a common choice is $d_k = 64$ (8 heads) or 128 (4 heads).

**Why $d/h$:** the $h$ heads' outputs are concatenated, giving $h \cdot d_v$ dimensions. With $d_v = d/h$, that is exactly $d$, so the cost of multi-head attention is about the same as one full-size head, and $W^O$ is square.

**What $d_k$ affects:**
- **Expressiveness of each head:** a larger $d_k$ lets a head represent richer query-key matching criteria.
- **Computation and memory:** larger $d_k$ means larger projection matrices and more work per score.
- **Score scale:** dot products grow with $d_k$, which is why scores are divided by $\sqrt{d_k}$.

**Trade-off with $h$:** for a fixed $d$, more heads means a smaller $d_k$ per head: more distinct attention patterns, each lower-dimensional.

---

### CONCEPT-LLM-01 · explanation · What a large language model is
*Chapter 10_Large Language Models (slides), p. 3-5*

**Student:** What exactly is a large language model, and how does it relate to the N-gram language models we saw earlier?

A **large language model (LLM)** is a language model **pretrained** on vast amounts of text, so that it learns knowledge about language and the world.

**Similar to an N-gram LM:**
- it assigns **probabilities to sequences** of words,
- it **generates text by sampling** possible next words.

**Different from an N-gram LM:**
- an N-gram LM is trained on **counts** computed from text,
- an LLM is trained by **learning to guess the next word** (gradient descent on a neural network, usually a transformer),
- it uses a very long context and represents words with embeddings, so it generalises to contexts it never saw.

**Why it matters:** even though it is pretrained **only to predict words**, training on a *lot* of text makes it learn a great deal of useful knowledge: grammar, word meaning, facts, and patterns of reasoning.

LLMs have been transformative for tasks that require generating text: machine translation, summarisation, question answering, chatbots. Together with code and image generation, this is the area called **generative AI**.

---

### CONCEPT-LLM-02 · explanation · Tasks as word prediction
*Chapter 10_Large Language Models (slides), p. 7, 10-11*

**Student:** How can tasks like sentiment analysis or question answering be turned into next-word prediction?

**The big idea:** many tasks can be cast as **predicting words**. Write the task as a text prefix (a **prompt**) and look at what the model predicts next.

**Sentiment analysis.** Give the model:

> The sentiment of the sentence "I like Jackie Chan" is:

and compare
$P(\text{positive} \mid \text{prompt})$ with $P(\text{negative} \mid \text{prompt})$. The more probable word is the answer.

**Question answering.** Give the model:

> Q: Who wrote the book "The Origin of Species"? A:

The token *A:* signals that an answer comes next. Take the most probable next word, e.g. *Charles*, then **iterate**: compute $P(w \mid \text{prompt} + \text{Charles})$, giving *Darwin*, and so on.

**Why it works:** during pretraining the model has seen countless texts where such patterns are followed by the right kind of continuation. So the same model, with no task-specific training, can perform many tasks just by choosing the right prompt.

---

### CONCEPT-LLM-03 · explanation · Conditional generation
*Chapter 10_Large Language Models (slides), p. 8-9*

**Student:** What is conditional generation and why are transformers so good at it?

**Conditional generation** is the task of generating text **conditioned on an input piece of text**. The LLM receives a **prompt**, then continues generating **token by token**, each token conditioned on the prompt and everything generated so far.

**Example: text completion.** Given the prefix "So long and thanks for", the model generates a plausible continuation, e.g. "all the fish".

**What the model can see at each step:**
- the **priming context** (the prompt), and
- **all of its own previously generated outputs**,

as far as they fit in its context window.

**Why transformers are powerful here:** they have **long contexts**, many thousands of tokens, and self-attention lets each new token look **directly** at any earlier token. So the model can use the entire prompt (a long document, instructions, examples) plus its own output at every step. An RNN would have to squeeze all of this into one hidden state.

Almost every LLM application (chat, translation, summarisation, QA) is conditional generation with a different prompt.

---

### CONCEPT-LLM-04 · explanation · Summarisation with tl;dr
*Chapter 10_Large Language Models (slides), p. 12-14*

**Student:** How can an LLM summarise a text just by adding 'tl;dr' to the prompt?

**tl;dr** means "too long; didn't read". People often write it, for example in informal emails or forum posts, just before giving a short summary.

**Method:**
1. Give the LLM the full text.
2. Append the token `tl;dr`.
3. Let the model generate the following words one by one (conditional generation).
4. Take the generated response as the summary.

**Why it works:** the token is frequent enough in the pretraining data that the model has seen many texts in which `tl;dr` is followed by a summary of what came before. So it interprets the token as an **implicit instruction**: "now summarise". Nobody trained it explicitly for summarisation.

**Example from the slides:** a long news article about Kyle Waring selling Boston snow online becomes: "Kyle Waring will ship you 6 pounds of Boston-area snow in an insulated Styrofoam box – enough for 10 to 15 snowballs, he says. But not if you live in New England or surrounding states."

This is an early example of **prompting**: steering a pretrained model by the form of its input.

---

### CONCEPT-LLM-05 · explanation · Left-to-right (causal) generation
*Chapter 10_Large Language Models (slides), p. 15*

**Student:** What do causal, autoregressive and left-to-right generation mean?

They are three names for the same thing: generating text **one token at a time, each conditioned only on the tokens before it**.

- **Left-to-right:** the order of writing. For English this is left to right; for Arabic, the model predicts in reading order, right to left on the page.
- **Causal:** the prediction at position $t$ depends only on the **past** ($w_{<t}$), never on future tokens. In a transformer this is enforced by the causal attention mask.
- **Autoregressive:** each generated token is **fed back as input** for predicting the next one.

$$P(w_{1:n}) = \prod_{t=1}^{n} P(w_t \mid w_{<t})$$

**The alternative:** **masked language models** (like BERT, Chapter 11) are **non-causal**. They predict a word from both its past **and** future context. That is good for understanding a given text, but they cannot generate text left to right in the same natural way.

GPT-style LLMs are causal models, which is why they are used for generation.

---

### CONCEPT-LLM-06 · explanation · Decoding
*Chapter 10_Large Language Models (slides), p. 18*

**Student:** What is decoding in LLM generation?

**Decoding** is the task of **choosing the next word to generate**, based on the context and the probabilities the model assigns to the possible words.

At each step the model outputs a distribution $P(w \mid w_{<t})$ over the whole vocabulary. Decoding decides which token to actually emit. The chosen token is appended to the context, and the process repeats until an end-of-sequence token or a length limit.

**Main decoding methods:**
- **Greedy decoding:** always pick the most probable word.
- **Beam search:** keep several candidate sequences and pick the best overall; works well for machine translation.
- **Sampling:** pick a random word **according to its probability**, conditioned on the previous choices. This is the **most common** method for LLMs.
- **Variants of sampling** that control the trade-off between quality and diversity: **top-k**, **top-p (nucleus)** and **temperature** sampling.

The same model can produce very different text depending on the decoding method, so it is as much part of the system as the model's weights.

---

### CONCEPT-LLM-07 · comparison · Greedy decoding vs sampling
*Chapter 10_Large Language Models (slides), p. 17-19*

**Student:** Why aren't LLMs used with greedy decoding? How does sampling differ?

**Greedy decoding** always generates the single most likely word:

$$\hat{w}_t = \operatorname{argmax}_{w \in V} P(w \mid w_{<t})$$

It makes a **locally optimal** choice at each step.

**Problems:**
- The chosen words are extremely predictable, so the text is **generic and often repetitive** (models can get stuck in loops).
- It is **deterministic**: the same prompt always gives exactly the same string.
- Locally best choices don't guarantee the best sequence overall.

**Random sampling** picks the next word **at random according to its probability**:

```
i <- 1
w_i ~ p(w)
while w_i != EOS:
    i <- i + 1
    w_i ~ p(w_i | w_<i)
```

($x \sim p(x)$ means "choose $x$ by sampling from $p(x)$").

| | Greedy | Sampling |
|---|---|---|
| Output | deterministic | varies between runs |
| Text | safe but bland, repetitive | more diverse and natural |
| Risk | loops | occasional odd words |

In practice, LLMs use **sampling** (with refinements). **Beam search**, an extension of greedy decoding, is still used where one correct output is expected, as in MT.

---

### CONCEPT-LLM-08 · explanation · The problem with pure random sampling
*Chapter 10_Large Language Models (slides), p. 20*

**Student:** If random sampling mostly picks sensible words, why does it sometimes produce weird sentences?

Random sampling picks each word with exactly the probability the model assigns to it. Mostly, that means **sensible, high-probability words**.

**The problem is the long tail.** The vocabulary has tens of thousands of tokens. Most of them have **tiny probabilities** in any given context, but there are **so many** of them that, **added up**, they form a **large portion** of the distribution.

**Example:** suppose the 10 sensible continuations share 80% of the probability, and 49,990 odd tokens share the remaining 20%, each with a negligible probability. At every step there is a 20% chance of picking *some* odd token. Over a 50-token generation, odd words are almost certain to appear.

Once an odd word is generated, it becomes part of the context, and the rest of the text may go off track.

**The fix:** **truncate or reshape** the distribution before sampling, so that the tail can't be picked:
- **top-k:** keep only the $k$ most probable words,
- **top-p:** keep the smallest set covering probability $p$,
- **temperature:** make the distribution sharper.

---

### CONCEPT-LLM-09 · comparison · Quality vs diversity in sampling
*Chapter 10_Large Language Models (slides), p. 21*

**Student:** In LLM sampling, what is the trade-off between quality and diversity?

Sampling methods differ in which part of the distribution they favour.

**Emphasising high-probability words:**
- **more quality:** more accurate, coherent and factual text,
- **less diversity:** boring, repetitive, predictable.

**Emphasising middle-probability words:**
- **more diversity:** more creative and varied text,
- **less quality:** less factual, possibly incoherent.

| Setting | Quality | Diversity | Good for |
|---|---|---|---|
| Greedy / low temperature / small $k$ or $p$ | high | low | factual QA, code, extraction |
| Moderate settings | balanced | balanced | general chat |
| High temperature / large $k$ or $p$ | lower | high | brainstorming, fiction |

Top-k, top-p and temperature sampling are all ways to **move along this trade-off**: they remove or down-weight the long tail of unlikely words (which hurts quality) while still allowing some randomness (which gives diversity).

There is no single best setting: it depends on the task.

---

### CONCEPT-LLM-10 · explanation · Top-k sampling
*Chapter 10_Large Language Models (slides), p. 22*

**Student:** How does top-k sampling work?

**Top-k sampling** is a simple generalisation of greedy decoding.

1. Choose the number of words $k$.
2. For each word in the vocabulary, use the LM to compute its probability given the context, $p(w_t \mid w_{<t})$.
3. **Sort** the words by probability and **keep only the top $k$**.
4. **Renormalise** the probabilities of these $k$ words so they sum to 1.
5. **Randomly sample** a word from these $k$ words according to the renormalised probabilities.

**Special case:** $k = 1$ is **greedy decoding**.

**Example:** with $k = 3$ and top probabilities *the* 0.4, *a* 0.3, *his* 0.1 (total 0.8), renormalising gives 0.5, 0.375 and 0.125. Every other word gets probability 0.

**Effect:** the long tail of unlikely words is cut off, so the text stays sensible, while sampling among the top $k$ keeps some diversity.

**Weakness:** $k$ is **fixed**. When the distribution is very flat, $k$ words may cover only a little of the probability mass; when it is very peaked, $k$ may include implausible words. Top-p sampling addresses this.

---

### CONCEPT-LLM-11 · comparison · Top-k vs top-p (nucleus) sampling
*Chapter 10_Large Language Models (slides), p. 22-23*

**Student:** What is the difference between top-k sampling and top-p (nucleus) sampling?

**Top-k:** keep a **fixed number** of words, the $k$ most probable, then renormalise and sample.

**Top-p (nucleus):** keep a **fixed share of the probability mass**. The top-p vocabulary $V^{(p)}$ is the **smallest set of words** such that

$$\sum_{w \in V^{(p)}} P(w \mid w_{<t}) \ge p$$

then renormalise and sample from it.

**Why top-p:** with a fixed $k$, the amount of probability covered varies a lot between contexts.

- **Peaked distribution** ("The capital of France is ..."): one word has 0.95. Top-k with $k = 10$ still lets 9 poor candidates in. Top-p with $p = 0.9$ keeps only the one good word.
- **Flat distribution** ("My favourite food is ..."): many words are plausible. Top-k with $k = 10$ cuts off good options. Top-p keeps as many words as needed to reach 90%.

| | Top-k | Top-p |
|---|---|---|
| Kept set size | always $k$ | adapts to the context |
| Parameter | number of words | probability mass |
| Typical values | 40-50 | 0.9-0.95 |

Top-p usually gives better results, and is often combined with temperature.

---

### CONCEPT-LLM-12 · explanation · Temperature sampling
*Chapter 10_Large Language Models (slides), p. 24-27*

**Student:** How does temperature sampling work, and why does a low temperature make the output more predictable?

Instead of truncating the distribution, **reshape** it: divide the logits $\mathbf{u}$ by a temperature $\tau$ before the softmax.

$$\mathbf{y} = \text{softmax}(\mathbf{u} / \tau)$$

**Why it works (low temperature, $\tau < 1$):**
- Dividing by $\tau < 1$ makes the scores **larger** and the differences between them bigger.
- Softmax pushes high values towards 1 and low values towards 0, so larger inputs make the distribution **more peaked**: high-probability words get higher, rare words lower.
- As $\tau \to 0$, the probability of the most likely word approaches 1: sampling becomes **greedy**.
- At $\tau = 1$, the distribution is unchanged.

**Example:** logits $[2, 1, 0]$. With $\tau = 1$: probabilities $[0.67, 0.24, 0.09]$. With $\tau = 0.5$ (logits $[4, 2, 0]$): $[0.87, 0.12, 0.02]$.

**High temperature** ($\tau > 1$) does the opposite: it flattens the distribution and increases diversity.

**Name:** from thermodynamics: a hot system explores many states, a cold one settles into the low-energy (better) states.

**In practice:** $\tau$ is a single fixed value applied to all logits, chosen by tuning for the desired level of diversity and creativity.

---

### CONCEPT-LLM-13 · explanation · Pretraining
*Chapter 10_Large Language Models (slides), p. 29-30*

**Student:** What does pretraining mean for an LLM, and why is it called self-supervised?

**The big idea** behind LLM performance:
1. First **pretrain** a transformer on **enormous amounts of text**.
2. Then **apply it to new tasks** (by prompting or further training).

**The pretraining algorithm is simply next-word prediction:**
1. Take a corpus of text.
2. At each time step $t$:
   - ask the model to **predict the next word**,
   - train it with **gradient descent** to minimise the error in this prediction.

**Self-supervised:** no special gold labels need to be added. The **natural sequence of words is its own supervision**: the correct answer at position $t$ is simply the word at $t+1$. So any raw text can be used, and the amount of training data is limited only by how much text exists.

**Loss:** **cross-entropy**, i.e. the model is trained to minimise the error in predicting the true next word.

**What it learns:** to predict text well, the model must learn grammar, word meaning, facts about the world, and some reasoning patterns. That knowledge is then reused for downstream tasks.

---

### CONCEPT-LLM-14 · explanation · Cross-entropy loss for language modelling
*Chapter 10_Large Language Models (slides), p. 31*

**Student:** What is the cross-entropy loss used to train language models, and why does it reduce to minus the log probability of the correct word?

Cross-entropy measures the difference between the **correct** distribution $\mathbf{y}_t$ and the **predicted** distribution $\hat{\mathbf{y}}_t$ over the vocabulary:

$$L_{CE} = -\sum_{w \in V} \mathbf{y}_t[w] \log \hat{\mathbf{y}}_t[w]$$

(The slide writes $\hat{\mathbf{y}}_t[w]$ in both places; the first factor must be the **true** distribution $\mathbf{y}_t$, otherwise the formula would be the entropy of the prediction, which ignores the correct word.)

**The correct distribution is one-hot:** it "knows" the next word, so it is 1 for the actual next word $w_{t+1}$ and 0 for all others.

So every term of the sum is multiplied by 0 except one, and

$$L_{CE}(\hat{\mathbf{y}}_t, \mathbf{y}_t) = -\log \hat{\mathbf{y}}_t[w_{t+1}]$$

the **negative log probability** the model assigns to the correct next word.

**Examples:** probability 0.9 for the right word gives loss 0.105; probability 0.01 gives 4.6.

The loss for a sequence is the **average** of these per-token losses. Minimising it maximises the probability of the training text.

---

### CONCEPT-LLM-15 · explanation · Teacher forcing in transformer LM training
*Chapter 10_Large Language Models (slides), p. 32-33*

**Student:** How is a transformer language model trained on a sequence, step by step?

**Teacher forcing:**
- At each token position $t$, the model sees the **correct** tokens $w_{1:t}$ and computes the loss $-\log P(w_{t+1})$ for the true next token.
- At position $t+1$, we **ignore what the model predicted** for $w_{t+1}$. We add the **correct** word $w_{t+1}$ to the context and move on.

**Loss for a sequence:** the probability assigned to the correct word at each position gives a cross-entropy loss per item; the loss for the whole training sequence is the **average** over all positions.

**Update:** the network weights are adjusted by gradient descent to minimise this average loss.

**Transformers make this efficient:** thanks to the **causal mask**, the predictions for **all positions** of a sequence are computed **in parallel** in one forward pass. Position $t$ only sees $w_{1:t}$, so this is equivalent to processing the sequence left to right, but far faster than an RNN, which must go step by step.

At generation time there is no gold text, so the model's own outputs are fed back instead.

---

### CONCEPT-LLM-16 · explanation · Filling the context window during LLM training
*Chapter 10_Large Language Models (slides), p. 34-35*

**Student:** How are long documents and batches handled when training large language models?

**Filling the context window:** large models are generally trained with the **full context window filled with text**, e.g. 4,096 tokens or 8,192 tokens (Llama 3).

**Packing:** if documents are **shorter** than the window, **several documents are packed** into one window, separated by a special **end-of-text** token. No positions are wasted on padding.

**Very large batches:** the batch size for gradient descent is usually huge. The largest GPT-3 model used a batch of **3.2 million tokens**. Large batches give stable gradient estimates and use hardware efficiently.

**Parallel and distributed computation:**
- **Within sequences** (intra-sequence): e.g. attention heads and all positions computed in parallel.
- **Across sequences** (inter-sequence): different sequences of the batch processed in parallel on many GPUs or TPUs.
- Resources take turns processing different parts of the batch (time-sharing).

Parallelism and distributed processing are what make training such large models on such large datasets possible at all.

---

### CONCEPT-LLM-17 · explanation · Pretraining data for LLMs
*Chapter 10_Large Language Models (slides), p. 37-38*

**Student:** What data are LLMs pretrained on?

LLMs are mainly trained on **text scraped from the web**, augmented with **more carefully curated** data.

**Common Crawl:** snapshots of the entire web, produced by the non-profit Common Crawl, with **billions of pages**. Various cleaned versions exist:
- **C4 (Colossal Clean Crawled Corpus):** 156 billion tokens of English, **filtered**: deduplicated, with non-natural language such as code removed, and sentences with words from an offensive blocklist removed. Its content is largely patent documents, Wikipedia and news sites.

**Curated corpora:**
- **The Pile:** a pretraining corpus combining many sources (academic, web, books, code, dialogue...).
- **Dolma:** a larger **open** English corpus built with public tools: **three trillion tokens** of web text, academic papers, code, books, encyclopedic material and social media.

**Why the mix matters:** what the model learns depends directly on what it reads. Code makes it better at programming, academic papers at technical writing, and so on. The composition also determines whose language and views are represented, which links to issues of bias, copyright and privacy.

---

### CONCEPT-LLM-18 · explanation · Filtering pretraining data for quality and safety
*Chapter 10_Large Language Models (slides), p. 39*

**Student:** How is pretraining data filtered for quality and safety, and what can go wrong?

**Quality filtering** (quality is subjective):
- **Quality classifiers** assign a score to each document; low-scoring documents are removed.
- Remove unwanted material such as **personally identifiable information (PII)** and adult content.
- **Deduplicate** at many levels: URLs, documents, even individual lines.
- Quality filtering usually **improves** LM performance.

**Safety filtering** (safety is also subjective):
- **Toxicity detection** is used to remove toxic text, with **mixed results**.

**What can go wrong:**
- Toxicity classifiers can **mistakenly flag text written in dialects** such as African American English, so those varieties end up **under-represented** in the training data, and the model handles them worse.
- **LMs trained on toxicity-filtered content are worse at detecting toxicity**, because they have seen less of it.
- "Quality" classifiers trained on, say, Wikipedia-like text may favour one style or community's writing over others.

So filtering involves trade-offs: cleaner data can mean a less representative model.

---

### CONCEPT-LLM-19 · explanation · Legal and ethical problems with web-scraped data
*Chapter 10_Large Language Models (slides), p. 40*

**Student:** What are the problems with scraping training data from the web?

**Copyright:**
- Much of the text in these datasets is **copyrighted**, e.g. fiction and non-fiction books and news articles.
- It is unclear whether the US **fair use** doctrine (which allows copyrighted content to be used for *transformative* purposes) covers LLM training.
- An open legal question: LLMs can generate text that **competes with the market** for the very texts they were trained on. Several lawsuits by authors and newspapers address this.

**Data consent:**
- Website owners can indicate that they **don't want their site crawled**, and recently more sites do so. Respecting this reduces available data; ignoring it raises ethical issues.

**Privacy:**
- Web pages can contain **private information**: addresses, phone numbers, IP addresses.
- Filters usually try to remove sites with lots of private data, but some always remains, and models can memorise and **leak** it.

These issues affect what data can legitimately be used and are why documentation of training data (like corpus datasheets) matters.

---

### CONCEPT-LLM-20 · explanation · Finetuning and post-training
*Chapter 10_Large Language Models (slides), p. 42-44*

**Student:** What is finetuning, and what is continued pretraining?

**Problem:** what if the LLM must work well on a **domain it didn't see much in pretraining**: a specific medical or legal domain, or a language that was rare in the pretraining data?

**Finetuning:** take a **fully pretrained** model and run **additional training passes on new data**.

**Type 1: continued pretraining.**
- Further train **all the parameters** of the model on the new data,
- with the **same method** (next-word prediction) and the **same loss** (cross-entropy) as pretraining,
- as if the new data were simply the **tail end** of the pretraining data.

The course covers four kinds of finetuning: continued pretraining and parameter-efficient finetuning (this chapter), and two more in later chapters (task-specific finetuning of masked LMs, and instruction tuning / alignment).

**Post-training:** everything that happens **after** pretraining is often lumped together under this name.

**Practical access:** finetuning needs the **pretrained weights**. Libraries such as **Hugging Face Transformers** let you load models like BERT or GPT-2 with one call and continue training them on your own data.

---

### CONCEPT-LLM-21 · explanation · Perplexity for evaluating LLMs
*Chapter 10_Large Language Models (slides), p. 48-49*

**Student:** How is perplexity used to evaluate large language models, and what is its main caveat?

**Perplexity** measures how well the LM predicts **unseen text**, exactly as for N-gram models. For a test set of $n$ tokens:

$$\text{Perplexity}_\theta(w_{1:n}) = P_\theta(w_{1:n})^{-\frac{1}{n}} = \sqrt[n]{\frac{1}{P_\theta(w_{1:n})}}$$

It is the **inverse probability** of the test set, **normalised by its length**.

**Interpretation:**
- the higher the probability of the word sequence, the **lower** the perplexity,
- so **lower perplexity = better model**,
- minimising perplexity is the same as maximising probability (and as minimising average cross-entropy: perplexity $= e^{\text{average CE}}$ with natural logs).

**Caveat:** perplexity is **sensitive to length and tokenisation**. A model that splits text into more, smaller tokens has a different $n$ and different per-token probabilities. So perplexity is best used to compare LMs that use the **same tokenizer**.

It measures language-modelling quality only; performance on downstream tasks (MT, summarisation, QA) needs task-specific metrics.

---

### CONCEPT-LLM-22 · explanation · Other factors in evaluating LLMs
*Chapter 10_Large Language Models (slides), p. 50*

**Student:** Besides perplexity and task accuracy, what other factors should be considered when evaluating LLMs?

**Task performance:** perplexity is useful, but we also need accuracy metrics for the **downstream tasks** the model is applied to: machine translation, summarisation, question answering, speech recognition, dialogue.

**Other factors:**

- **Size:** big models need many GPUs and a lot of time to train, and lots of memory to store and run. A smaller model that is nearly as good may be the better choice in practice (cost, latency, running on a laptop or phone).
- **Energy usage:** training and running models consumes energy, measurable in kWh or **kilograms of CO₂ emitted**. This is an environmental cost to report and weigh.
- **Fairness:** benchmarks measure **gendered and racial stereotypes** in model outputs, and **decreased performance** on language from or about particular groups.

So evaluating an LLM is not only "how accurate is it?" but also "what does it cost to build and run?" and "who does it work well for, and who might it harm?".

---

### CONCEPT-LLM-23 · explanation · Scaling laws
*Chapter 10_Large Language Models (slides), p. 52-54*

**Student:** What are scaling laws for large language models?

LLM performance depends mainly on **three factors**:

1. **Model size $N$:** number of parameters, not counting embeddings.
2. **Dataset size $D$:** amount of training data (e.g. Llama 3.1 405B: over 15 trillion tokens).
3. **Compute $C$:** amount of computation for training, in FLOPs (often expressed in petaflop-days).

A model can be improved by adding parameters, more data, or more training. **Scaling laws** (Kaplan et al., 2020) state that the loss follows a **power law** in each factor when the other two are not limiting:

$$L(N) = \left(\frac{N_c}{N}\right)^{\alpha_N}, \qquad L(D) = \left(\frac{D_c}{D}\right)^{\alpha_D}, \qquad L(C) = \left(\frac{C_c}{C}\right)^{\alpha_C}$$

In the initial experiments, $\alpha_N = 0.076$, $\alpha_D = 0.095$ and $\alpha_C = 0.050$. The constants depend on the architecture, tokenisation and vocabulary.

**Use:** scaling laws let developers **predict** early in training what loss they would reach with more data or a bigger model, and so decide how to spend a compute budget.

**Implication:** a power law means **diminishing returns**: each constant improvement in loss needs a multiplicative increase in size, data or compute.

---

### CONCEPT-LLM-24 · explanation · Estimating the number of parameters
*Chapter 10_Large Language Models (slides), p. 55*

**Student:** How can we estimate the number of non-embedding parameters of a transformer, for example GPT-3?

Ignoring biases:

$$N \approx 2\, d\, n_{layer}\, (2 d_{attn} + d_{ff})$$

where $d$ is the model dimension, $d_{attn}$ the size of the self-attention layer, $d_{ff}$ the size of the feedforward layer, and $n_{layer}$ the number of layers.

**Where it comes from (per layer):**
- attention: $W^Q, W^K, W^V, W^O$, each $d \times d_{attn}$: $4 d\, d_{attn}$,
- feedforward: $W_1$ and $W_2$: $2 d\, d_{ff}$.

**With the usual choice** $d_{attn} = d$ and $d_{ff} = 4d$:

$$N \approx 2 d\, n_{layer}(2d + 4d) = 12\, n_{layer}\, d^2$$

**GPT-3:** $n_{layer} = 96$, $d = 12{,}288$:

$$N \approx 12 \times 96 \times 12{,}288^2 \approx 1.74 \times 10^{11} \approx 175 \text{ billion}$$

which matches its official size.

**Note:** embeddings are excluded because the scaling laws are stated in terms of non-embedding parameters. Doubling $d$ quadruples $N$; doubling the number of layers only doubles it.

---

### CONCEPT-LLM-25 · explanation · Parameter-efficient finetuning
*Chapter 10_Large Language Models (slides), p. 56*

**Student:** Why is ordinary finetuning a problem for huge LLMs, and what is parameter-efficient finetuning?

**The problem with full finetuning of huge LLMs:**
- an **enormous number of parameters** to update (billions),
- each gradient step must **backpropagate through many huge layers**,
- it is **expensive in processing power, memory and time**: gradients and optimiser state must be stored for every parameter, often several times the model's own size.

**Parameter-efficient finetuning (PEFT):** efficiently select a **subset of parameters** to update when finetuning:
- **freeze** most of the parameters (don't change them),
- update only a **particular small subset**, or a small number of **new** parameters added to the model.

**Benefits:**
- much less memory and compute, so large models can be adapted on modest hardware,
- the frozen base model can be **shared**, with a small set of task-specific parameters stored per task,
- less risk of overwriting the general knowledge learned in pretraining.

The best-known PEFT method is **LoRA** (low-rank adaptation). QLoRA, which combines LoRA with a quantised base model, is what makes finetuning multi-billion-parameter models feasible on a single GPU.

---

### CONCEPT-LLM-26 · explanation · LoRA
*Chapter 10_Large Language Models (slides), p. 57-59*

**Student:** How does LoRA (low-rank adaptation) work?

**Intuition:** transformers contain many large dense matrices used in multiplications, like $W^Q$, $W^K$, $W^V$, $W^O$. Instead of updating them during finetuning, **freeze them** and **train a low-rank update** with far fewer parameters.

**Setup:** a matrix $W$ of shape $[d \times d_k]$. Full finetuning would learn an update $\Delta W$ of the same shape.

**LoRA:** keep $W$ **frozen** and represent the update as a product of two small matrices:
- $A$ of shape $[d \times r]$,
- $B$ of shape $[r \times d_k]$,
- with a very small rank $r$ (e.g. 1, 2, 4, 8, 16).

During finetuning, **only $A$ and $B$ are trained**. The adapted weight is $W + AB$. (The slide writes $W + BA$, but with these shapes only $AB$ has shape $[d \times d_k]$, matching its forward-pass formula.)

**Forward pass:** instead of $\mathbf{h} = \mathbf{x}W$,

$$\mathbf{h} = \mathbf{x}W + \mathbf{x}AB$$

**Why it works:** the change needed to adapt a model to a new task tends to be **low-rank**: it lies in a few directions.

**Result:** much lower compute and memory cost. After training, $AB$ can be merged into $W$, so there is no extra cost at inference.

---

### CONCEPT-LLM-27 · comparison · Full finetuning vs LoRA
*Chapter 10_Large Language Models (slides), p. 56-60*

**Student:** Compare full finetuning and LoRA, with the numbers from the slides' example.

**Example:** $d_{model} = 512$, $d_k = d_v = 64$, rank $r = 8$.

**Full finetuning of $W^Q$** (shape $512 \times 64$): $512 \times 64 = 32{,}768$ trainable parameters.

**LoRA for $W^Q$:**
- $A_Q$: $512 \times 8 = 4{,}096$
- $B_Q$: $8 \times 64 = 512$
- total $4{,}608$ trainable parameters, about **14%** of the full matrix.

The same applies to $W^K$ and $W^V$. For larger models the savings are much bigger: for a $4096 \times 4096$ matrix with $r = 8$, LoRA trains $65{,}536$ parameters instead of about 16.8 million (0.4%).

| | Full finetuning | LoRA |
|---|---|---|
| Trainable parameters | all | only $A$ and $B$ |
| Pretrained weights | changed | **frozen** |
| Memory for gradients and optimiser | for the whole model | for the small matrices |
| Storage per task | a full copy of the model | a few MB of adapters |
| Inference cost | normal | normal (after merging $AB$ into $W$) |
| Quality | the reference | usually close to it |

This is the approach used in our project's QLoRA training pipeline.

---

### CONCEPT-LLM-28 · explanation · Hallucination
*Chapter 10_Large Language Models (slides), p. 62*

**Student:** What is hallucination in LLMs and why does it happen?

**Hallucination:** an LLM produces text that is **fluent and confident but false**: invented facts, citations, quotes or policies.

**Examples from the slides:**
- **Air Canada** lost a court case after its chatbot **invented a refund policy** for a customer. The airline argued the chatbot itself was liable; the court disagreed.
- People have little protection when an AI **creates and spreads falsehoods about them**.

**Why it happens:** an LLM is trained to produce **probable continuations** of text, not **true** ones. It has no built-in check against a source of facts:
- when it lacks the information, the most "plausible-sounding" continuation may be made up,
- its knowledge is frozen at training time and may be outdated,
- decoding with sampling can pick a wrong but plausible token, after which the model keeps going consistently with it.

**Mitigation:** **retrieval-augmented generation (RAG)**, covered later in the course: retrieve relevant documents and condition the answer on them, so the model can ground its claims and cite sources. Our project's tutor uses this approach.

---

### CONCEPT-LLM-29 · explanation · Toxicity and bias in LLMs
*Chapter 10_Large Language Models (slides), p. 63-64*

**Student:** What harms related to toxicity and bias can LLMs cause?

**Toxicity and abuse:**
- LLMs can generate **toxic language even from completely non-toxic prompts** (e.g. early Bing chat threatening users).
- They can produce **stereotypes and negative attitudes** about demographic groups.
- Cleaning this up has a human cost: contractors in Kenya reported being **traumatised** by screening descriptions of violence and abuse for ChatGPT's development.
- Developers are now much more careful, but the problem is not solved.

**Bias:**
- Training data is **disproportionately written by authors from the US and developed countries**, so other cultures, languages and viewpoints are under-represented.
- LLMs can **amplify** demographic and other biases in their training data:
  - **gender bias** (e.g. associating professions with genders),
  - **bias against ethnic groups**.

**Why it matters:** LLMs are deployed widely, in education, hiring, customer service. Biased or toxic outputs at that scale can reinforce stereotypes and treat groups unfairly. This is why fairness benchmarks are part of LLM evaluation.

---

### CONCEPT-LLM-30 · comparison · Continued pretraining vs parameter-efficient finetuning
*Chapter 10_Large Language Models (slides), p. 43-44, 56-59*

**Student:** What is the difference between continued pretraining and parameter-efficient finetuning such as LoRA?

Both adapt a pretrained LLM to new data. They differ in **which parameters change** and what it costs.

**Continued pretraining**
- Further trains **all the parameters** of the model.
- Uses the **same objective** as pretraining: next-word prediction with cross-entropy, as if the new data were the tail end of the pretraining corpus.
- Good for teaching the model a **new domain or language** in depth (medical or legal text, a language rare in pretraining).
- **Expensive:** gradients and optimiser states for billions of parameters, many GPUs; each adapted model is a full copy.
- Risk of **forgetting** some general knowledge.

**Parameter-efficient finetuning (PEFT), e.g. LoRA**
- **Freezes** almost all parameters; trains only a **small subset** or a few **new** parameters.
- LoRA: for a weight matrix $W$ ($d \times d_k$), learn $A$ ($d \times r$) and $B$ ($r \times d_k$) with small $r$; the adapted weight is $W + AB$.
- Can use any objective, often task data (e.g. instruction-answer pairs).
- **Cheap:** a tiny fraction of the trainable parameters; feasible on one GPU (especially with QLoRA); small adapters stored per task.
- Changes are low-rank, so it is less suited to absorbing very large amounts of new knowledge.

| | Continued pretraining | LoRA / PEFT |
|---|---|---|
| Trainable parameters | all | a small fraction |
| Memory and compute | very high | low |
| Storage per adaptation | full model | small adapter |
| Typical use | new domain / language | task or style adaptation |

---

### CONCEPT-LLM-31 · comparison · Perplexity vs downstream evaluation
*Chapter 10_Large Language Models (slides), p. 48-50*

**Student:** Why isn't perplexity enough to evaluate an LLM, and how does it compare with task-based evaluation?

**Perplexity**
- Measures how well the model **predicts held-out text**: $PP = P(w_{1:n})^{-1/n}$, lower is better.
- **Intrinsic:** needs only raw text, no labels; cheap to compute; useful during training and for comparing language models.
- **Limits:**
  - depends on the **tokeniser** and length normalisation, so it is only comparable between models with the **same tokeniser**;
  - it says nothing directly about whether the model can **translate, summarise, answer questions** or follow instructions;
  - a model can predict typical web text well and still hallucinate facts or behave unhelpfully.

**Downstream (task-based) evaluation**
- Measures performance on the **tasks the model is used for**: MT, summarisation, question answering (exact match, F1, MMLU accuracy), dialogue.
- **Extrinsic:** closer to what users care about; comparable across models with different tokenisers.
- Needs **labelled benchmarks**; scores can be inflated if test items leaked into pretraining data.

| | Perplexity | Task metrics |
|---|---|---|
| Type | intrinsic | extrinsic |
| Needs labels | no | yes |
| Comparable across tokenisers | no | yes |
| Reflects usefulness | indirectly | directly |

**Beyond accuracy:** the slides add **size**, **energy use** (kWh, kg of CO₂) and **fairness** (stereotypes, performance gaps between groups) as factors for judging an LLM.

---

### CONCEPT-MLM-01 · explanation · Bidirectional transformer encoders
*Chapter 11_Masked Language Models (slides), p. 3, 5*

**Student:** What is a bidirectional transformer encoder?

A **bidirectional transformer encoder** is a pretrained language model in which every token can attend to **all other tokens in the input**, both to its **left and to its right**.

**How it is trained:** instead of predicting the following word, we **mask** a word in the middle of the text and ask the model to **guess it from the words on both sides**. This is called **masked language modelling (MLM)**.

**What it is for:** its focus is on **computing contextualised representations** of the tokens of an input sequence: one output vector per token, informed by the whole sentence. These representations are useful in many NLP applications such as classification, tagging and question answering.

**What it is not for:** it produces an encoding for each input token but is generally **not used to generate running text** by decoding or sampling, since it was never trained to predict text left to right.

**The best-known example** is **BERT**: *Bidirectional Encoder Representations from Transformers*. Other examples include RoBERTa and the multilingual XLM-RoBERTa.

---

### CONCEPT-MLM-02 · comparison · Causal vs bidirectional self-attention
*Chapter 11_Masked Language Models (slides), p. 5, 8*

**Student:** How does self-attention in a bidirectional encoder differ from self-attention in a causal (decoder) language model?

**Causal self-attention (GPT-style):**
- Each output is computed using **only the information seen earlier** in the context: token $i$ attends to tokens $1 \dots i$.
- This is enforced by a **mask** that sets the scores of future positions to $-\infty$ before the softmax (the upper triangle of $QK^\top$).
- Needed because the model is trained to **predict the next word**, which must not be visible.

**Bidirectional self-attention (BERT-style):**
- Each output is computed using **all inputs, both before and after** the current one.
- The computation is the same, with the mask **removed**:

$$\text{SelfAttention}(Q, K, V) = \text{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}\right)V$$

so the full $N \times N$ matrix of scores $\mathbf{q}_i \cdot \mathbf{k}_j$ is used.

| | Causal | Bidirectional |
|---|---|---|
| Context for token $i$ | left only | left and right |
| Mask | upper triangle masked | none |
| Training objective | next-word prediction | masked-word prediction |
| Main use | generation | representations, understanding |

**Example:** in "The **bank** raised interest rates", a causal model building the vector for *bank* cannot see *interest rates*; a bidirectional encoder can, and so gets the financial sense.

---

### CONCEPT-MLM-03 · comparison · Pretraining vs fine-tuning of a masked LM
*Chapter 11_Masked Language Models (slides), p. 21-27*

**Student:** What is the difference between the pretraining phase and the fine-tuning phase of a model like BERT?

**Pretraining**
- **Data:** huge amounts of **unannotated** text (3.3 billion words for BERT, about 300 billion tokens for XLM-R).
- **Objective:** **self-supervised**: masked language modelling (plus next sentence prediction in BERT).
- **What is trained:** **all** parameters of the encoder, plus the MLM output layer $W_V$.
- **Result:** a general model with rich **contextual representations** of words and sentences, not tied to any task.
- **Cost:** very high, done once, usually by a large lab.

**Fine-tuning**
- **Data:** a much smaller **labelled** dataset for one application (e.g. sentences with sentiment labels).
- **Objective:** **supervised** cross-entropy on the task labels.
- **What is trained:** a new lightweight **classifier head** ($W_C$ on $\mathbf{z}_{CLS}$, or $W_K$ per token), and optionally the pretrained weights, often only the final few layers.
- **Result:** a model specialised for the task.
- **Cost:** low; feasible on one GPU.

| | Pretraining | Fine-tuning |
|---|---|---|
| Labels | none | task labels |
| Data size | billions of tokens | thousands of examples |
| Parameters updated | all | head (+ some layers) |
| Knowledge | general language | task-specific |

Together they form the **pretrain-finetune paradigm**, an instance of **transfer learning**.

---

### CONCEPT-MLM-04 · explanation · Why BERT uses only an encoder
*Chapter 11_Masked Language Models (slides), p. 6*

**Student:** Why does BERT use only the encoder part of the transformer and no decoder?

The original transformer for translation has two parts:
- an **encoder** that reads the input text,
- a **decoder** that produces an output (the prediction for the task, e.g. the translation).

**BERT's goal is different:** it is meant to produce **representations** of the input, a *language model* in the sense of an encoding of the text, not to generate a new text. So **only the encoder is necessary**.

**What the encoder does:** it uses self-attention to map the input embeddings $(\mathbf{x}_1, \dots, \mathbf{x}_n)$ to output embeddings $(\mathbf{a}_1, \dots, \mathbf{a}_n)$ **of the same length**. Each output vector has been contextualised using information from the **entire input sequence**.

**Consequence:** BERT produces an encoding for every input token but is generally **not used to produce running text** by decoding or sampling. For a task, a small **classifier head** is placed on top of these outputs: one for the whole sequence ([CLS]) or one per token.

Decoder-only models (GPT) are used for generation; encoder-decoder models (the original transformer, T5) for mapping one text to another.

---

### CONCEPT-MLM-05 · explanation · BERT's size and architecture
*Chapter 11_Masked Language Models (slides), p. 9*

**Student:** What are the main architecture numbers of the original BERT, and how does XLM-RoBERTa compare?

**Original English BERT (base):**
- an **English-only subword vocabulary** of **30,000 tokens** (WordPiece),
- hidden layers of size **768**,
- **12 layers** of transformer blocks, each with **12 bidirectional attention heads**,
- about **100 million parameters**,
- input window of 512 tokens.

**Multilingual XLM-RoBERTa (large):**
- a multilingual subword vocabulary of **250,000 tokens** (it must cover 100 languages),
- **24 layers** with **16 attention heads** each,
- hidden size **1024**,
- input context window of **512 tokens**,
- about **550 million parameters**.

**Why the vocabulary matters for size:** the embedding matrix has $|V| \times d$ entries. For XLM-R that is $250{,}000 \times 1024 \approx 256$ million parameters, almost half of the model, just to represent tokens of 100 languages.

**Per-head dimension:** in BERT, $768 / 12 = 64$; in XLM-R, $1024 / 16 = 64$. Both keep the usual 64-dimensional heads.

These encoders are much smaller than today's generative LLMs (billions of parameters), so they are still popular for classification tasks where speed matters.

---

### CONCEPT-MLM-06 · explanation · The input length of BERT
*Chapter 11_Masked Language Models (slides), p. 10*

**Student:** Why do BERT and XLM-RoBERTa use a fixed input size of 512 tokens?

The size of the input layer dictates the complexity of the model.

**The constraint:** in a transformer, both **time and memory grow quadratically** with the input length $N$: self-attention computes a score for every pair of tokens, an $N \times N$ matrix in every head of every layer.

**The trade-off:** the input length should be
- **long enough** to provide sufficient context for the model to function (a sentence pair, a paragraph), and yet
- still **computationally tractable** to train on large data.

For BERT and XLM-RoBERTa, a fixed input size of **512 subword tokens** was chosen.

**Consequences:**
- Doubling the window to 1024 would multiply the attention cost by about 4.
- Longer documents must be **truncated** or split into chunks of at most 512 tokens (minus the special tokens [CLS] and [SEP]) and processed separately.
- During pretraining, inputs are filled up to this length (sentence pairs or packed contiguous sentences).

This is one reason why, for tasks on long documents, retrieval systems split texts into passages before encoding them.

---

### CONCEPT-MLM-07 · explanation · Masked language modelling
*Chapter 11_Masked Language Models (slides), p. 12-14*

**Student:** What is masked language modelling and why can't bidirectional encoders be trained with next-word prediction?

**Why not next-word prediction:** a causal LM is trained by iteratively predicting the next word. This does **not work for a bidirectional encoder**: since every token sees the whole input, **the next word is already given in the context**. The model could simply copy it.

**The alternative:** train the encoder by **predicting missing elements** of a text. Given an input sequence with one or more elements hidden, the task is to predict them. For each missing item, the model must produce a probability distribution over the vocabulary.

**Masked Language Modelling (MLM)**, the original approach:
1. Take **unannotated text** from a large corpus (no labels needed: self-supervised).
2. Select a **random sample of tokens** from each training sequence.
3. Hide or corrupt them (mostly by replacing them with a special **[MASK]** token).
4. Train the model to predict the **original tokens** at those positions, using the context on **both sides**.

**Training signal:** the cross-entropy loss on these predictions drives the training of **all** the parameters of the model.

It works like a cloze test: "Thanks for all the [MASK]" → *fish*.

---

### CONCEPT-MLM-08 · explanation · The 80/10/10 masking scheme
*Chapter 11_Masked Language Models (slides), p. 13*

**Student:** In BERT's masked language modelling, why are some selected tokens replaced with random words or left unchanged instead of all being replaced with [MASK]?

**BERT's scheme:** **15%** of the input tokens of each training sequence are sampled for learning. Of these:
- **80%** are replaced with the special token **[MASK]**,
- **10%** are replaced with **another token from the vocabulary**, randomly sampled according to unigram probabilities,
- **10%** are **left unchanged**.

The model must predict the original token at every sampled position.

**Why not always [MASK]?**
- **[MASK] never appears at fine-tuning or test time.** If the model only ever predicted at [MASK] positions, it could learn to produce good representations only for masked slots and neglect real tokens. Mixing in real tokens reduces this **mismatch between pretraining and use**.
- **Random replacements** force the model to check every token against its context: it cannot assume a visible word is correct, so it builds good representations for all positions.
- **Unchanged tokens** make sure the model also learns representations of actual observed words, biased towards keeping a correct word.

**Example:** for "So long and thanks for all the fish", *long* and *thanks* may be masked, *the* replaced by *apricot*, and the model must recover all three.

---

### CONCEPT-MLM-09 · explanation · The MLM loss
*Chapter 11_Masked Language Models (slides), p. 16-17*

**Student:** How is the loss computed for masked language modelling?

**Producing predictions:** for each **sampled** position $i$, the output vector $\mathbf{z}_i$ of the final transformer layer is multiplied by a learned set of classification weights $W_V \in \mathbb{R}^{|V| \times d_h}$ and passed through a softmax:

$$\mathbf{y}_i = \text{softmax}(W_V \mathbf{z}_i)$$

giving a distribution over the vocabulary.

**Loss for one sampled token** $x_i$ (cross-entropy with the original token):

$$L_{MLM}(x_i) = -\log P(x_i \mid \mathbf{z}_i)$$

**Loss for a training sequence**, with $M$ the set of sampled tokens: the **average** over the sampled items,

$$L_{MLM} = -\frac{1}{|M|}\sum_{i \in M} \log P(x_i \mid \mathbf{z}_i)$$

The gradients for the weight updates are based on this average.

**Important:** **all** input tokens take part in self-attention (they provide the context), but **only the tokens in $M$ contribute to the loss**. In "So long and thanks for all the fish" with *long*, *thanks* and *the* sampled, the other five words give no loss term.

Since only about 15% of positions are learned from, MLM uses training data less efficiently than next-word prediction, where every position counts.

---

### CONCEPT-MLM-10 · explanation · Next sentence prediction
*Chapter 11_Masked Language Models (slides), p. 18-20*

**Student:** What is next sentence prediction (NSP) in BERT and why was it introduced?

**Motivation:** masked-word prediction produces good **word-level** representations. But many applications depend on the **relationship between two sentences**:
- **paraphrase detection:** do the two sentences have similar meanings?
- **entailment:** does one sentence entail or contradict the other?
- **discourse coherence:** do two neighbouring sentences form a coherent discourse?

To capture this kind of knowledge, BERT added a second objective: **Next Sentence Prediction (NSP)**.

**Training data:** pairs of sentences.
- **50%** are **positive pairs**: the second sentence really follows the first in the corpus.
- **50%**: the second sentence is **randomly selected** from elsewhere in the corpus.

**Input:** `[CLS] sentence A [SEP] sentence B [SEP]`.

**Prediction:** the final-layer output vector $\mathbf{z}_{CLS}$ of the [CLS] token is multiplied by learned weights $W_{NSP} \in \mathbb{R}^{2 \times d_h}$ and passed through a softmax, giving a two-class prediction (IsNext / NotNext). The NSP loss is the cross-entropy of this prediction.

**Later finding:** RoBERTa dropped NSP and trained on contiguous text only, without loss of performance, so the objective is not essential.

---

### CONCEPT-MLM-11 · explanation · The [CLS] and [SEP] tokens
*Chapter 11_Masked Language Models (slides), p. 19, 24*

**Student:** What are the [CLS] and [SEP] tokens in BERT used for?

BERT adds two special tokens to the vocabulary and inserts them after subword tokenisation.

**[CLS]** ("classification")
- **Prepended** to the start of every input sequence, both during pretraining and when encoding.
- Its **final-layer output vector** $\mathbf{z}_{CLS}$ is used to **represent the entire input sequence**: a **sentence embedding**.
- In pretraining, it carries the **next sentence prediction**.
- In fine-tuning, it is the input to the **classifier head** for sequence classification (e.g. sentiment).
- Because attention is bidirectional, [CLS] can attend to every token, so its vector can summarise the whole input.

**[SEP]** ("separator")
- Placed **between the two sentences** of a pair, and **after the final token** of the second sentence.
- Tells the model where one segment ends and the next begins.
- In RoBERTa-style training, an extra separator also marks document boundaries when contiguous sentences from several documents are packed into one input.

**Example input:**
`[CLS] the cat sat on the mat [SEP] it was very comfortable [SEP]`

(BERT also adds a segment embedding to tell tokens of sentence A from those of sentence B.)

---

### CONCEPT-MLM-12 · explanation · Training data and regime of masked LMs
*Chapter 11_Masked Language Models (slides), p. 21*

**Student:** How was BERT trained in practice, and how did RoBERTa change the training regime?

**Data:**
- The original BERT models were trained on about **3.3 billion words** (books and English Wikipedia).
- Modern masked LMs use much larger web-text datasets: **XLM-RoBERTa** was trained on about **300 billion tokens in 100 languages**.

**Original BERT regime:**
1. Select **pairs of text segments** according to the NSP **50/50 scheme** (true next segment or random segment).
2. Keep pairs whose combined length is **under 512 tokens**.
3. **Mask** tokens within these pairs with the MLM approach (15%, 80/10/10).
4. The final loss **combines the MLM and NSP losses**.

**RoBERTa regime:**
- **Drops next sentence prediction.**
- Instead of sampling sentence pairs, the input is simply a series of **contiguous sentences**.
- If the document ends before 512 tokens, an **extra separator token** is added and sentences from the **next document** are packed in until the input reaches 512 tokens.
- The loss is MLM only.

RoBERTa also trained longer, on more data and with larger batches. These changes alone gave better results than BERT, showing that the original model was under-trained.

---

### CONCEPT-MLM-13 · explanation · Fine-tuning and transfer learning
*Chapter 11_Masked Language Models (slides), p. 23*

**Student:** What does fine-tuning a pretrained encoder mean, and why is it a form of transfer learning?

**Why pretraining helps:** pretrained LMs extract **generalisations from huge amounts of text** that are useful for many NLP applications.

**Fine-tuning:** take the network learned during pretraining and **train it further**, via an **added neural classifier** that takes the top layer of the network as input, to perform a task such as sequence classification or named entity tagging.

- The **pretraining phase** learns rich representations of word meaning, so the model can more easily learn the requirements of a **downstream language understanding task**.
- The **fine-tuning phase** uses **labelled data** for the application to train the additional **task-specific parameters**. It either **freezes** the pretrained parameters or makes only **minimal adjustments** to them.

**Transfer learning:** the **pretrain-finetune paradigm** is an instance of transfer learning: knowledge is learned in one task or domain (predicting masked words on general text), then **applied (transferred)** to solve a new task (e.g. sentiment classification).

**Practical benefit:** a task with only a few thousand labelled examples can reach high accuracy, because most of the linguistic knowledge comes from pretraining on unlabelled text.

---

### CONCEPT-MLM-14 · explanation · Sequence classification with BERT
*Chapter 11_Masked Language Models (slides), p. 24-26*

**Student:** How is BERT fine-tuned for a sequence classification task such as sentiment analysis?

**Representing the sequence:** classification needs a single representation of the whole input. In BERT this is the **final-layer output vector of the [CLS] token**, $\mathbf{z}_{CLS}$, the sentence embedding.

**Classifier head:** learn a weight matrix $W_C$ that maps $\mathbf{z}_{CLS}$ to scores over the classes, then apply a softmax:

$$\mathbf{y} = \text{softmax}(W_C\, \mathbf{z}_{CLS})$$

For three-way sentiment (positive, negative, neutral) with hidden size $d_h$: $W_C \in \mathbb{R}^{3 \times d_h}$. For BERT-base that is $3 \times 768 = 2{,}304$ weights.

**Training:** requires **supervised data**: input sequences labelled with the correct class. The **cross-entropy loss** between the softmax output and the correct answer is used to learn $W_C$, in the usual way.

**Classifying a new document:**
1. pass the text through the pretrained model to get $\mathbf{z}_{CLS}$,
2. multiply by $W_C$,
3. apply the softmax and take the most probable class.

The classifier head can be a single linear layer (logistic regression) or a small feedforward network.

---

### CONCEPT-MLM-15 · comparison · Frozen encoder vs full fine-tuning
*Chapter 11_Masked Language Models (slides), p. 23, 27*

**Student:** When fine-tuning BERT for classification, should the pretrained weights be frozen or updated?

**Option 1: freeze the pretrained LM, train only the classifier head $W_C$**
- The loss updates only the new weights.
- Very cheap: few parameters, no gradients through the 12 layers.
- The encoder acts as a fixed feature extractor.
- Works if the pretrained [CLS] representation already captures what the task needs.

**Option 2: update the pretrained LM as well**
- The loss is backpropagated into the transformer, so the **representations themselves adapt** to the task.
- Usually gives **better accuracy**.
- More expensive, needs care with learning rate (small) to avoid destroying pretrained knowledge.

**In practice (slides):** reasonable classification performance is typically achieved with **only minimal changes to the LM parameters**, often limited to **updates over the final few layers** of the transformer.

| | Head only | Final layers + head | All layers |
|---|---|---|---|
| Trainable parameters | thousands | millions | ~100M (BERT-base) |
| Cost | lowest | medium | highest |
| Accuracy | lower | good | usually best |
| Risk of forgetting | none | small | larger |

The choice depends on the amount of labelled data and compute; with little data, updating fewer layers reduces overfitting.

---

### CONCEPT-MLM-16 · explanation · Sequence labelling with BERT
*Chapter 11_Masked Language Models (slides), p. 28-29*

**Student:** How is a bidirectional encoder used for sequence labelling tasks like POS tagging or named entity recognition?

Sequence labelling follows the same classification idea, but **per token** instead of per sequence.

**Method:**
1. Pass the sentence through the pretrained encoder.
2. Take the **final output vector $\mathbf{z}_i$ for each input token**.
3. Pass each $\mathbf{z}_i$ to a simple **$k$-way classifier**, where $k$ is the number of possible tags:

$$\mathbf{y}_i = \text{softmax}(W_K\, \mathbf{z}_i), \qquad W_K \in \mathbb{R}^{k \times d_h}$$

4. Take the **argmax tag** for each token as the output.

With a single feedforward layer and softmax, $W_K$ is the only additional set of weights to learn (e.g. for 17 universal POS tags and BERT-base: $17 \times 768$ weights).

**Training:** cross-entropy between each predicted tag distribution and the gold tag, averaged over tokens, using labelled data.

**Why bidirectional encoders are good at this:** the tag of a word often depends on words to its **right** as well as its left ("They **can** fish" vs "a **can** of fish"), and every $\mathbf{z}_i$ sees the whole sentence.

**Subword detail:** if a word is split into several subwords, usually only the first subword's prediction is used as the word's tag.

---

### CONCEPT-MLM-17 · comparison · Masked LMs vs causal LMs
*Chapter 11_Masked Language Models (slides), p. 3, 12*

**Student:** Compare masked language models like BERT with causal language models like GPT.

**Causal LMs (GPT)**
- **Decoder-only** transformer with a **causal mask**: each token sees only previous tokens.
- Trained by **next-word prediction**; every position contributes to the loss.
- Naturally **generate text** left to right.
- Used for chat, completion, translation via prompting.

**Masked LMs (BERT)**
- **Encoder-only** transformer, **bidirectional** attention: each token sees the whole input.
- Trained by **masked-word prediction** (plus NSP in BERT): only the ~15% sampled tokens contribute to the loss.
- Produce **contextual representations** of each token; not used to generate running text.
- Used by fine-tuning a small head for classification, tagging, extractive QA, retrieval.

| | Causal LM | Masked LM |
|---|---|---|
| Context | left only | left and right |
| Objective | predict next word | predict masked words |
| Output used | next-token distribution | token / [CLS] vectors |
| Typical use | generation | understanding tasks |
| Typical size | billions of parameters | ~100M-550M |

**Rule of thumb:** to *understand or label* a given text, a masked LM is efficient and strong; to *produce* text, use a causal LM.

---

### CONCEPT-MLM-18 · explanation · MLM worked example
*Chapter 11_Masked Language Models (slides), p. 15-16*

**Student:** Walk through the masked language modelling example 'So long and thanks for all the fish'.

**Step 1: sample tokens.** Three tokens are selected for learning: *long*, *thanks* and *the*.

**Step 2: corrupt them.**
- *long* → **[MASK]**
- *thanks* → **[MASK]**
- *the* → **apricot** (a random token)

Input: "So [MASK] and [MASK] for all apricot fish".

**Step 3: embed.** Each token's word embedding is retrieved from the embedding matrix and **added to its positional embedding**.

**Step 4: encode.** The sequence goes through the stack of **bidirectional transformer blocks**, giving an output vector $\mathbf{z}_i$ for every position.

**Step 5: predict.** For each of the three sampled positions only, compute $\mathbf{y}_i = \text{softmax}(W_V \mathbf{z}_i)$, a distribution over the vocabulary.

**Step 6: loss.** Take $-\log$ of the probability of the **original** word at each position: $-\log P(\text{long})$, $-\log P(\text{thanks})$, $-\log P(\text{the})$, and average the three.

The other five words (*So, and, for, all, fish*) serve as context in self-attention but **play no role in the training loss**. In BERT these would actually be subword tokens.

---

### CONCEPT-MLM-19 · explanation · Sentence embedding
*Chapter 11_Masked Language Models (slides), p. 24*

**Student:** What is a sentence embedding in BERT?

A **sentence embedding** is a single vector that stands for an **entire input sequence**, as opposed to the per-token vectors.

**Why it's needed:** sequence classification applications (sentiment, topic, spam detection) must make one decision for a whole input, so they need one **consolidated representation**.

**How BERT provides it:**
- An additional token, **[CLS]**, is added to the vocabulary.
- It is **prepended** to the start of every input sequence, during pretraining and encoding alike.
- Its **output vector in the final layer**, $\mathbf{z}_{CLS}$, represents the entire input sequence.

**Why [CLS] can summarise the sentence:** with bidirectional attention, the [CLS] position attends to every token in every layer, so its final vector gathers information from the whole input. Pretraining with next sentence prediction, which is computed from $\mathbf{z}_{CLS}$, and fine-tuning push it to encode what is needed.

**Use:** $\mathbf{z}_{CLS}$ serves as the input to a **classifier head**, a logistic regression or neural classifier that makes the decision.

**Alternative:** averaging (mean-pooling) all the output token vectors is another common way to get a sentence vector, often used for semantic similarity and retrieval.

---

### CONCEPT-MLM-20 · explanation · Subword tokenisation in masked LMs
*Chapter 11_Masked Language Models (slides), p. 9, 14-15*

**Student:** How is input text prepared before it enters BERT?

**1. Subword tokenisation.** The original text is first tokenised with a **subword model** (WordPiece for BERT, with a 30,000-token vocabulary; SentencePiece for XLM-RoBERTa, 250,000 tokens). Rare words are split into pieces, e.g. *unaffable* → *un*, *##aff*, *##able*, so there are no unknown words.

**2. Special tokens.** **[CLS]** is prepended, **[SEP]** is placed between segments and at the end.

**3. Truncation / packing.** The sequence must fit in the fixed **512-token** window.

**4. Masking (pretraining only).** The tokens sampled for MLM are chosen **from among the tokenised inputs**, so a single subword can be masked, not necessarily a whole word.

**5. Embeddings.** For each token, the **word (token) embedding** is retrieved from the embedding matrix and **combined (added) with a positional embedding**; BERT also adds a segment embedding (sentence A or B). The result is the input to the transformer.

**Why subwords:** a fixed, moderate vocabulary covers any word, including rare words, typos and many languages. The cost is that words may be split into several tokens, which tasks like tagging must handle.

---

### CONCEPT-MLM-21 · comparison · BERT vs RoBERTa
*Chapter 11_Masked Language Models (slides), p. 21*

**Student:** What are the differences between BERT and RoBERTa?

RoBERTa ("Robustly optimised BERT approach") keeps BERT's **architecture** but changes **how it is trained**.

**BERT**
- Objectives: **MLM + next sentence prediction**, losses combined.
- Inputs: **pairs of segments**, sampled with the 50/50 NSP scheme, under 512 tokens.
- Data: about 3.3 billion words (books + Wikipedia).

**RoBERTa**
- Objective: **MLM only**; NSP is dropped.
- Inputs: **contiguous sentences**; when a document ends before 512 tokens, a separator is added and the next document's sentences are packed in until 512 tokens.
- Trained **longer**, on **much more data**, with larger batches (and dynamic masking: a new mask each time a sequence is seen).

| | BERT | RoBERTa |
|---|---|---|
| Architecture | encoder | same encoder |
| NSP | yes | no |
| Input construction | sentence pairs | packed contiguous text |
| Training data | ~3.3B words | much larger |
| Results | baseline | better on most benchmarks |

**Lesson:** NSP was not needed, and much of the improvement came from simply training more. **XLM-RoBERTa** applies the RoBERTa recipe to 100 languages.

---

### CONCEPT-MLM-22 · explanation · Paraphrase, entailment and coherence
*Chapter 11_Masked Language Models (slides), p. 18*

**Student:** What sentence-pair tasks motivated next sentence prediction?

Some NLP applications are about the **relationship between two sentences**, not single words:

**Paraphrase detection:** do the two sentences have **similar meanings**?
- "The company bought the startup." / "The startup was acquired by the company." → paraphrase.

**Entailment** (natural language inference): does the first sentence **entail** the second, **contradict** it, or neither?
- "A man is playing a guitar on stage." → "A man is performing music." (entailment)
- → "The man is asleep." (contradiction)

**Discourse coherence:** do two **neighbouring sentences** form a coherent discourse?
- "I missed the bus. So I was late for class." → coherent.
- "I missed the bus. Penguins live in Antarctica." → not coherent.

**Why word-level MLM is not enough:** predicting masked words teaches representations of tokens in context, but not explicitly whether two whole segments belong together.

**BERT's answer:** the **next sentence prediction** objective, with the input `[CLS] A [SEP] B [SEP]`. At fine-tuning, the same input format is used for these tasks, with a classifier on $\mathbf{z}_{CLS}$ predicting the relation label.

---

### CONCEPT-MLM-23 · comparison · Fine-tuning an encoder vs prompting an LLM for classification
*Chapter 11_Masked Language Models (slides), p. 23-27*

**Student:** For a text classification task, when should I fine-tune a BERT-style encoder instead of prompting a large generative LLM?

**Fine-tuned encoder (BERT, RoBERTa, XLM-R)**
- Add a small **classifier head** on $\mathbf{z}_{CLS}$ ($W_C \in \mathbb{R}^{c \times d_h}$) and train with cross-entropy on **labelled examples**, updating the head and often the final few layers.
- Needs a labelled training set (typically hundreds to thousands of examples).
- **Small and fast:** about 100M-550M parameters, cheap to run on many texts.
- Outputs a **probability for each class**: easy to threshold and evaluate.
- Usually very accurate on a well-defined task with enough data.

**Prompted generative LLM**
- Describe the task in a prompt ("The sentiment of this review is:") and read the predicted word or answer.
- Needs **no labelled training data**, or just a few examples in the prompt.
- **Large and slower**: billions of parameters, cost per query.
- Output is text that must be mapped to a label; may be inconsistent.
- Flexible: easy to change the label set or task description.

| | Fine-tuned encoder | Prompted LLM |
|---|---|---|
| Labelled data | needed | none / few |
| Inference cost | low | high |
| Accuracy with enough data | usually higher | lower or similar |
| Changing the task | retrain | edit the prompt |

**Rule of thumb:** with a fixed label set, a decent labelled dataset and lots of texts to classify, fine-tune an encoder. With little data or a frequently changing task, prompt an LLM, and perhaps use it to create labels for training an encoder later.

---

### CONCEPT-QA-01 · explanation · Question answering systems
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 2*

**Student:** What are question answering systems and what kind of questions do they usually focus on?

**Question answering systems (QAS)** are designed to **fill human information needs**: a user asks a question in natural language and the system returns an answer, not just a list of documents.

**Link with search engines:** most information is stored as text (web pages, books, emails), so QA is closely related to the task behind search engines: finding the text that contains the answer.

**Factoid questions:** QA systems often focus on questions that can be answered with **simple facts** expressed in short or medium-length texts. They typically start with *what*, *where*, *when*, *who*:
- *What time does the Bardo Museum open?*
- *Where does the energy in a nuclear explosion come from?*
- *When did Algeria get its independence?*

The answer is usually a short span: a time, a place, a date, a name.

**Modern approaches:**
1. **Prompt an LLM** with the question and take its generated continuation as the answer.
2. **Retrieval-augmented generation (RAG):** first retrieve relevant documents with **information retrieval**, then have an LLM generate an answer from them. This is now the most common approach.

---

### CONCEPT-QA-02 · explanation · Answering questions by prompting an LLM
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 3*

**Student:** How can a pretrained LLM answer a factoid question directly, and what assumption does this rely on?

**Method:** give a causal language model (usually one finetuned on question/answer data) a prompt containing the question, such as

> Q: Where is the Louvre Museum located? A:

and let it do **conditional generation** from this prefix. The generated continuation (*Paris, France*) is taken as the answer.

Formally, the model computes

$$p(x_1, \dots, x_n) = \prod_{i=1}^{n} p(x_i \mid [Q{:}]; q; [A{:}]; x_{<i})$$

**The assumption:** during pretraining, the LLM has **read a great many facts**, presumably including the location of the Louvre, and has **encoded this information in its parameters**. Answering is then a matter of recalling it.

**When it works:** popular, stable facts that appear many times in web text.

**When it fails:**
- rare facts or specialised domains (the model may **hallucinate** a plausible answer),
- **recent** events that happened after the model's training data was collected,
- **proprietary** data (company documents, personal emails, medical records) that the model never saw,
- the model cannot show **evidence** for its answer.

These problems are why retrieval-augmented generation is usually preferred.

---

### CONCEPT-QA-03 · explanation · Hallucination and calibration in QA
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 4*

**Student:** What does it mean for a QA system to be calibrated, and why does it matter for LLMs?

**Hallucination:** when asked questions, LLMs can **make up answers that sound reasonable**. The problem is serious in specialised areas: Dahl et al. (2024) found that LLMs asked about the **legal domain** (e.g. particular legal cases) hallucinated **69% to 88%** of the time.

**Why it's hard to detect:** it is not always possible to tell when an LLM is hallucinating, partly because LLMs are **not well calibrated**.

**Calibration:** in a **calibrated** system, the **confidence** of the system in its answer is **highly correlated with the probability that the answer is correct**.
- If it says it is 90% confident, it should be right about 90% of the time.
- If it says it is 50% confident, it should be right about half the time.

**Why it matters:** if a calibrated system is wrong, its confidence will at least be low, so it can **hedge** its answer ("I'm not sure, but...") or the application can refuse or ask for verification. A poorly calibrated LLM states false answers with the same fluent confidence as true ones, so users can't tell them apart.

**Mitigation:** grounding answers in retrieved documents (RAG), so the user can check the source.

---

### CONCEPT-QA-04 · explanation · Why RAG is needed
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 5-6, 40*

**Student:** Why is retrieval-augmented generation the most common way to do question answering with LLMs?

Simple prompting of an LLM is useful for many factoid questions but is **not a complete solution** for QA:

1. **Hallucination:** the model can invent plausible but false answers.
2. **No evidence:** it cannot show the user the **text supporting** its answer.
3. **Proprietary data:** it cannot answer questions about data it never saw: personal emails, medical records, internal company documents.
4. **Rapidly changing information:** a static LLM has no information from **after its training data**, e.g. about an event last week.

**RAG** addresses these by first using **information retrieval** to find documents likely to contain the answer, then having an LLM **generate an answer conditioned on them**.

**Benefits:**
- The answer is **grounded in facts** from a curated collection.
- The system can give the answer **together with the passage or document** it came from, which helps users trust it, or spot when it's wrong.
- Retrieval works on **any data we choose**, including private legal or medical data.
- Updating knowledge only requires updating the document collection, not retraining the model.

Our course tutor works this way: it retrieves from the course slides before answering.

---

### CONCEPT-QA-05 · explanation · Basic information retrieval terminology
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 7*

**Student:** In information retrieval, what are a document, a collection, a term and a query?

**Information retrieval (IR):** the field covering the retrieval of all forms of media based on **user information needs**. The resulting system is often called a **search engine**.

**Ad hoc retrieval:** the setting studied here. A user poses a **query** to the system, which returns an **ordered (ranked) set of documents** from some collection.

**Key terms:**
- **Document:** any unit of text the system indexes and retrieves: a web page, a scientific paper, a news article, or a **shorter passage** such as a paragraph.
- **Collection:** the set of documents used to satisfy user requests.
- **Term:** a word in the collection; it may also include **phrases**.
- **Query:** the user's information need, expressed as a set of terms.

**Example:** for a course assistant,
- documents = paragraphs of lecture slides,
- collection = all slides of the course,
- query = "how does beam search work",
- terms = *beam*, *search*, *work*...

The system's job is to **rank** the documents of the collection by how relevant they are to the query.

---

### CONCEPT-QA-06 · explanation · The vector space model for IR
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 8-9*

**Student:** What is the basic architecture of an ad hoc retrieval engine using the vector space model?

**The vector space model:**
1. **Queries and documents are mapped to vectors** based on unigram word counts: one dimension per vocabulary term.
2. Documents are **ranked** by the **cosine similarity** between their vector and the query vector.

This is a **bag-of-words** model (as in Chapter 4): words are considered independently of their positions, so "dog bites man" and "man bites dog" get the same vector.

**Processing steps:**
- **Offline (indexing):** process the document collection, compute the term weights and build an **inverted index**.
- **Online (query time):** process the query the same way, look up the documents sharing its terms, score them by cosine, and return the ranked list.

**Term weighting:** in IR, **raw word counts are not used**. Each word in each document gets a **term weight**. Two schemes are common:
- **tf-idf**, as seen earlier,
- **BM25**, a slightly more powerful variant.

Raw counts would let frequent but uninformative words (*the*, *of*) dominate the similarity, and would let a word repeated many times count too much.

---

### CONCEPT-QA-07 · explanation · tf-idf weighting in IR
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 10*

**Student:** How are tf and idf defined for information retrieval, and what is the intuition behind each?

**Term frequency (tf):** the **log** of the count is used rather than the raw count:

$$tf_{t,d} = \begin{cases} 1 + \log_{10} \text{count}(t,d) & \text{if count}(t,d) > 0 \\ 0 & \text{otherwise} \end{cases}$$

*Intuition:* a word appearing 100 times in a document doesn't make that word 100 times more likely to be relevant to the document's meaning. With the log, 1 occurrence gives 1, 10 give 2, 100 give 3.

**Document frequency:** $df_t$ is the number of documents term $t$ occurs in. **Inverse document frequency**, with $N$ documents in the collection:

$$idf_t = \log_{10}\frac{N}{df_t}$$

*Intuition:* terms that occur in **only a few documents** are useful for **discriminating** those documents from the rest; terms that occur **across the whole collection** aren't helpful. A term in every document gets $idf = \log 1 = 0$.

**tf-idf weight** of term $t$ in document $d$:

$$\text{tf-idf}(t,d) = tf_{t,d} \times idf_t$$

High when a term is frequent in this document but rare in the collection: exactly the terms that characterise the document.

---

### CONCEPT-QA-08 · explanation · Document scoring with cosine
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 11*

**Student:** How is a document scored against a query with tf-idf vectors?

Given a query $q$ and a document $d$, both represented as tf-idf vectors, the score is their **cosine**:

$$\text{score}(q,d) = \cos(\mathbf{q},\mathbf{d}) = \frac{\mathbf{q}\cdot\mathbf{d}}{|\mathbf{q}||\mathbf{d}|}$$

**As a dot product of unit vectors:**

$$\text{score}(q,d) = \frac{\mathbf{q}}{|\mathbf{q}|}\cdot\frac{\mathbf{d}}{|\mathbf{d}|}$$

**Spelled out:** only terms that appear in the query matter (other query components are 0):

$$\text{score}(q,d) = \sum_{t\in q} \frac{\text{tf-idf}(t,q)}{\sqrt{\sum_{q_i\in q}\text{tf-idf}^2(q_i,q)}} \cdot \frac{\text{tf-idf}(t,d)}{\sqrt{\sum_{d_i\in d}\text{tf-idf}^2(d_i,d)}}$$

**Why normalise by length:** without dividing by $|\mathbf{d}|$, long documents, which contain more words and larger counts, would get high dot products just because they are long. The cosine measures the **direction** of the vectors: how similar the **distribution** of terms is, regardless of document length.

The documents are then **sorted by score** and returned as a ranked list.

---

### CONCEPT-QA-09 · explanation · tf-idf cosine worked example
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 12*

**Student:** Walk through the slides' tf-idf example with the query 'sweet love'.

**Collection** (lowercased, no punctuation), $N = 4$:
- Doc 1: *sweet sweet nurse love*
- Doc 2: *sweet sorrow*
- Doc 3: *how sweet is love*
- Doc 4: *nurse*

**idf:** *sweet* is in 3 docs: $\log_{10}(4/3) = 0.125$. *love*, *nurse*: 2 docs: $0.301$. *sorrow*, *how*, *is*: 1 doc: $0.602$.

**Query** *sweet love*: tf = 1 each, weights $0.125$ and $0.301$, length $\sqrt{0.125^2+0.301^2} = 0.326$. Normalised: *sweet* 0.383, *love* 0.924.

**Doc 1:** *sweet* count 2: $tf = 1 + \log_{10}2 = 1.301$, weight $0.163$. *nurse*, *love*: $0.301$ each. Length $\sqrt{0.163^2 + 0.301^2 + 0.301^2} = 0.456$. Normalised: *sweet* 0.357, *nurse* 0.661, *love* 0.661.

Score $= 0.383\times0.357 + 0.924\times0.661 = 0.137 + 0.610 = 0.747$.

**Doc 2:** *sweet* 0.125, *sorrow* 0.602; length 0.615. Normalised *sweet* 0.203.

Score $= 0.383 \times 0.203 = 0.078$ (*love* is absent).

**Ranking:** Doc 1 (0.747) far above Doc 2 (0.078). Matching the rarer, more informative term *love* matters much more than matching *sweet*, which appears almost everywhere.

---

### CONCEPT-QA-10 · explanation · Variants of tf-idf scoring
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 13*

**Student:** What simplifications of the tf-idf cosine score are used in practice?

In practice there are **many variants and approximations** of the full tf-idf cosine score.

**Dropping the idf of the document:** in the full formula, the idf of each term is counted twice: once in the query weight and once in the document weight. A common variant **keeps it only once**, e.g. uses raw $tf_{t,d}$ on the document side:

$$\text{score}(q,d) = \sum_{t\in q} \frac{tf_{t,q}\cdot idf_t}{\sqrt{\sum_{q_i \in q}(tf\cdot idf)^2(q_i,q)}} \cdot \frac{tf_{t,d}}{|d|}$$

This **sometimes results in better performance**.

**Dropping the query normalisation:** the query length $|\mathbf{q}|$ is the same for every document, so dividing by it **doesn't change the ranking**. It can be left out.

**Simple query weighting:** since most queries are short and terms appear once, the query tf is often just 1.

**Why variants are fine:** ranking only needs the **order** of documents to be right, not exact cosine values. Any simplification that preserves a good order, and is cheaper to compute, is useful.

**BM25** is the best-known and most widely used improvement on these schemes.

---

### CONCEPT-QA-11 · explanation · BM25
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 14*

**Student:** What is BM25 and how does its formula improve on tf-idf?

**BM25** ("Best Matching 25") ranks documents by their relevance to a query. It extends tf-idf with two ideas:
1. **Term frequency saturation:** extra occurrences of a term should have **diminishing returns**.
2. **Document length normalisation:** longer documents shouldn't win just by containing more words.

$$\text{score}(d,q) = \sum_{t \in q} idf(t) \cdot \frac{tf_{t,d}\,(k+1)}{tf_{t,d} + k\left(1 - b + b\,\frac{|d|}{avgDL}\right)}$$

- $|d|$: length of document $d$ (number of terms),
- $avgDL$: average document length in the collection,
- $k$: controls TF saturation,
- $b$: controls length normalisation.

**Why non-linear:** the tf term rises quickly at first, then flattens towards a ceiling of $k + 1$. A document mentioning *transformer* 30 times is not 30 times more relevant than one mentioning it once.

**Length:** the denominator grows when $|d| > avgDL$, so a long document needs more occurrences to reach the same score.

**Typical values:** $k \in [1.2, 2]$ and $b = 0.75$ (Manning et al., 2008).

BM25 is still a strong baseline for keyword search and is often the first stage of modern retrieval pipelines.

---

### CONCEPT-QA-12 · explanation · The k parameter in BM25
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 15, 17-18*

**Student:** What does the parameter k control in BM25?

$k$ controls the **saturation of term frequency**: how much additional occurrences of a term add to the score. Consider the tf part (with $b = 0$):

$$f(tf) = \frac{tf\,(k+1)}{tf + k}$$

which grows from 1 (at $tf = 1$) towards a **ceiling of $k + 1$**.

| $tf$ | $k = 1$ | $k = 2$ |
|---|---|---|
| 1 | 1.00 | 1.00 |
| 2 | 1.33 | 1.50 |
| 10 | 1.82 | 2.50 |
| 100 | 1.98 | 2.94 |

**So:**
- **Small $k$:** the curve **saturates quickly**: after the first one or two occurrences, more occurrences add almost nothing. At $k = 0$, only presence or absence counts.
- **Large $k$:** saturation is **slower**, so repeated occurrences keep adding to the score; as $k \to \infty$ it approaches raw term frequency.

**Note:** slides 15, 17 and 18 state the opposite (that a low $k$ makes TF more influential). The formula and the table show that a **larger** $k$ gives TF **more** influence; a smaller $k$ dampens it.

**Purpose:** $k$ moderates the effect of TF, avoiding an excessively high TF leading to an over-inflated score. Typical values: $k \in [1.2, 2]$.

---

### CONCEPT-QA-13 · explanation · The b parameter in BM25
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 16-18*

**Student:** How does BM25 handle document length, and what happens when b is set to 0 or 1?

$b$ controls **document length normalisation**, which moderates the **length bias** in IR: longer documents contain more terms and so have **more opportunities to match** query terms.

In the denominator, $k$ is multiplied by

$$1 - b + b\,\frac{|d|}{avgDL}$$

**$b = 1$: full length normalisation.**
- The factor is $|d|/avgDL$.
- A document **longer than average** has a larger denominator and gets a **lower score** for the same number of matches; a shorter document gets a higher one.

**$b = 0$: no length normalisation.**
- The factor is 1 for every document.
- All documents are treated equally regardless of length, closer to classic tf-based scoring.

**In between** ($b = 0.75$ is the usual value): partial normalisation.

**Example from the slides:**
- Doc A: "Information retrieval is important"
- Doc B: "Information retrieval is important for efficient data retrieval"

Both contain *information* once. Doc B is twice as long, so with $b$ close to 1, **Doc A ranks higher**: it matches the query term without the penalty of extra length.

(The slides count these documents as 3 and 6 terms; they actually have 4 and 8 words, still a 1:2 ratio.)

---

### CONCEPT-QA-14 · comparison · tf-idf vs BM25
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 10, 14-17*

**Student:** Compare tf-idf scoring and BM25 for ranking documents.

Both weight terms by **how often they occur in the document** and **how rare they are in the collection**. They differ in how they treat repeated terms and long documents.

**tf-idf with cosine**
- tf: $1 + \log_{10}\text{count}$: grows without limit, slowly.
- Length: handled by **cosine normalisation** (dividing by the vector length).
- No parameters to tune.

**BM25**
- tf: $\frac{tf(k+1)}{tf + k(\dots)}$: **saturates** towards $k + 1$; repeated terms have diminishing returns.
- Length: explicit **normalisation by $|d|/avgDL$**, with strength set by $b$.
- Two parameters: $k$ (saturation) and $b$ (length normalisation).

| | tf-idf | BM25 |
|---|---|---|
| TF effect | logarithmic, unbounded | saturating, bounded by $k+1$ |
| Length handling | cosine normalisation | $b$ and average length |
| Tunable | no | $k \approx 1.2$-$2$, $b \approx 0.75$ |
| Typical quality | good | usually better |

**With $b = 0$**, BM25 does no length normalisation, more like basic tf weighting.

**Shared limitation:** both are **sparse, exact-match** methods: a document using *car* doesn't match a query about *automobile*. Dense retrieval addresses that.

---

### CONCEPT-QA-15 · explanation · Stop words in IR
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 19*

**Student:** Should stop words be removed in information retrieval?

**Stop words:** high-frequency terms, often function words like *the*, *a*, *to*, *of*.

**Arguments for removing them (with a stop list):**
- they carry **little semantic weight**,
- they **may not help** with retrieval,
- removing them **shrinks the inverted index**: their postings lists are the longest of all, since they appear in almost every document.

**Downside:** it becomes difficult to search for **phrases** containing stop words. A common stop list would reduce *to be or not to be* to just *not*! Titles and names like *The Who* or *Let It Be* also suffer.

**Modern practice:** stop lists are **much less common** in IR today:
- **efficiency** has improved, so the index size matters less,
- much of their function is **already handled by idf**: a word that appears in nearly every document gets $idf \approx 0$, so it contributes almost nothing to the score anyway.

Stop-word removal is still **occasionally useful** in various NLP tasks, e.g. for keyword extraction or topic models.

---

### CONCEPT-QA-16 · explanation · The inverted index
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 20-21*

**Student:** What is an inverted index and why is it used in search engines?

**The basic search problem:** find all documents $d \in C$ that contain a term $q \in Q$. Scanning every document for every query would be far too slow.

**The inverted index** solves this. It has two parts:
1. **Dictionary:** a list of terms, designed for fast access (e.g. hashing or sorted arrays), each pointing to its postings list. It can also store the **document frequency** $df$.
2. **Postings lists:** for each term, the list of **document IDs** containing it, possibly with the **term frequency** in each document, or even the **exact positions** of the term.

**Example** (Docs 1-4 of the "sweet love" example):

```
love   {2} -> 1 [1] -> 3 [1]
nurse  {2} -> 1 [1] -> 4 [1]
sweet  {3} -> 1 [2] -> 2 [1] -> 3 [1]
```

`{3}` is the df, `1 [2]` means "document 1, count 2".

**Using it:** for the query *sweet love*, fetch the postings of *sweet* and *love*: the candidates are Docs 1, 2, 3, and the stored counts and dfs give everything needed to compute tf-idf scores. Doc 4 is never even looked at.

**Variation:** for finding Wikipedia pages for QA, Chen et al. (2017) found that indexing **bigrams** works better than unigrams.

---

### CONCEPT-QA-17 · explanation · Precision and recall for IR
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 22-23*

**Student:** How are precision and recall defined for an IR system, and why aren't they enough for ranked results?

**Assumption:** each returned document is either **relevant** or **not relevant**.

Let
- $T$: the documents returned by the system,
- $R$: the subset of $T$ that is relevant,
- $U$: all documents in the collection relevant to the request.

$$\text{Precision} = \frac{|R|}{|T|} \qquad \text{Recall} = \frac{|R|}{|U|}$$

- **Precision:** the fraction of returned documents that are relevant.
- **Recall:** the fraction of all relevant documents that were returned.

**Why this is not enough:** these measures ignore **order**. Two systems that return the same 10 documents, one with the relevant documents at ranks 1-3 and one with them at ranks 8-10, get identical precision and recall. But users look mostly at the top results, so the first system is clearly better.

**What we need:** metrics that **prefer systems ranking relevant documents higher**. The approach is to compute precision and recall **at each rank** as we go down the list, then summarise them with:
- **precision-recall curves** (with interpolated precision),
- **mean average precision (MAP)**,
- and, for QA, **mean reciprocal rank (MRR)**.

---

### CONCEPT-QA-18 · explanation · Rank-specific precision and recall
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 24-25*

**Student:** How are precision and recall computed at each rank of a ranked list?

Go down the ranked list and, at each rank $r$, compute precision and recall over the **top $r$ documents**.

**Example from the slides:** a query with **9 relevant documents** in the collection.

| Rank | Judgement | Precision | Recall |
|---|---|---|---|
| 1 | R | 1/1 = 1.0 | 1/9 = .11 |
| 2 | N | 1/2 = .50 | .11 |
| 3 | R | 2/3 = .66 | 2/9 = .22 |
| 4 | N | 2/4 = .50 | .22 |
| 5 | R | 3/5 = .60 | .33 |
| 6 | R | 4/6 = .66 | .44 |
| ... | | | |
| 25 | R | 9/25 = .36 | 1.0 |

**Patterns:**
- **Recall is non-decreasing:** it increases when a relevant document is found and stays the same otherwise.
- **Precision jumps up and down:** it increases when a relevant document is found and decreases otherwise.

**Visualisation:** plot precision against recall to get a **precision-recall curve** for the query. Because precision is not monotonic, the raw curve has a saw-tooth shape, which is why **interpolated precision** is used to compare systems.

---

### CONCEPT-QA-19 · explanation · Interpolated precision
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 26-28*

**Student:** What is interpolated precision and the 11-point precision-recall curve?

**The problem:** raw precision is **not monotonic** in recall. As more items are retrieved, it dips and rises sharply, which makes curves hard to compare and average across queries.

**Interpolated precision** at recall level $r$: the **maximum precision achieved at any recall level greater than or equal to $r$**:

$$\text{IntPrecision}(r) = \max_{i \ge r} \text{Precision}(i)$$

*Intuition:* if going further down the list gives a better precision at a higher recall, a user willing to look that far would get at least that precision.

**11-point curve:** compute interpolated precision at **11 fixed recall levels**, 0.0, 0.1, ..., 1.0. Since the data rarely has points at exactly these levels, the interpolation rule provides the values.

**Slides' example** (9 relevant documents):

| Recall | 0 | .1 | .2 | .3 | .4 | .5 | .6 | .7 | .8 | .9 | 1.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| IntPrec | 1.0 | 1.0 | .66 | .66 | .66 | .63 | .55 | .47 | .44 | .36 | .36 |

**Benefits:** a smooth, non-increasing curve; values at the same recall levels can be **averaged over queries**; a system isn't penalised for sharp, temporary drops in precision.

---

### CONCEPT-QA-20 · explanation · Comparing systems with precision-recall curves
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 29*

**Student:** How are precision-recall curves used to compare two retrieval systems?

Given interpolated precision-recall curves (averaged over a set of queries) for two systems:

**Dominance:** a curve that is **higher in precision at all recall values** is preferred: that system is better whatever the user's needs.

**Shape gives insight into behaviour:**
- A system with **higher precision towards the left** (low recall) returns very relevant documents at the top of the list but finds fewer relevant documents overall: it **favours precision**. Good for web search, where users read only the first results.
- A system that is **higher at high recall levels** (to the right) keeps finding relevant documents deep in the list: it is **geared towards recall**. Good for legal discovery, patent search, or systematic literature reviews, where missing a relevant document is costly.

**When curves cross:** neither system is better overall; the choice depends on the application's needs. A single-number summary like **MAP** helps when one value is needed, but it hides this trade-off.

**Interpolation matters:** the curves are compared after interpolation, which removes the saw-tooth pattern of raw precision and makes the averaged curves smooth and comparable.

---

### CONCEPT-QA-21 · explanation · Mean average precision
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 30-31*

**Student:** How is mean average precision (MAP) computed?

**MAP** gives a **single number** to compare ranked retrieval systems.

**Average precision (AP) for one query:** go down the ranked list and note the precision **only at the ranks where a relevant document appears**. Average these values:

$$AP = \frac{1}{|R_r|}\sum_{d \in R_r} \text{Precision}_r(d)$$

where $R_r$ is the set of relevant documents at or above a cutoff rank $r$, and $\text{Precision}_r(d)$ is the precision at the rank where $d$ was found.

**MAP:** average AP over all queries $Q$:

$$MAP = \frac{1}{|Q|}\sum_{q \in Q} AP(q)$$

(The slide writes $AP(Q)$ inside the sum; it should be the AP of each query $q$.)

**Slides' example:** relevant documents at ranks 1, 3, 5, 6, 8, 11, 15, 18, 25 with precisions 1.0, .66, .60, .66, .63, .55, .47, .44, .36. Their sum is 5.37, and $5.37 / 9 \approx 0.6$.

**Properties:**
- Rewards systems that put relevant documents **near the top**: each relevant document contributes the precision at its rank.
- Relevant documents that are never retrieved contribute nothing, so if AP is divided by all relevant documents, recall is penalised too.

---

### CONCEPT-QA-22 · explanation · Vocabulary mismatch and dense retrieval
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 32*

**Student:** What is the vocabulary mismatch problem and how does dense retrieval address it?

**The flaw of tf-idf and BM25:** they work **only if there is exact overlap of words** between the query and the document.

**Vocabulary mismatch:** the user has to guess exactly which words are used in the answer. A query *"How do I fix a flat tyre?"* won't match a document about *"repairing a punctured wheel"*, even though it is exactly what the user wants. Synonyms, paraphrases and different word forms are all missed.

**Solution:** represent queries and documents with **dense embeddings** instead of **sparse word-count vectors**. Dense vectors can capture **synonymy** and meaning: similar meanings end up close in the vector space even with no words in common.

**Implementation:** with encoders like **BERT**. The most powerful approach:
- give **both** $q$ and $d$ to a **single encoder**, so self-attention sees all the tokens of both,
- it builds a representation sensitive to the meaning of both,
- a linear layer $U$ on the [CLS] output predicts a relevance score:

$$\mathbf{z} = \text{BERT}(q; [SEP]; d)_{[CLS]}, \qquad \text{score}(q,d) = \text{softmax}(U(\mathbf{z}))$$

It is accurate but expensive; the **bi-encoder** is the practical alternative for searching large collections.

---

### CONCEPT-QA-23 · comparison · Sparse vs dense retrieval
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 8-17, 32-37*

**Student:** Compare sparse retrieval (tf-idf, BM25) and dense retrieval (BERT embeddings).

**Sparse retrieval** (tf-idf, BM25)
- Vectors have one dimension per vocabulary term; almost all entries are 0.
- Match by **exact word overlap**, weighted by tf and idf.
- Stored in an **inverted index**: very fast, scales to billions of documents.
- No training needed; interpretable (you can see which words matched).
- Fails on **vocabulary mismatch**: synonyms and paraphrases.

**Dense retrieval** (BERT-based encoders)
- Vectors are short (e.g. 768 dimensions), all entries non-zero.
- Match by **meaning**: similarity of embeddings (dot product or a classifier).
- Needs a trained encoder, ideally fine-tuned on relevant / non-relevant pairs.
- Handles **synonymy and paraphrase**.
- Needs vector search (nearest neighbours) and GPU compute for encoding; can miss rare exact terms like names, codes or numbers.

| | Sparse | Dense |
|---|---|---|
| Representation | word counts / weights | embeddings |
| Matching | exact terms | semantic |
| Speed / cost | cheap | more expensive |
| Training | none | needed |
| Weak spot | synonyms | rare exact terms |

**In practice:** systems often **combine** them: BM25 as a fast first stage, dense or cross-encoder re-ranking, or hybrid scores that mix both.

---

### CONCEPT-QA-24 · explanation · Cross-encoder (joint encoding) retrieval
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 32-33, 36*

**Student:** How does a single-encoder (cross-encoder) retrieval model score a query and a document, and why is it expensive?

**Architecture (Fig. a in the slides):** concatenate the query and the document and pass them **together** through **one** BERT encoder:

$$\mathbf{z} = \text{BERT}(q; [SEP]; d)_{[CLS]}$$

A linear layer $U$ on top of the [CLS] output, fine-tuned for relevance, gives the score $\text{softmax}(U(\mathbf{z}))$.

**Why it's accurate:** self-attention sees **all tokens of both $q$ and $d$** at once, so every query word can interact with every document word in every layer. The representation is sensitive to the meaning of both, e.g. whether the document actually answers the question.

**Why it's expensive:** the document's representation **depends on the query**. So nothing can be computed in advance: for **every new query**, **every document in the collection** must be passed through BERT together with that query. For a million documents, that is a million forward passes per query, which is impractical.

**Constraints:** $q$ and $d$ must fit in the 512-token window, e.g. by truncating the query to 64 tokens and the document as needed.

**How it's used in practice:** only for **rescoring** a small set of top candidates found by a cheaper method (BM25 or a bi-encoder).

---

### CONCEPT-QA-25 · explanation · Bi-encoder retrieval
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 33, 36-37*

**Student:** How does a bi-encoder work for dense retrieval?

**Architecture (Fig. b in the slides):** use **two separate encoders**, one for queries and one for documents, e.g. $\text{BERT}_Q$ and $\text{BERT}_D$. Each text is represented by its [CLS] output vector:

$$\mathbf{z}_q = \text{BERT}_Q(q)_{[CLS]}, \qquad \mathbf{z}_d = \text{BERT}_D(d)_{[CLS]}$$

and the relevance score is their **dot product**:

$$\text{score}(q,d) = \mathbf{z}_q \cdot \mathbf{z}_d$$

**Why it's efficient:**
1. **Offline:** encode every document in the collection **once**, and store all the document vectors.
2. **At query time:** encode **only the query** (one forward pass), then compute dot products with the precomputed document vectors. Fast nearest-neighbour search makes this scale to millions of passages.

**Its limitation:** it is **less accurate** than a joint (cross) encoder. The query and document are encoded **independently**, so the relevance decision can't use the fine-grained interactions between the tokens of $q$ and the tokens of $d$: everything must be squeezed into one vector per text.

**Training:** the encoders are fine-tuned so that relevant query-passage pairs have high dot products and non-relevant pairs low ones.

---

### CONCEPT-QA-26 · comparison · Cross-encoder vs bi-encoder
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 33, 36-37*

**Student:** What are the trade-offs between a cross-encoder and a bi-encoder for retrieval?

**Cross-encoder (single joint encoder)**
- Input: `[CLS] q [SEP] d`, through one BERT.
- Score: linear layer on [CLS].
- Every query token attends to every document token: **most accurate**.
- Document representation depends on the query: **nothing can be precomputed**. Each query needs one forward pass **per document**.

**Bi-encoder (two separate encoders)**
- Input: $q$ and $d$ encoded separately, each to one [CLS] vector.
- Score: dot product $\mathbf{z}_q \cdot \mathbf{z}_d$.
- No interaction between query and document tokens: **less accurate**.
- Document vectors computed **once in advance**; each query needs **one** forward pass plus fast dot products.

| | Cross-encoder | Bi-encoder |
|---|---|---|
| Accuracy | higher | lower |
| Cost per query | $N$ BERT passes | 1 BERT pass + $N$ dot products |
| Precomputation | impossible | all documents |
| Suitable for | re-ranking top candidates | first-stage search |

**Combining them:** use the bi-encoder (or BM25) to retrieve the top $N$ candidates quickly, then use the cross-encoder to **re-rank** only those $N$. There are also many intermediate architectures between the two extremes.

---

### CONCEPT-QA-27 · explanation · Two-stage retrieval with rescoring
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 34, 37*

**Student:** What is rescoring (re-ranking) in a retrieval system?

**Rescoring** is a step that happens **after an initial retrieval**.

**Two-stage pipeline:**
1. **First stage (cheap, high recall):** use a less expensive method, such as **BM25** or a **bi-encoder** with dot products, to retrieve a set of candidate documents likely to be relevant: say the top 100 out of millions.
2. **Second stage (expensive, high precision):** use a more expensive and accurate method, typically **joint encoding with a single encoder** (cross-encoder), to **re-evaluate** the relevance of only these candidates, and re-order them.

**Why:** joint encoding is too expensive to apply to every document of a large collection, but it is feasible on a small set. The cheap stage narrows the search; the expensive stage gets the order right.

**Cost example:** with 1,000,000 documents, scoring all of them with a cross-encoder would take 1,000,000 BERT passes per query. With BM25 → top 100 → cross-encoder, it takes 100.

**Trade-off:** the final result can't include a relevant document that the **first stage missed**, so the first stage must have good recall.

RAG systems often use exactly this: retrieve, then re-rank, then pass the best passages to the LLM.

---

### CONCEPT-QA-28 · explanation · Retrieving passages instead of documents
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 35*

**Student:** Why do retrieval systems split documents into passages, and how are they fit into BERT?

**Usually the retrieval step is not done on entire documents.** Instead:
- documents are **broken up into smaller passages**, for example **non-overlapping fixed-length chunks of about 100 tokens**,
- the retriever **encodes and retrieves these passages** rather than whole documents.

**Why passages:**
- **Model limits:** a BERT encoder only accepts **512 tokens**; most documents are longer.
- **Precision:** a single vector for a 30-page document blurs many topics together; a 100-token passage is about one thing, so its embedding matches specific questions better.
- **Use downstream:** the reader (an LLM in RAG) needs the **relevant part**, not a whole book; short passages fit in its prompt.

**Fitting into BERT for joint scoring:** the query and the passage must fit together with [CLS] and [SEP] into 512 tokens, e.g. by **truncating the query to 64 tokens** and truncating the passage if necessary.

**Fine-tuning:** BERT with its linear scoring layer $U$ is fine-tuned for relevance on a dataset of **relevant and non-relevant passages** for queries.

Chunk size is a design choice: too small loses context, too large blurs the meaning.

---

### CONCEPT-QA-29 · explanation · Retrieval-augmented generation
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 38*

**Student:** What is retrieval-augmented generation (RAG)?

**RAG** is the dominant paradigm for question answering. To answer a user's question:
1. **Retrieve:** find supportive text segments from the web or another large collection of documents.
2. **Generate:** produce an answer **based on these documents**.

**Components:**
- the **retriever**: an IR system (BM25, dense bi-encoder, possibly with re-ranking) that returns the most relevant passages for the question,
- the **reader**: a large pretrained language model that is given the retrieved passages and the question **in its prompt**, and **autoregressively generates** the answer token by token.

**Example prompt:**

```
[retrieved passage 1]
[retrieved passage 2]
...
Based on these texts, answer this question:
Q: Who wrote the book "The Origin of Species"? A:
```

**Why it helps:** the answer is grounded in actual text, which reduces hallucination; the passages can be shown to the user as **evidence**; and the knowledge can come from **private or recent** data the LLM never saw.

**Requirement:** RAG is only as good as its **retriever**: if the right passage isn't retrieved, the LLM has to fall back on its own (possibly wrong) knowledge.

---

### CONCEPT-QA-30 · explanation · The RAG probability model
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 39, 41*

**Student:** How is retrieval-augmented generation expressed formally, compared with simple conditional generation?

**Autoregressive LM:** the probability of a string from the previous tokens:

$$p(x_1, \dots, x_n) = \prod_{i=1}^{n} p(x_i \mid x_{<i})$$

**Simple conditional generation for QA:** add a prefix with `Q:`, the query $q$ and `A:`, all concatenated, and generate the answer conditioned on it:

$$p(x_1, \dots, x_n) = \prod_{i=1}^{n} p(x_i \mid [Q{:}]; q; [A{:}]; x_{<i})$$

**RAG:** also condition on the **retrieved passages** $R(q)$ and an instruction **prompt** (like "Based on these texts, answer this question:"):

$$p(x_1, \dots, x_n) = \prod_{i=1}^{n} p(x_i \mid R(q); \text{prompt}; [Q{:}]; q; [A{:}]; x_{<i})$$

(The slide writes $R(Q)$ for the passages retrieved for the question.)

**What changes:** the generation model is **the same** LLM; only the **prefix** is longer. Each answer token can attend, through self-attention, to the retrieved evidence as well as to the question and the tokens generated so far.

So in RAG, "adding knowledge" means **putting it in the context**, not changing the model's parameters.

---

### CONCEPT-QA-31 · explanation · Multi-hop retrieval
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 41*

**Student:** What are multi-hop retrieval architectures for RAG?

**The problem:** some complex questions can't be answered from a single retrieved passage, because the answer requires **chaining several facts**.

**Example:** *"In which country was the author of 'The Origin of Species' born?"*
- Hop 1: retrieve a passage saying the book was written by **Charles Darwin**.
- Hop 2: retrieve a passage about **Darwin's birthplace**: Shrewsbury, **England**.

A single query mentioning only the book title may never retrieve the passage about Darwin's birth, since that passage doesn't mention the book.

**Multi-hop architecture:**
1. Use the query to **retrieve** documents.
2. **Append** the retrieved documents (or information from them) to the **original query**.
3. Use this expanded query for a **second stage of retrieval**.
4. Repeat if needed, then generate the answer from all the evidence collected.

**Related techniques:** **two-stage retrieval with re-ranking** improves the quality of each hop; modern agent-style systems let the LLM itself write the follow-up queries.

**Trade-off:** each hop adds latency and cost, and an error in an early hop (a wrong first passage) propagates to later ones.

---

### CONCEPT-QA-32 · comparison · Exact match vs token F1 for QA evaluation
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 42*

**Student:** When is exact match used to evaluate QA, and when is token F1 used instead?

The choice depends on the **type of question** and answer.

**Exact match (EM)**
- The **percentage of predicted answers that match the gold answer exactly**.
- Used for **multiple-choice questions** (like MMLU), where the answer is one of a fixed set of options (A, B, C, D): it's either right or wrong.
- Strict: for free-text answers, "Darwin" vs "Charles Darwin" counts as wrong.

**Token F1**
- Used for questions with **free-text answers**, like Natural Questions.
- Treat the prediction and the gold answer as **bags of tokens**, compute precision (fraction of predicted tokens in the gold) and recall (fraction of gold tokens predicted), and their F1 for each question. Then **average over all questions**.
- Gives **partial credit** for partial overlap.

| | Exact match | Token F1 |
|---|---|---|
| Credit | all or nothing | partial |
| Best for | multiple choice, short fixed answers | free-text spans |
| Penalises | any difference | missing / extra tokens proportionally |

**Third common technique:** **mean reciprocal rank (MRR)**, used when the system returns a **ranked list** of answers.

In practice, answers are usually normalised before comparison (lowercase, strip punctuation and articles).

---

### CONCEPT-QA-33 · explanation · The MMLU benchmark
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 42-43*

**Student:** What is MMLU and how are QA systems evaluated on it?

**MMLU** (Massive Multitask Language Understanding) is a benchmark of **multiple-choice questions** covering many subjects: college computer science and physics, international law, prehistory, medicine, mathematics, and more.

**Format:** each question has **four options** (A-D) and one correct answer.

**Examples from the slides:**
- *College computer science:* Which set of Boolean operators is NOT complete? (A) AND, NOT (B) NOT, OR (C) AND, OR (D) NAND. Answer: **(C)**, since neither AND nor OR can produce negation.
- *College physics:* The Sun's energy comes from thermonuclear reactions whose energy is $c^2$ times the mass difference between... Answer: **(B) four hydrogen atoms and one helium atom**.
- *Prehistory:* Unlike most early civilisations, Minoan culture shows little evidence of... Answer: **(B) warfare**.

**Evaluation:** **exact match**: the percentage of questions where the model picks the correct option.

**Why it's useful:** it tests broad **world knowledge and reasoning** across dozens of domains with a simple, unambiguous metric. It is widely used to compare LLMs.

**Caveat:** because it is so popular, some of its questions may have leaked into pretraining data, which can inflate scores.

---

### CONCEPT-QA-34 · explanation · Mean reciprocal rank
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 44-45*

**Student:** What is mean reciprocal rank (MRR) and when is it used?

**When:** some QA systems return a **short ranked list of answers** (or passages) for each question. MRR compares this list against the human-labelled correct answer.

**Reciprocal rank (RR) of a question:** $\frac{1}{\text{rank}}$ of the **first correct answer** in the list:
- correct answer first: $1$,
- first correct answer at rank 2: $\frac{1}{2}$,
- at rank 4 (first three wrong): $\frac{1}{4}$,
- no correct answer returned: $0$.

**MRR:** the average over the test set $Q$:

$$MRR = \frac{1}{|Q|}\sum_{i=1}^{|Q|} \frac{1}{\text{rank}_i}$$

In some versions, questions with a score of zero are ignored (then $Q$ is the set of questions with a non-zero score).

**Note:** slide 44's example says that with the first correct answer at rank 4, the reciprocal rank is ½. By the definition it is $\frac{1}{4}$.

**Properties:**
- Only the **first** correct answer counts; later ones are ignored.
- Strongly rewards getting a correct answer **at the very top**: moving it from rank 2 to rank 1 adds 0.5, from rank 10 to 9 only about 0.01.
- Values lie between 0 and 1; higher is better.

---

### CONCEPT-QA-35 · comparison · Precision-recall curves vs MAP
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 25-31*

**Student:** When should I compare retrieval systems with precision-recall curves, and when with MAP?

**Interpolated precision-recall curves**
- Show precision at **each recall level** (e.g. the 11 points 0.0, 0.1, ..., 1.0), averaged over queries.
- Reveal a system's **behaviour**: high on the left means it favours precision (good top results); high on the right means it keeps finding relevant documents deep in the list (recall-oriented).
- If one curve is above the other everywhere, that system is better whatever the user needs.
- But when curves **cross**, there is no single winner, and curves are hard to put in a results table.

**Mean average precision (MAP)**
- **One number** per system: for each query, the average of the precisions at the ranks of relevant documents, then averaged over queries.
- Easy to report, rank systems and test for significance.
- Rewards putting relevant documents **near the top**.
- **Hides the trade-off**: two systems with the same MAP can behave very differently (one strong at the top, one strong at high recall).

| | PR curve | MAP |
|---|---|---|
| Output | a curve | a single score |
| Shows precision/recall trade-off | yes | no |
| Easy to compare many systems | no | yes |

**In practice:** report MAP for the headline comparison, and look at the curves to understand **why** systems differ, or when the application cares mostly about the top results or about high recall.

---

### CONCEPT-QA-36 · comparison · MAP vs MRR
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 30-31, 44-45*

**Student:** What is the difference between mean average precision and mean reciprocal rank, and when is each appropriate?

**Mean average precision (MAP)**
- For each query, considers **every relevant document**: the precision at the rank of each one is averaged.
- Suited to tasks where the user wants **many** relevant results: document search, literature review, legal discovery.
- Penalises a system that finds the first relevant document quickly but buries the others.

**Mean reciprocal rank (MRR)**
- For each question, considers only the **first correct** answer: the score is $1/\text{rank}$ of that answer (0 if none).
- Suited to tasks with **one** answer, where the user stops at the first correct result: factoid **question answering**, or a retriever whose top passage feeds an answer generator.
- Ignores everything after the first correct item.

**Example:** relevant items at ranks 2 and 3 (2 relevant in total).
- AP $= \frac{1}{2}\left(\frac{1}{2} + \frac{2}{3}\right) \approx 0.583$.
- RR $= \frac{1}{2} = 0.5$.

| | MAP | MRR |
|---|---|---|
| Relevant items used | all | the first one |
| Typical task | ranked document retrieval | QA / one-answer retrieval |
| Range | 0-1 | 0-1 |
| Sensitive to later results | yes | no |

Both reward ranking good results **at the top**; they differ in how many results the user is assumed to need.

---

### CONCEPT-QA-37 · comparison · Retriever vs reader in RAG
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 38-41*

**Student:** In a RAG system, what are the different roles of the retriever and the reader?

**Retriever**
- **Input:** the user's question.
- **Job:** find, in a large collection, the few **passages most likely to contain the answer**.
- **Methods:** sparse (tf-idf, **BM25**, inverted index), dense (**bi-encoder** with dot products), often followed by a **cross-encoder re-ranker** (two-stage retrieval); **multi-hop** retrieval for complex questions.
- **Output:** a short ranked list of passages.
- **Evaluated with:** IR metrics such as precision/recall at $k$, MAP, MRR.

**Reader** (the generator)
- **Input:** a prompt containing the retrieved passages, an instruction ("Based on these texts, answer this question:") and the question.
- **Job:** **read** the passages and **generate** the answer, token by token: $p(x_i \mid R(q); \text{prompt}; [Q{:}]; q; [A{:}]; x_{<i})$.
- **Model:** a large pretrained language model.
- **Evaluated with:** QA metrics: exact match, token F1, MRR for ranked answers.

| | Retriever | Reader |
|---|---|---|
| Task | search | answer generation |
| Scale | millions of passages | a handful of passages |
| Speed needs | very fast | can be slower |
| Main failure | relevant passage missed | misreading or ignoring the passages |

**Dependency:** the reader can only be as good as what it is given. If the retriever misses the right passage, the reader either fails or falls back on its parametric knowledge, which risks hallucination.

---

### CONCEPT-CFG-01 · explanation · Syntax and syntactic parsing
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 2*

**Student:** What is syntax, and what is syntactic parsing used for?

**Syntax** (from the Greek *sýntaxis*, "setting out together, arrangement") refers to **the way words are arranged together** into larger units: phrases, clauses, sentences.

**Context-free grammars (CFGs)** are the backbone of many formal models of the syntax of natural language, and also of **computer languages** (programming languages are defined with CFGs).

**Syntactic parsing** is the task of **assigning a syntactic structure, a parse tree, to a sentence**. For example, in "I prefer a morning flight", the parser finds that *a morning flight* is a noun phrase, that it is the object of *prefer*, and that *I* is the subject.

**Applications:**
- **grammar checking:** a sentence that cannot be parsed may be ungrammatical,
- an intermediate representation for **semantic analysis**: who did what to whom,
- information extraction, question answering, and machine translation, where structure helps decide how parts of a sentence relate.

**This chapter covers:** CFGs, how to write grammars for English (agreement, subcategorisation, features), treebanks, ambiguity, the **CKY** algorithm, **neural span-based parsing**, and the **PARSEVAL** evaluation metric.

---

### CONCEPT-CFG-02 · explanation · Syntactic constituency
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 3-4*

**Student:** What is syntactic constituency?

**Constituency** is the idea that **groups of words within a sentence can act as single units**, called **constituents**.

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

Part of developing a grammar is building an **inventory of the constituents** of the language.

---

### CONCEPT-CFG-03 · explanation · Context-free grammars
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 5-6*

**Student:** What is a context-free grammar made of?

A **context-free grammar (CFG)** is the most widely used formal system for modelling **constituent structure** in natural language. It is also known as a **phrase structure grammar** or, in computer science, **Backus-Naur form (BNF)**.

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

**Why "context-free":** a rule $A \rightarrow \beta$ can be applied wherever $A$ appears, **regardless of the surrounding symbols** (its context). This makes CFGs simple enough for efficient parsing, but too weak to express some constraints, like agreement, without extra machinery.

---

### CONCEPT-CFG-04 · explanation · Rules for noun phrases
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 7*

**Student:** What do the rules NP -> Det Nominal, NP -> ProperNoun and Nominal -> Noun | Nominal Noun express?

```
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

Recursion is what gives natural language grammars their generative power.

---

### CONCEPT-CFG-05 · explanation · Formal definition of a CFG
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 8*

**Student:** What is the formal definition of a context-free grammar, and what is parsing in these terms?

A CFG is a 4-tuple $G = (N, \Sigma, R, S)$:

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
- start symbol $S$; the language is {"I sleep"}.

---

### CONCEPT-CFG-06 · explanation · The L0 grammar
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 9-10*

**Student:** What does the small English grammar L0 from the slides contain?

**L0** is a simplified grammar for English sentences in an air-travel domain.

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

The **rules** describe phrase structure; the **lexicon** connects words to their parts of speech. Even this tiny grammar generates infinitely many sentences, thanks to the recursive Nominal rule.

---

### CONCEPT-CFG-07 · explanation · Generation and analysis with a CFG
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 11*

**Student:** In what two ways can a context-free grammar be used?

A CFG can be thought of in two ways:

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

**In NLP**, the second use matters most: the tree tells us which words form constituents and how they relate (subject, object, modifiers). Generation is mostly used to understand and test what a grammar allows, for instance to find that it **overgenerates**.

---

### CONCEPT-CFG-08 · explanation · Derivations and parse trees
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 12-13*

**Student:** What is a derivation, and how is a parse tree written in bracketed notation?

A **derivation** is a sequence of rule applications that **accounts for a string**: it must cover **all** the elements of the string, and **only** those elements.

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

Bracketed notation is how **treebanks** like the Penn Treebank store their trees, using round brackets: `(S (NP (PRP I)) (VP ...))`.

---

### CONCEPT-CFG-09 · explanation · Grammatical and ungrammatical sentences
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 13*

**Student:** What does it mean for a sentence to be grammatical with respect to a CFG?

A CFG like L0 defines a **formal language**: the set of all strings of words it can derive from the start symbol $S$.

- Sentences that **can be derived** by the grammar are in the language it defines and are called **grammatical**.
- Sentences that **cannot be derived** by the grammar are not in its language and are called **ungrammatical**.

**Examples with L0:**
- *I prefer a morning flight*: derivable (S → NP VP ...), so grammatical.
- *flight morning a prefer I*: no derivation exists, so ungrammatical.

**Important nuance:** grammaticality here is **relative to the grammar**, not to English itself. A formal grammar is only a **model** of the language, and it can be wrong in two directions:
- **undergeneration:** it rejects real English sentences it doesn't cover (L0 has no rule for questions like *Does this flight serve dinner?*),
- **overgeneration:** it accepts strings that are not good English (*\*these flight*, *\*John sneezed the book*).

Much of grammar writing consists of fixing these two problems: adding rules for missing constructions while adding constraints (agreement, subcategorisation) to block bad strings.

---

### CONCEPT-CFG-10 · explanation · Agreement
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 14-15, 24*

**Student:** What is agreement in syntax, and why do simple CFG rules fail to handle it?

**Agreement:** constraints that must hold **between constituents** taking part in a rule or set of rules.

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

**Why:** in a plain CFG, a category like Det or NP carries **no information about number**, so the rule can't check that the parts match. Two fixes are discussed in the slides: **splitting categories** (SgNP, PlNP...) or adding **features** (NP[NUM=sg]).

---

### CONCEPT-CFG-11 · explanation · Verb phrases and arguments
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 16*

**Student:** How are English verb phrases structured?

An English **VP** consists of a **head verb** together with **zero or more following constituents**, called its **arguments**.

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

**The fix:** **subcategorisation**, i.e. classifying verbs by the argument patterns they allow, so that each verb only combines with the frames it accepts.

---

### CONCEPT-CFG-12 · explanation · Subcategorisation
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 17-19, 21*

**Student:** What is verb subcategorisation?

Although there are many valid VP rules in English, **not every verb can appear in every VP rule**. We can **subcategorise** verbs according to the **sets of VP rules (argument frames)** they take part in.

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

**Scale:** modern grammars may distinguish **hundreds** of such verb classes. As with agreement, a formal mechanism is needed, e.g. features such as IV (intransitive) and TV (transitive) verbs.

---

### CONCEPT-CFG-13 · explanation · The category-splitting solution
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 22-24*

**Student:** How can a plain CFG handle agreement by splitting categories, and what is wrong with that approach?

**Idea:** create **separate non-terminals** for singular and plural, and write rules that only combine matching ones:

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

**Better approach:** go beyond the plain CFG formalism and give non-terminals **arguments (syntactic features)**, similar to predicates in first-order logic: NP[NUM=sg].

---

### CONCEPT-CFG-14 · explanation · Syntactic features
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 25-27*

**Student:** How do syntactic features and variables handle agreement in a grammar?

**Features** attach attribute-value pairs to categories, for example `N[NUM=pl]`.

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

**Advantage:** **one rule per structure** instead of one per combination of values. The grammar stays compact while expressing the constraints. NLTK supports such feature-based grammars (`.fcfg` files).

---

### CONCEPT-CFG-15 · explanation · A feature grammar with tense and verb type
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 28-29*

**Student:** How does the NLTK feature grammar feat0.fcfg handle number, tense and transitivity?

**Phrase rules:**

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
- **Bare plurals:** NP[NUM=pl] → N[NUM=pl] allows *dogs bark*, but singular nouns need a determiner unless the rule NP[NUM=sg] → N[NUM=sg] is used.

---

### CONCEPT-CFG-16 · explanation · Treebanks
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 30-31*

**Student:** What is a treebank and how is one built?

A **treebank** is a corpus in which **each sentence is paired with its parse tree**, presumably the correct one.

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
- linguistic research on how constructions are actually used.

---

### CONCEPT-CFG-17 · explanation · Treebank grammars
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 32-33*

**Student:** What is a treebank grammar and what are its characteristics?

**Treebanks implicitly define a grammar** for the language they cover: simply take the **local rules** that make up the subtrees of all the trees in the collection.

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
- parsers often need to binarise (e.g. CNF conversion) or smooth these rules.

---

### CONCEPT-CFG-18 · comparison · POS ambiguity vs structural ambiguity
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 34*

**Student:** What is the difference between part-of-speech ambiguity and structural ambiguity?

**Ambiguity** is the most serious problem faced by syntactic parsers. It comes in two kinds.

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

POS ambiguity also **causes** structural ambiguity: whether *book* is a verb or a noun changes the whole tree.

---

### CONCEPT-CFG-19 · explanation · Attachment ambiguity
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 35-36*

**Student:** What is attachment ambiguity? Explain with 'I shot an elephant in my pyjamas'.

A sentence has an **attachment ambiguity** if a particular constituent can be **attached to the parse tree at more than one place**.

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

**Why it's hard:** both trees are perfectly valid according to the grammar. Choosing between them requires **semantic and world knowledge** (elephants don't wear pyjamas), which a CFG alone doesn't have. Real sentences often have many PPs, and the number of possible attachments grows very fast.

---

### CONCEPT-CFG-20 · explanation · Coordination ambiguity
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 37*

**Student:** What is coordination ambiguity?

**Coordination ambiguity** arises when phrases are **conjoined** by a conjunction like *and* or *or*, and it is unclear **which constituents are being coordinated**.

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
- **neural** extensions of CKY then **score** constituents to pick a single most plausible parse (**syntactic disambiguation**).

---

### CONCEPT-CFG-21 · explanation · Dynamic programming for parsing
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 38*

**Student:** Why is dynamic programming used for syntactic parsing?

**Dynamic programming** systematically **fills in a table of solutions to subproblems**. When the table is complete, it contains the solutions to all the subproblems needed to solve the problem as a whole.

**In syntactic parsing**, the subproblems are **parse trees for all the constituents** detected in the input: for each span of words, which non-terminals can cover it.

**Why it works for CFGs:** the advantage comes from the **context-free nature of the rules**. Once a constituent has been found for a segment of the input (say, *the flight* is an NP spanning words 1-3), we can **record it** and reuse it in **any larger constituent** that needs an NP there, whatever the context.

**The efficiency gain:**
- Without dynamic programming, a parser exploring alternatives (e.g. backtracking) re-analyses the same sub-phrases again and again for each alternative structure.
- With a table, each subtree is built **once** and then **looked up**, saving time and storage.

**Handling ambiguity:** a sentence may have exponentially many parse trees, but they share subtrees. The table stores each shared constituent once, so all the parses are represented compactly.

The standard dynamic programming parser for CFGs is the **CKY algorithm** (Cocke-Kasami-Younger), which requires the grammar to be in Chomsky Normal Form.

---

### CONCEPT-CFG-22 · explanation · Chomsky Normal Form
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 39, 42*

**Student:** What is Chomsky Normal Form and how is a grammar converted to it?

A grammar is in **Chomsky Normal Form (CNF)** if every rule has one of two forms:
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

**Key property:** any CFG (without empty rules) can be converted to a CNF grammar that generates **the same language**, so this is no loss in theory. The trees, however, look different from the original grammar's trees.

---

### CONCEPT-CFG-23 · explanation · CNF conversion: terminals and unit productions
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 39-40*

**Student:** When converting to CNF, how are rules with terminals mixed in, and unit productions, handled?

**Case 1: terminals mixed with non-terminals on the right-hand side.**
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

**Effect:** this can **flatten** the grammar substantially, and **promotes terminals** to fairly high levels in the resulting trees (a word can now be directly under S).

---

### CONCEPT-CFG-24 · explanation · CNF conversion: long rules
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 41, 44*

**Student:** How are rules with more than two symbols on the right-hand side converted to CNF?

Rules with a right-hand side **longer than 2** are normalised by introducing **new non-terminals** that spread the long sequence over several binary rules.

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

**Result:** every rule is binary or lexical, as CKY requires.

---

### CONCEPT-CFG-25 · explanation · The CKY parse table
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 45-46*

**Student:** How is the CKY parse table organised?

**Indexing positions:** the gaps between words are numbered 0 to $n$ (fenceposts). In *0 Book 1 the 2 flight 3 through 4 Houston 5*, span [1,3] is *the flight*.

**The table:** for a sentence of length $n$, use the **upper-triangular** part of an $(n+1) \times (n+1)$ matrix.

**Each cell [i, j]** contains the **set of non-terminals** that can represent constituents **spanning positions $i$ to $j$** of the input.
- Cells [i, i+1] (just above the diagonal) hold the word's POS categories and lexical rules.
- The cell for the **whole sentence** is **[0, n]**. If it contains $S$, the sentence is grammatical.

**How a cell is built:** with a CNF grammar, every constituent over [i, j] has exactly two children, split at some position $k$ with $i < k < j$:
- the left part [i, k] lies **to the left** of [i, j], along **row i**,
- the right part [k, j] lies **beneath** it, along **column j**.

If $B \in [i,k]$, $C \in [k,j]$ and $A \rightarrow B\ C$ is a rule, add $A$ to [i, j].

**Order of filling:** columns **from left to right**, and within each column **bottom-up** (from $i = j-1$ up to 0). So when a cell is filled, all the cells to its left and below it, which it depends on, are already complete.

---

### CONCEPT-CFG-26 · explanation · The CKY algorithm
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 48*

**Student:** Explain the CKY algorithm's pseudocode step by step.

```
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

**Complexity:** three nested loops over positions ($j$, $i$, $k$) give $O(n^3)$ steps, each multiplied by the number of grammar rules: $O(n^3 |G|)$.

---

### CONCEPT-CFG-27 · comparison · Recogniser vs parser
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 49*

**Student:** Why is the basic CKY algorithm only a recogniser, and how is it turned into a parser?

**Recogniser:** answers the yes/no question "**is this sentence in the language?**". The basic CKY algorithm does exactly this: a valid parse exists if and only if **$S$ is in cell [0, n]**.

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

Returning **all** parses can be exponential in number; a probabilistic or neural version keeps only the **best** entry per label instead.

---

### CONCEPT-CFG-28 · explanation · CKY in practice
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 51*

**Student:** What practical problems does the restriction to Chomsky Normal Form cause for CKY parsing?

**In theory** the restriction to CNF is no problem: every CFG can be converted to an equivalent CNF grammar generating the same language.

**In practice** it causes non-trivial problems:

1. **The returned trees don't match the original grammar.** The parser outputs CNF trees containing artificial non-terminals (X1, X2...), binarised structures and flattened unit productions. These are **not consistent with the grammar written by the grammar developers**, and linguists or downstream tools expect the original structures.
   - Example: *S → Aux NP VP* becomes S → X1 VP with X1 → Aux NP, but "Aux NP" is not a real constituent.

2. **Semantic analysis gets harder.** Any **syntax-driven approach to semantics** attaches meaning-building rules to the grammar's rules. With a different, transformed grammar, those rules no longer line up with the tree.

**The workaround:** during conversion, **keep enough information** to transform the trees **back to the original grammar** as a **post-processing step** after parsing:
- remove the artificial X nodes by splicing their children into the parent,
- restore the unit-production chains that were collapsed (e.g. re-insert NP → Pronoun above *I*).

The slides leave the details as an exercise.

---

### CONCEPT-CFG-29 · explanation · CKY worked example
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 44-49*

**Student:** Run CKY with the L1 grammar in CNF on 'Book the flight through Houston'.

Positions: *0 Book 1 the 2 flight 3 through 4 Houston 5*.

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

**Result:** $S \in [0,5]$, so the sentence is grammatical, and $S$ is built in **more than one way**: the PP attaches to *flight* (split at 1) or to the booking (split at 3). This is the attachment ambiguity in table form.

---

### CONCEPT-CFG-30 · explanation · Span-based neural constituency parsing
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 52*

**Student:** What is span-based neural constituency parsing (neural CKY), and why is it needed?

**The limitation of CKY:** it finds **all possible parse trees** for a sentence, but it **doesn't tell which one is correct**: it **doesn't disambiguate**. *I shot an elephant in my pyjamas* gets both trees with no preference.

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

The classical grammar's role, constraining combinations, is taken over by what the network learns about contexts. This approach, with BERT inputs, gives state-of-the-art constituency parsers.

---

### CONCEPT-CFG-31 · explanation · Span representations with fenceposts
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 53-56*

**Student:** How does a neural constituency parser build a representation for a span like 'the flight'?

**Goal:** a score $s(i, j, l)$ for the span from fencepost $i$ to $j$ with label $l$, e.g. span (1,3) *the flight* with label NP.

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

**Why differences:** they capture what the words **inside** the span contribute, independently of the context before it.

---

### CONCEPT-CFG-32 · explanation · The span classifier
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 56*

**Student:** How does the neural parser turn a span vector into label scores?

The span vector $\mathbf{v}(i,j)$ is passed through an **MLP span classifier**:
- **two fully connected layers** ($W_1$, $W_2$),
- with **layer normalisation** and **one ReLU** activation in between,
- the output dimensionality equals the **number of possible non-terminal labels**.

$$s(i, j, \cdot) = W_2\, \text{ReLU}(\text{LayerNorm}(W_1\, \mathbf{v}(i,j)))$$

**Output:** a vector of **scores**, one for each possible non-terminal: $s(i,j,\text{NP})$, $s(i,j,\text{VP})$, $s(i,j,\text{PP})$...

**Example:** for span (1,3) *the flight*, a well-trained classifier gives NP a high score and VP, PP, S low ones. For a span that isn't a constituent at all, like *flight through*, all real labels should get low scores; parsers often include an "empty" label $\varnothing$ for non-constituents.

**Training:** on a **treebank**, so the spans and labels of gold trees get high scores.

**Note:** these are **scores**, not probabilities: there is no softmax here, because the scores are **added** across the spans of a tree and the best tree is chosen by the total.

---

### CONCEPT-CFG-33 · explanation · Scoring a whole parse tree
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 57-58*

**Student:** How does a span-based parser combine span scores into the best parse tree?

**A tree as a set of labelled spans:**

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

**Role of the grammar:** in classical parsing, the grammar constrains which constituents can combine. Here the split and label choices are **independent**: the neural model learns these contextual constraints in its mapping from spans to labels.

---

### CONCEPT-CFG-34 · comparison · Classical CKY vs neural CKY
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 38-58*

**Student:** Compare the classical CKY algorithm with span-based neural CKY parsing.

**Classical CKY**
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

**Common core:** both build the tree **bottom-up over spans** with the same table structure: the neural model replaces boolean rule checks with learned scores and max operations.

---

### CONCEPT-CFG-35 · explanation · PARSEVAL
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 59-60*

**Student:** How are constituency parsers evaluated with the PARSEVAL metric?

**PARSEVAL** is the standard tool for evaluating parsers that output a **single parse tree** per sentence. It measures how much the **constituents of the hypothesis parse** look like those of a **hand-labelled reference parse**.

**Requirements:** a human-labelled **gold-standard tree** for each test sentence, usually from a **treebank** like the Penn Treebank.

**Correct constituent:** a constituent in the hypothesis parse $C_h$ is **correct** if the reference parse $C_r$ contains a constituent with the **same starting point, same ending point and same non-terminal label**.

**Metrics** for a sentence $s$:

$$\text{labelled recall} = \frac{\#\text{ correct constituents in the hypothesis parse of } s}{\#\text{ constituents in the reference parse of } s}$$

$$\text{labelled precision} = \frac{\#\text{ correct constituents in the hypothesis parse of } s}{\#\text{ constituents in the hypothesis parse of } s}$$

$$F_1 = \frac{2PR}{P + R}$$

**Why constituent-level:** comparing whole trees would give no credit to a parse that is almost right. Counting matching labelled spans rewards **partial** correctness: getting the NPs right but misattaching one PP costs only the few affected constituents.

Results are usually reported as F1 over the whole test set.

---

### CONCEPT-CFG-36 · comparison · Agreement vs subcategorisation
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 14-25*

**Student:** Agreement and subcategorisation both make simple CFG rules overgenerate. How are the two phenomena different?

**Agreement**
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

**Common ground:** plain CFG rules can't express either without **splitting categories**, which explodes the number of rules. Features solve both while keeping one rule per structure.

---

### CONCEPT-DEP-01 · explanation · Dependency grammars
*Chapter 14_Dependency Parsing (slides), p. 2-3*

**Student:** What is a dependency grammar?

**Dependency grammars** are an important family of grammar formalisms in which the syntactic structure of a sentence is described **solely in terms of directed binary grammatical relations between the words**.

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
- they handle languages with **relatively free word order** well.

---

### CONCEPT-DEP-02 · explanation · Why dependency grammars are widely used
*Chapter 14_Dependency Parsing (slides), p. 2*

**Student:** Why are dependency grammars currently more common than constituency grammars in NLP?

**1. Relations approximate meaning.** A dependency arc directly links a predicate to its arguments and modifiers: *canceled* → *United* (subject), *canceled* → *flights* (object). This is close to a **predicate-argument structure**, cancel(United, flights), which is what applications like information extraction and question answering need. In a constituency tree, the same information is implicit in the tree configuration and must be worked out.

**2. Free word order.** In languages with **relatively free word order** (e.g. Czech, Russian, Turkish, and Arabic to some extent), the same relation can appear in many orders: subject before or after the verb, object fronted, and so on.
- A constituency grammar would need a **separate rule for each order**: S → NP VP, S → VP NP, ...
- A dependency analysis just records **an arc from the verb to its subject**, whatever its position. One relation type abstracts away from word order.

**3. Simpler structures.** A dependency tree has exactly one node per word: no intermediate phrase nodes, no artificial categories. This makes trees easier to annotate consistently across languages (as in Universal Dependencies) and parsers fast (transition-based parsing is linear in sentence length).

---

### CONCEPT-DEP-03 · comparison · Dependency vs constituency structure
*Chapter 14_Dependency Parsing (slides), p. 2, 12-14*

**Student:** How does a dependency tree differ from a constituency (phrase-structure) tree?

**Constituency tree**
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

The two are related: given **head rules** (which child of each phrase is its head), a constituency tree can be converted into a dependency tree.

---

### CONCEPT-DEP-04 · explanation · Heads and dependents
*Chapter 14_Dependency Parsing (slides), p. 6*

**Student:** What are heads and dependents in a dependency relation?

The **head** and the **dependent** are the two arguments of a traditional **grammatical relation**.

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

**Labels:** each arc also says what **grammatical function** the dependent plays with respect to its head: subject, direct object, indirect object, determiner, and so on. Linguists have developed relation taxonomies that go well beyond subject and object.

---

### CONCEPT-DEP-05 · explanation · Universal Dependencies
*Chapter 14_Dependency Parsing (slides), p. 6, 15*

**Student:** What is the Universal Dependencies project?

**Universal Dependencies (UD)** is an **open community effort** to annotate dependency structures (and other aspects, such as POS tags and morphological features) **consistently across many languages**.

**Key facts from the slides:**
- It covers **100+ languages**.
- It uses a shared inventory of **37 dependency relations**.
- It is the **largest open community project** for building dependency treebanks, with almost **200 treebanks** (universaldependencies.org).

**Why a universal scheme matters:**
- The same labels (nsubj, obj, amod, case...) mean the same thing in every language, so parsers and tools can be developed and compared **across languages**.
- It enables **cross-lingual** work: training a parser on one language and applying it to a related one, or studying how languages differ.
- It provides training data for many low-resource languages.

**Design choices:** UD favours relations between **content words** (nouns, verbs, adjectives). Function words like prepositions and determiners attach to the content word they go with: in *flight to Houston*, *Houston* is the dependent of *flight* (nmod) and *to* is attached to *Houston* as a case marker (case).

The relations are grouped into clausal argument relations, nominal modifier relations, and others (like conj and cc).

---

### CONCEPT-DEP-06 · explanation · Clausal argument relations
*Chapter 14_Dependency Parsing (slides), p. 7-8*

**Student:** What are the main clausal argument relations in Universal Dependencies?

**Clausal argument relations** link a predicate (usually a verb) to its **arguments**.

| Relation | Meaning | Example (head → dependent) |
|---|---|---|
| **nsubj** | nominal subject | *United **canceled** the flight*: canceled → United |
| **obj** | direct object | *United **diverted** the flight to Reno*: diverted → flight |
| **iobj** | indirect object | *We **booked** her the flight to Miami*: booked → her |
| **ccomp** | clausal complement | *I **think** that the flight is late*: think → late (the head of the clause) |

**Notes:**
- In *We booked her the flight*, *booked* has **three** arguments: nsubj (*We*), iobj (*her*, the beneficiary) and obj (*flight*).
- **ccomp** is used when the argument is a whole **clause** rather than a noun phrase: the dependent is the head word of that clause.

**Why they matter:** these relations correspond closely to **semantic roles**. From *canceled* → nsubj *United* and *canceled* → obj *flights*, we can read off a predicate-argument structure: cancel(United, flights), with United as the **agent** and the flights as what is cancelled.

---

### CONCEPT-DEP-07 · explanation · Nominal modifier relations
*Chapter 14_Dependency Parsing (slides), p. 7-8*

**Student:** What are the nominal modifier relations nmod, amod, appos, det and case?

**Nominal modifier relations** attach words that modify a **noun**.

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

**Related:** **compound** links nouns in noun compounds: *We took the **morning** flight*: flight → morning.

---

### CONCEPT-DEP-08 · explanation · Coordination in dependency structures
*Chapter 14_Dependency Parsing (slides), p. 7-8*

**Student:** How are coordinated phrases represented with the conj and cc relations?

**conj** (conjunct) links coordinated elements; **cc** (coordinating conjunction) attaches the conjunction word.

**Example:** *We flew to Denver and drove to Steamboat.*

In UD, the **first conjunct is the head** of the coordination:
- *flew* → *drove* (**conj**): the second verb depends on the first,
- *drove* → *and* (**cc**): the conjunction attaches to the conjunct that follows it,
- the shared subject *We* attaches to the first conjunct: *flew* → *We* (nsubj),
- each verb keeps its own modifiers: *flew* → *Denver*, *drove* → *Steamboat* (each with *to* as case).

**Noun coordination works the same way:** *flights to Denver and Boston*: *Denver* → *Boston* (conj), *Boston* → *and* (cc).

**Why not make *and* the head?** UD prefers **content words** as heads: *and* carries little meaning on its own, while the conjuncts do. Making the first conjunct the head also keeps the tree a proper tree (every word one head).

**Limitation:** this representation doesn't always show clearly what a modifier attaches to: in *old men and women*, if *old* attaches to *men*, it is unclear whether it also applies to *women*, the coordination ambiguity seen in constituency parsing.

---

### CONCEPT-DEP-09 · explanation · Dependency analysis of a full sentence
*Chapter 14_Dependency Parsing (slides), p. 8, 13*

**Student:** Give the full labelled dependency analysis of 'United canceled the morning flights to Houston'.

**Arcs (head → dependent, label):**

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

**Meaning:** reading the arcs of the verb gives the predicate-argument structure cancel(United, the morning flights to Houston): *United* is the one who cancels, and *flights*, with all its modifiers, is what is cancelled.

---

### CONCEPT-DEP-10 · explanation · From dependencies to predicates and semantic roles
*Chapter 14_Dependency Parsing (slides), p. 9-11*

**Student:** How does a dependency parse relate to predicate-argument structure and semantic roles?

**From the parse:** in *United canceled the morning flights to Houston*, the verb *canceled* has two core dependents: nsubj *United* and obj *flights* (with its whole subtree). This directly gives a **predicate-argument structure**:

cancel("United", "the morning flights to Houston")

**Abstracting the predicate:** the predicate can be normalised to a meaning rather than a word form: *canceled*, *called off*, *scrapped* all express the same event, e.g. to_call_off(...).

**Semantic roles:** go one step further and name **what role** each argument plays:

to_call_off(agent = "United", event = "the morning flights to Houston")

- *United* is the **agent**: the one performing the action.
- *the morning flights to Houston* is what is cancelled.

**Why dependencies help:** the subject and object arcs are close to these roles, and stay the same even when word order changes. In a passive sentence, *The flights were canceled by United*, the syntactic subject is *flights*, but the parse (with passive-specific labels) still allows the roles to be recovered: United remains the agent.

This is why dependency relations are called a **good proxy for semantic relationships**, and why they are used for information extraction and question answering.

---

### CONCEPT-DEP-11 · explanation · Dependency structures as graphs
*Chapter 14_Dependency Parsing (slides), p. 12*

**Student:** How is a dependency structure defined formally as a graph?

A dependency structure is a **directed graph**:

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

**Not every graph is a valid dependency tree:** additional constraints are imposed (a single root, one head per word, a unique path from the root), which turn the graph into a **tree**.

---

### CONCEPT-DEP-12 · explanation · Constraints on dependency trees
*Chapter 14_Dependency Parsing (slides), p. 13*

**Student:** What constraints must a dependency graph satisfy to be a dependency tree?

A dependency tree is a directed graph $G = (V, A)$ satisfying three restrictions:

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

**Why these constraints matter for parsing:** they define the search space. Transition-based parsers guarantee them by construction: each LEFTARC or RIGHTARC gives a word its one head and removes it from the stack, so it can never receive a second head.

---

### CONCEPT-DEP-13 · explanation · Projectivity
*Chapter 14_Dependency Parsing (slides), p. 14*

**Student:** What does it mean for a dependency arc or tree to be projective?

**Projective arc:** an arc from a head to a dependent is **projective** if there is a **path from the head to every word that lies between the head and the dependent** in the sentence.

**Projective tree:** a dependency tree is projective if **all its arcs** are projective.

**Practical test:** a tree is projective if it can be **drawn with no crossing edges** when all arcs are drawn above the sentence in word order.

**Example of a projective tree:** *United canceled the morning flights to Houston*. Every arc's span contains only words that descend from its head. For *canceled* → *flights*, the words in between, *the* and *morning*, both hang from *flights*, which descends from *canceled*.

**Non-projective example (slides):** in *JetBlue canceled our flight this morning which was already late*, the arc from *flight* to its modifier *late* is **non-projective**: the words in between, *this* and *morning*, are not reachable from *flight* (they depend on *canceled*). Drawn above the sentence, the arc *flight* → *late* crosses the arc *canceled* → *morning*.

**Why it matters:**
- many valid constructions produce **non-projective** trees, especially in languages with **flexible word order**,
- the basic **transition-based** parsers can **only produce projective trees**.

---

### CONCEPT-DEP-14 · explanation · Why transition-based parsers produce only projective trees
*Chapter 14_Dependency Parsing (slides), p. 14, 18*

**Student:** Why can't the basic arc-standard transition-based parser produce non-projective trees?

**The parser's operations:** LEFTARC and RIGHTARC can only create an arc between the **top two elements of the stack**, and the stack always holds words in their **original sentence order**.

**Consequence:** when an arc is created between two stack words, every word that originally lay **between** them must already have been **removed** from the stack. A word is only removed when it receives its head through an arc, and since it lay between the two words, it got that head **inside the span**, so it ends up under one of the two words being linked. Every word between a head and its dependent is therefore a descendant of the head: the arc is **projective**.

**A non-projective arc is impossible:** in *JetBlue canceled our flight this morning which was already late*, linking *flight* with *late* would require *this* and *morning* to be gone from the stack. But they depend on *canceled*, which is **below** *flight* on the stack. The parser can't attach *morning* to *canceled* without first removing *flight*, and once *flight* is removed, it can't get the dependent *late*.

**Practical impact:** for English most trees are projective, so this costs little. For languages with **free word order**, a noticeable share of sentences are non-projective. Fixes include extra transitions (e.g. SWAP) or graph-based parsers.

---

### CONCEPT-DEP-15 · explanation · Dependency treebanks
*Chapter 14_Dependency Parsing (slides), p. 15*

**Student:** How are dependency treebanks created?

Dependency treebanks pair sentences with their **dependency trees**. They are created in three ways:

1. **Direct human annotation:** annotators **directly produce** dependency structures for a corpus, following detailed guidelines.

2. **Hand-correction of automatic output:** an automatic parser produces initial trees, then **annotators correct** them. Faster than annotating from scratch, but there is a risk of keeping the parser's mistakes.

3. **Deterministic conversion from constituency treebanks:** existing **constituent-based** treebanks (like the Penn Treebank) are translated into dependency trees automatically, using **head rules** that identify the head child of each phrase. This was the case for a few **early** dependency treebanks.

**The largest open project:** **Universal Dependencies** (universaldependencies.org), with almost **200 treebanks** in 100+ languages, using a consistent annotation scheme.

**Uses:**
- **training** dependency parsers, including the **oracle** of transition-based parsers,
- **evaluating** parsers against gold trees,
- cross-lingual linguistic studies.

**Note:** converted treebanks inherit the original annotation choices, so consistent cross-language guidelines like UD's matter for comparability.

---

### CONCEPT-DEP-16 · explanation · Transition-based parsing
*Chapter 14_Dependency Parsing (slides), p. 16-17*

**Student:** What is the basic idea of transition-based dependency parsing?

**Inspiration: shift-reduce parsing** from compilers. Process the sentence **one word at a time**, using a **stack** as memory for words that are still waiting for their heads or dependents.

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
- **Simple:** all the linguistic knowledge is in the oracle, which can be any classifier.

---

### CONCEPT-DEP-17 · explanation · Parser configurations
*Chapter 14_Dependency Parsing (slides), p. 19*

**Student:** What is a configuration in a transition-based dependency parser?

A **configuration** represents the **current state of the parse**. It consists of three parts:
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

**For the oracle:** the configuration is the **input** of the classifier. Features (or neural representations) of the top stack words and the first buffer word are extracted from it to predict the next transition.

---

### CONCEPT-DEP-18 · explanation · The LEFTARC transition
*Chapter 14_Dependency Parsing (slides), p. 18*

**Student:** What does the LEFTARC transition do?

**LEFTARC** asserts a **head-dependent relation** between the **word at the top of the stack** (the head) and the **second word** on the stack (the dependent), then **removes the second word** from the stack.

With stack $[\dots, s_2, s_1]$ ($s_1$ on top):
- add the arc $s_1 \rightarrow s_2$,
- the stack becomes $[\dots, s_1]$.

The arc points **left** in the sentence: the dependent $s_2$ comes **before** its head $s_1$.

**Example:** stack [ROOT, book, the, morning, flight].
- LEFTARC: *flight* → *morning*; stack [ROOT, book, the, flight].
- LEFTARC: *flight* → *the*; stack [ROOT, book, flight].

**Typical uses in English:** determiners, adjectives and noun modifiers before nouns (*the* ← *flight*), subjects before verbs (*United* ← *canceled*).

**Precondition:** LEFTARC **cannot be applied when ROOT is the second element** of the stack, because ROOT cannot have an incoming arc (it would become a dependent). It also needs **at least two elements** on the stack.

**Why removing the dependent is safe:** $s_2$ has now received its one head. Since it lies to the left of $s_1$, any dependents it had between them must already have been attached (they were removed from the stack before).

---

### CONCEPT-DEP-19 · explanation · The RIGHTARC transition
*Chapter 14_Dependency Parsing (slides), p. 18*

**Student:** In arc-standard parsing, which word becomes the head when RIGHTARC is applied, and what is removed from the stack?

**RIGHTARC** asserts a **head-dependent relation** between the **second word** on the stack (the head) and the **word at the top** (the dependent), then **removes the top word** from the stack.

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

**Caution (important for the oracle):** once $s_1$ is removed, it can **no longer receive dependents**. So RIGHTARC should only be applied after the top word has collected **all its own dependents**; otherwise those dependents can never be attached.

---

### CONCEPT-DEP-20 · explanation · The SHIFT transition and preconditions
*Chapter 14_Dependency Parsing (slides), p. 18*

**Student:** What does SHIFT do, and what preconditions restrict the transitions?

**SHIFT:** remove the word at the **front of the input buffer** and **push it onto the stack**. No arc is created. It is used when the top two stack words should not (yet) be linked, so the parser needs to read further.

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

These preconditions ensure that every sequence of legal transitions produces a **valid dependency tree**: a single root, one head per word, no cycles.

---

### CONCEPT-DEP-21 · comparison · LEFTARC vs RIGHTARC
*Chapter 14_Dependency Parsing (slides), p. 18*

**Student:** What is the difference between LEFTARC and RIGHTARC in transition-based parsing?

Both create an arc between the **top two stack elements** $s_2$ (second) and $s_1$ (top), and both **remove the dependent** from the stack. They differ in **which word is the head**.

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

**Mnemonic:** the name gives the **direction of the arc** as drawn over the sentence: a left arc points from a word back to an earlier word; a right arc points forward.

---

### CONCEPT-DEP-22 · explanation · The transition-based parsing algorithm
*Chapter 14_Dependency Parsing (slides), p. 19-20*

**Student:** Explain the generic transition-based dependency parsing algorithm and its properties.

```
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

All the "intelligence" is in the **oracle**, a classifier trained on treebank data.

---

### CONCEPT-DEP-23 · explanation · Trace of 'Book me the morning flight' (first steps)
*Chapter 14_Dependency Parsing (slides), p. 21-24*

**Student:** Trace the first steps of the transition-based parse of 'Book me the morning flight'.

**Target tree:** ROOT → *book*; *book* → *me*; *book* → *flight*; *flight* → *the*; *flight* → *morning*.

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

After step 5 the stack holds *the* and *morning*, waiting for their head *flight*.

---

### CONCEPT-DEP-24 · explanation · Trace of 'Book me the morning flight' (final steps)
*Chapter 14_Dependency Parsing (slides), p. 25-26*

**Student:** How does the transition-based parse of 'Book me the morning flight' finish after all words have been shifted?

Continuing from stack [root, book, the, morning] with *flight* in the buffer:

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

**Count:** 5 words, 5 SHIFTs and 5 arc transitions: **10 = 2n** transitions. The arcs book → me, flight → morning, flight → the, book → flight, root → book form the complete tree.

---

### CONCEPT-DEP-25 · explanation · Why the oracle must be learned
*Chapter 14_Dependency Parsing (slides), p. 27*

**Student:** How is training data for a transition-based parser's oracle obtained from a treebank?

**The oracle** that greedily selects the next transition is trained by **supervised machine learning**. It needs training examples of the form

**configuration → correct transition**.

**The problem:** treebanks pair **entire sentences with their trees**, not configurations with transitions. There is no list of "at this configuration, do SHIFT".

**The solution: simulate the parser.**
1. Take each training sentence together with its **reference (gold) parse** from the treebank.
2. Run the parsing algorithm, starting from the initial configuration $\{[\text{ROOT}], [w_1, \dots, w_n], []\}$.
3. At each configuration, a **training oracle**, which has access to the gold tree, gives the **correct** transition.
4. Record each (configuration, transition) pair as a training instance, apply the transition, and continue.

**Result:** a sentence of $n$ words yields $2n$ training instances. A treebank of 40,000 sentences gives about a million examples.

**Then:** train a classifier (feature-based or neural) on these instances. At test time, there is no gold tree: the **trained classifier** replaces the training oracle and predicts transitions from features of the configuration alone.

---

### CONCEPT-DEP-26 · explanation · The training oracle's rules
*Chapter 14_Dependency Parsing (slides), p. 28*

**Student:** Given a reference parse, how does the training oracle choose the correct transition?

Since the **gold reference parse** is known, the valid head-dependent relations for the sentence are known. At each configuration, with $s_1$ the top of the stack and $s_2$ the second element, the training oracle proceeds in this order:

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

Following these rules reproduces exactly the gold tree, and the sequence of (configuration, transition) pairs becomes the training data.

---

### CONCEPT-DEP-27 · explanation · Why RIGHTARC must wait for all dependents
*Chapter 14_Dependency Parsing (slides), p. 18, 28*

**Student:** Why does the training oracle only choose RIGHTARC once the top word has received all its dependents?

**RIGHTARC removes the top word $s_1$ from the stack.** Once removed, $s_1$ is gone for good: it can **never again be the head** of an arc, because arcs are only created between stack elements.

**So if $s_1$ still has dependents later in the sentence**, applying RIGHTARC too early makes it **impossible** to attach them correctly. Those words would be forced onto a wrong head, and the gold tree could never be reached.

**Example:** *Book the flight to Houston*, gold arcs include *book* → *flight* and *flight* → *Houston* (with *Houston* → *to*).

With stack [root, book, flight] and buffer [to, Houston]:
- RIGHTARC *book* → *flight* is a **correct relation**,
- but *flight* still has the dependent *Houston*, not yet attached.

If the oracle did RIGHTARC now, *flight* would be removed, and *Houston* could later only attach to *book* or ROOT: wrong.

The oracle therefore chooses **SHIFT** (twice), then LEFTARC (*Houston* → *to*), RIGHTARC (*flight* → *Houston*), and only then RIGHTARC (*book* → *flight*).

**LEFTARC has no such condition** because the dependent it removes, $s_2$, lies to the **left** of $s_1$: in a projective tree, all its dependents are between or before them and have already been processed.

---

### CONCEPT-DEP-28 · explanation · Feature-based oracle classifiers
*Chapter 14_Dependency Parsing (slides), p. 29*

**Student:** What features does a feature-based classifier use to choose parser transitions?

The oracle can be implemented by a **classic feature-based classifier** (or by a neural classifier).

**Features generally used:**
- **word forms** of key words in the configuration,
- **lemmas**,
- **parts of speech**,
- the **head** of a word (if already assigned),
- the **dependency relation** to that head.

**For some languages, other features** may be relevant, e.g. **morphosyntactic features** such as **case marking** on subjects or objects. In a language with case endings, a nominative noun is likely a subject, an accusative one an object, whatever their position.

**Where features come from:** they are extracted from the **training configurations** produced by the training oracle: the **stack**, the **buffer**, and the **current set of relations**.

**Which positions matter most:** the transitions act on the **top two stack elements**, so features of $s_1$ and $s_2$ are central; the **first buffer word** $b_1$ helps decide whether to SHIFT (e.g. whether the next word could be a dependent of $s_1$).

**Classifier:** given these features, any classifier can be used: **multinomial logistic regression** or **support vector machines** are classic choices. The output is one of the transitions (with labels, if the parser builds labelled arcs).

---

### CONCEPT-DEP-29 · explanation · Feature templates
*Chapter 14_Dependency Parsing (slides), p. 30*

**Student:** What are feature templates, and what do notations like s1.w and b1.t mean?

**Feature templates** let us **automatically generate large numbers of specific features** from a training set, instead of writing each feature by hand.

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

**Combination templates** (like $s_1.t \circ s_2.t$) are especially useful, since the transitions depend on the **pair** of top stack words.

---

### CONCEPT-DEP-30 · explanation · Instantiating features for a configuration
*Chapter 14_Dependency Parsing (slides), p. 31-32*

**Student:** Show the features generated by the templates for the configuration with stack [root, canceled, flights] and buffer [to, Houston].

**Configuration** (from parsing *United canceled the morning flights to Houston*):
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

**What the classifier can learn from them:** a plural noun on top of a past-tense verb, followed by *to*, often means the noun has a prepositional modifier coming, so **SHIFT** rather than attaching the noun to the verb right away. Across many training configurations, the weights encode such regularities.

---

### CONCEPT-DEP-31 · explanation · Neural oracle classifiers
*Chapter 14_Dependency Parsing (slides), p. 33*

**Student:** How is a neural classifier used as the oracle of a transition-based parser?

The oracle can also be a **neural classifier**, replacing hand-designed feature templates with learned representations.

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

**What stays the same:** the transition system, the greedy algorithm and the way training data is generated. Only the classifier changes.

---

### CONCEPT-DEP-32 · comparison · Feature-based vs neural oracles
*Chapter 14_Dependency Parsing (slides), p. 29-33*

**Student:** Compare feature-based and neural classifiers as oracles for transition-based parsing.

**Feature-based oracle**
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

**Shared:** both are trained on the (configuration, transition) pairs produced by the **training oracle**, and both are used **greedily** inside the same transition system.

---

### CONCEPT-DEP-33 · comparison · Transition-based dependency parsing vs CKY
*Chapter 14_Dependency Parsing (slides), p. 19-20*

**Student:** How does transition-based dependency parsing differ from CKY constituency parsing?

**CKY (constituency)**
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

**Trade-off:** transition-based parsing is **much faster**, which matters for large-scale processing, at the cost of possible error propagation. With strong neural oracles, its accuracy is close to that of global methods.

---

### CONCEPT-DEP-34 · explanation · Labelled transitions
*Chapter 14_Dependency Parsing (slides), p. 6, 18*

**Student:** The basic transitions build unlabelled arcs. How can a transition-based parser also predict relation labels like nsubj or obj?

**The basic system** (LEFTARC, RIGHTARC, SHIFT) builds **unlabelled** arcs: it decides only which word is the head of which. But dependency grammars also indicate the **grammatical function** of each dependent (nsubj, obj, det...).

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

**Features:** the dependency relations already assigned in the configuration (e.g. whether $s_1$ already has a subject) become useful features, as the slides list among the classic feature types.

---

### CONCEPT-DEP-35 · explanation · Dependency parsing for morphologically rich languages
*Chapter 14_Dependency Parsing (slides), p. 2, 12, 29*

**Student:** What special issues arise when dependency parsing morphologically rich, free-word-order languages such as Arabic?

**1. What counts as a vertex.** In morphologically complex languages, one written word can contain several syntactic units. The Arabic word وسيكتبونها (*wa-sa-yaktubūna-hā*, "and they will write it") contains a conjunction, a future marker, a verb with its subject agreement and an object pronoun. The slides note that vertices can be **stems and affixes** rather than whole words, so the text must first be **segmented**, and the object pronoun becomes the verb's obj.

**2. Free word order.** Arabic allows both VSO (*kataba al-waladu ad-darsa*, "wrote the boy the lesson") and SVO orders. Dependency grammars handle this naturally: nsubj and obj arcs are the same whatever the position, while a constituency grammar would need separate rules.

**3. Morphological features help the oracle.** Case endings (nominative *-u* for subjects, accusative *-a* for objects), gender and number agreement between verb and subject are strong clues. The slides mention **morphosyntactic features like case marking** as useful classifier features for such languages.

**4. Non-projectivity.** Flexible order produces more **crossing arcs**, which basic transition-based parsers can't build.

**5. Resources.** Universal Dependencies includes Arabic treebanks with a consistent scheme, which makes training and cross-lingual comparison possible.

---

### CONCEPT-DEP-36 · comparison · Penn Treebank vs Universal Dependencies
*Chapter 14_Dependency Parsing (slides), p. 15*

**Student:** How do the Penn Treebank and the Universal Dependencies treebanks differ?

**Penn Treebank (PTB)**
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

Both provide the **gold trees** that parsers are trained on and evaluated against.

---

## Evaluation (held-out concepts) (100)

### CONCEPT-INTRO-EVAL-01 · explanation · Evolution of machine translation
*Chapter 01_Introduction TALN (slides), p. 21-28*

**Student:** The slides compare translations from 2005, 2017 and 2024 of the same text. What do they show about machine translation?

They show **impressive progress over two decades**, using the same English browser error message translated into French and Arabic.

**2005 (SYSTRAN and other rule-based systems):** the output is close to word-for-word and often wrong:
- wrong word senses: "click" became *cliquetez*, "Refresh button" *bouton de régénération*, "connection settings" *arrangements de raccordement*,
- clumsy or ungrammatical structure, especially in Arabic, where *click* became *طقطقة* (the sound of clicking).

**2017 (Google Translate, neural MT):** fluent and mostly correct: *Cliquez sur le bouton Actualiser*, *paramètres de connexion*, and much more natural Arabic.

**2024:** further polish: better word choices (*réessayez*, *saisi*) and correct handling of quoted interface names and acronyms such as (LAN) and (ISP).

**The lesson:** the gains come from moving away from hand-crafted rules and word-by-word substitution towards models **trained on large parallel corpora**: statistical, then neural, then transformer-based MT. These models choose word senses and structure from context, the very ambiguity problem the chapter describes.

---

### CONCEPT-INTRO-EVAL-02 · explanation · Ambiguity: pronoun reference
*Chapter 01_Introduction TALN (slides), p. 42*

**Student:** Why is 'If the baby does not thrive on cow's milk, boil it!' an example of ambiguity?

Because of the pronoun **it**. Grammatically it can refer to either singular noun before it:

- **the cow's milk:** the intended reading, i.e. boil the milk so the baby digests it better,
- **the baby:** the absurd and horrifying reading, which is grammatically just as valid.

Humans don't even notice the second reading, because **world knowledge** and common sense rule it out instantly: you boil milk, you don't boil babies. Nothing in the syntax prevents it.

For an NLP system this is a **reference (coreference) ambiguity**, a discourse-level problem. Resolving it needs more than grammar:

- **semantics:** *boil* expects something like a liquid or food as its object,
- **world knowledge:** what is plausible in a real situation.

The example shows why language understanding cannot be reduced to word-level or syntactic processing: many ambiguities are resolved only with knowledge outside the sentence.

---

### CONCEPT-INTRO-EVAL-03 · comparison · Language analysis vs language generation
*Chapter 01_Introduction TALN (slides), p. 4*

**Student:** A conversational agent has to both analyse and generate language. How do these two sides differ?

A conversational agent like Siri, Alexa or HAL runs two opposite processes.

**Analysis (input side):** from sound to meaning.
- **Automatic speech recognition (ASR):** audio to words.
- **Natural language understanding (NLU):** words to meaning and intent. What is the user asking for?
- **Main difficulty: ambiguity.** Many inputs can map to many meanings, and the system must pick the intended one.

**Generation (output side):** from meaning to sound.
- **Natural language generation (NLG):** decide what to say and phrase it as fluent, appropriate text.
- **Speech synthesis (TTS):** text to audio.
- **Main difficulty: choice.** There are many ways to express one meaning, and the system must pick a fluent, polite and contextually appropriate one (e.g. "I'm afraid I can't do that" rather than "No").

Both sides need the same linguistic knowledge (vocabulary, grammar, pragmatics), used in opposite directions. Modern LLM-based agents merge NLU and NLG into a single model, but speech recognition and synthesis are usually still separate components.

---

### CONCEPT-INTRO-EVAL-04 · explanation · NLP as an interdisciplinary field
*Chapter 01_Introduction TALN (slides), p. 18, 34*

**Student:** Why is NLP described as being at the crossroads of linguistics, computer science, mathematics and statistics?

Because building a working NLP system draws on all four:

- **Linguistics:** what is there to model? Sounds, morphology, syntax, semantics, pragmatics, discourse. Linguistics tells us what a word is, how sentences are structured and where ambiguity comes from.
- **Computer science:** how to compute it efficiently. Finite-state machines, grammars and parsing, search and dynamic programming (edit distance, CKY, Viterbi), data structures for huge vocabularies and corpora.
- **Mathematics:** the formal tools. Probability (the chain rule, Bayes' rule), linear algebra (vectors, matrices, embeddings, attention), calculus and optimisation (gradient descent).
- **Statistics and data science:** learning from data and evaluating. Estimating probabilities from corpora, smoothing, hypothesis testing, measuring whether a system is really better.

The slide adapted from Schwartz shows the same mix from the application side: machine translation, sentiment analysis, speech recognition and question answering are built with logistic regression, probabilistic modelling, recurrent networks, transformers, dynamic programming and hypothesis testing.

---

### CONCEPT-INTRO-EVAL-05 · explanation · What a conversational agent needs
*Chapter 01_Introduction TALN (slides), p. 38-39*

**Student:** Take HAL's reply 'I'm sorry Dave, I'm afraid I can't do that.' What does a system need to know to produce an exchange like this?

Big applications like conversational agents need a large amount and wide variety of knowledge. For Dave's "Open the pod bay doors, HAL" and HAL's reply, the system needs:

- **Speech analysis and generation:** recognise Dave's spoken words and speak the answer.
- **Word meanings:** *open*, *pod bay*, *doors*, including the right sense of each.
- **How words combine and what the combinations mean:** "open the pod bay doors" is an imperative, and the doors are the object of *open*.
- **Dialogue conventions,** which is pragmatics:
  - it is always polite to respond, whatever the purpose,
  - it is polite to appear cooperative even when refusing: "I'm sorry", "I'm afraid", instead of a bare "No".

So HAL's line is not just a correct sentence. It is a **socially appropriate refusal**, which requires knowing the user's intent (a command), its own goals (refuse), and how to phrase a refusal politely. This is why such applications are in the "big" class: they need every level of linguistic knowledge at once.

---

### CONCEPT-TXT-EVAL-01 · explanation · ELIZA
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 23-25*

**Student:** How did ELIZA manage to seem like a therapist using only regular expressions?

ELIZA (Joseph Weizenbaum, 1966) imitated a **Rogerian psychotherapist**, a style of therapy where the therapist mostly reflects the patient's words back. That made it possible with **pattern matching plus substitution**, and no understanding at all.

Its rules are regex substitutions like:

```
s/.* I'M (depressed|sad) .*/I AM SORRY TO HEAR YOU ARE \1/
s/.* I AM (depressed|sad) .*/WHY DO YOU THINK YOU ARE \1/
s/.* all .*/IN WHAT WAY?/
s/.* always .*/CAN YOU THINK OF A SPECIFIC EXAMPLE?/
```

- `.*` ignores everything around the keyword.
- The **capture group** `(depressed|sad)` is copied back into the answer with `\1`.
- Other rules swap pronouns, so "my friend made me come here" becomes "YOUR FRIEND MADE YOU COME HERE".

The sample dialogue ("Men are all alike." → "IN WHAT WAY") looks convincing because the therapist role lets the system answer with questions and reflections.

**The lesson:** simple regex substitution can produce surprisingly human-seeming behaviour, but ELIZA has no model of meaning. Any input outside its patterns exposes it immediately.

---

### CONCEPT-TXT-EVAL-02 · explanation · Corpus datasheets
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 32*

**Student:** What is a datasheet for a corpus and what should it document?

A **datasheet** documents the decisions behind a corpus, so that users know what the data represents and what it doesn't. Whenever you build a corpus, you should write one.

What it records:

- **Motivation:** why was the corpus collected? By whom? Who funded it?
- **Situation:** in what situation was the text written? For example doctors' notes, legal text, parliamentary proceedings, social media.
- **Collection process:** how large is it? If it is a subsample, how was it sampled? Was there **consent**? What pre-processing was applied?
- **Annotation process:** who annotated it, with what guidelines?
- **Language variety** and **demographics** of the authors.

**Why it matters:** a model inherits the properties of its training data. If you don't know that a corpus is, say, mostly formal newswire by a narrow group of authors, you can't predict that a model trained on it will struggle with dialect, code switching or other genres, or that it may carry their biases.

---

### CONCEPT-TXT-EVAL-03 · explanation · Complex morphology
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 63*

**Student:** Why do the slides show a giant Turkish word, and what does it mean for NLP?

The word is *Uygarlastiramadiklarimizdanmissinizcasina*: "(behaving) as if you are among those whom we could not civilize".

It is **one word built from many morphemes**:

*uygar* "civilised" + *las* "become" + *tir* "cause" + *ama* "not able" + *dik* (past) + *lar* (plural) + *imiz* (1st person plural possessive) + *dan* (ablative) + *mis* (past) + *siniz* (2nd person plural) + *casina* "as if".

Turkish is **agglutinative**: words are formed by chaining many affixes, each with one function.

**Consequences for NLP:**

- **Huge vocabularies:** a word-level model would see a different form for almost every combination, and most forms are rare or unseen.
- **Simple stemming fails:** chopping a few suffixes off, as Porter does for English, cannot recover the structure.
- **Morphological analysis is needed:** split words into stem + affixes, either with a morphological parser or approximately with **subword tokenisation** such as BPE.

Arabic, Finnish and many other languages have similarly rich morphology, so English-centred tools don't transfer directly.

---

### CONCEPT-TXT-EVAL-04 · explanation · Edit distance for evaluating MT and speech recognition
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 71*

**Student:** How is edit distance used to evaluate machine translation or speech recognition output?

We compare the **system output (hypothesis)** with a **human reference** at the **word level**, using the same insertion, deletion and substitution operations as for characters.

The slides' example:

```
R: Spokesman confirms     senior government adviser was shot
H: Spokesman said     the senior            adviser was shot dead
              S        I               D                      I
```

- **S**ubstitution: *confirms* → *said*.
- **I**nsertion: *the* and *dead* appear only in the hypothesis.
- **D**eletion: *government* is missing from the hypothesis.

Counting these edits, normalised by the reference length, gives the **word error rate (WER)**, the standard metric for speech recognition. Similar alignment-based ideas are used when comparing MT output to reference translations.

Edit distance also helps in **named entity extraction and coreference**: "IBM Inc." and "IBM", or "Stanford President John Hennessy" and "Stanford University President John Hennessy", are close in edit distance, which suggests they refer to the same entity.

---

### CONCEPT-TXT-EVAL-05 · explanation · Lookahead assertions
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 22*

**Student:** What are lookahead assertions in regex, like `(?=...)` and `(?!...)`?

**Lookahead assertions** check whether a pattern matches **at the current position without consuming any characters**. They are *zero-width*: the character pointer doesn't move.

- `(?=pattern)` (positive lookahead) succeeds if `pattern` **matches** next.
- `(?!pattern)` (negative lookahead) succeeds if `pattern` **does not** match next.

The slides' example: match a single word at the start of a line, **unless it starts with "Volcano"**:

```
/^(?!Volcano)[A-Za-z]+/
```

- `^` anchors at the line start.
- `(?!Volcano)` checks that the next characters are not *Volcano*, without consuming them.
- `[A-Za-z]+` then matches the word from the start.

Because the lookahead consumed nothing, the word is matched from its first letter, including words like *Vol* or *Vole*.

**Python note:** to make `^` match at the start of **every** line of a multi-line string, pass `re.MULTILINE`: `re.findall(r'^First', text, re.MULTILINE)`.

---

### CONCEPT-TXT-EVAL-06 · explanation · Unix pipeline for word counts
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 35-38*

**Student:** How does the Unix pipeline with tr, sort and uniq count word frequencies in Shakespeare?

Each command does one small step, and the pipe `|` sends its output to the next one.

```
tr 'A-Z' 'a-z' < shakes.txt | tr -sc 'A-Za-z' '\n' | sort | uniq -c | sort -n -r
```

1. `tr 'A-Z' 'a-z'`: **case folding**, so *The* and *the* are counted together.
2. `tr -sc 'A-Za-z' '\n'`: **tokenisation**. `-c` takes the **complement** of the letter set (every non-letter), and `-s` **squeezes** repeated replacements into one, so each run of non-letters becomes a single newline. Result: one word per line.
3. `sort`: alphabetical order, so identical words become adjacent.
4. `uniq -c`: merges adjacent identical lines and **counts** them.
5. `sort -n -r`: sorts by count, highest first.

Output: *the* 23243, *i* 22225, *and* 18618, *to* 16339, *of* 15687...

**"What happened here?"** The slide also shows *d* with 8954. The tokeniser splits on apostrophes, so *I'd* or *he'd* yield a separate token *d*. It shows how crude letter-only tokenisation creates odd tokens.

---

### CONCEPT-TXT-EVAL-07 · comparison · Case folding for IR vs other applications
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 58*

**Student:** Should I always lowercase text? When does case folding help and when does it hurt?

**Case folding** means reducing all letters to lower case. Whether it helps depends on the application.

**Information retrieval: usually fold.**
- Users tend to type queries in lower case, so *Apple*, *apple* and *APPLE* should all match.
- Folding merges variants and reduces sparsity.
- Possible exception: upper case in mid-sentence often signals a name. *General Motors*, *Fed* vs *fed*, *SAIL* vs *sail*.

**Sentiment analysis, machine translation, information extraction: keep case.**
- Case carries information: *US* (the country) vs *us* (the pronoun).
- Capitals help recognise named entities, and all-caps can signal emphasis or strong emotion, which matters for sentiment.
- An MT system must produce correctly capitalised output.

| | Fold case | Keep case |
|---|---|---|
| Gains | more matches, smaller vocabulary, less sparsity | keeps names, acronyms and emphasis |
| Loses | *US* = *us*, *Fed* = *fed* | *The* and *the* counted separately |

So case folding is a **design decision per task**, not a default step.

---

### CONCEPT-TXT-EVAL-08 · comparison · Chinese word tokenisation: characters vs words
*Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides), p. 41-44*

**Student:** How should Chinese text be tokenized when there are no spaces: by character or by word?

Chinese words are made of characters called **hanzi**. Each character is roughly a **morpheme** (a meaning unit), and a word has about 2.4 characters on average. But **what counts as a word is complex and not agreed upon**.

The slides' sentence 姚明进入总决赛 ("Yao Ming reaches the finals") can be segmented as:

- **3 words:** 姚明 / 进入 / 总决赛 (YaoMing, reaches, finals)
- **5 words:** 姚 / 明 / 进入 / 总 / 决赛 (Yao, Ming, reaches, overall, finals)
- **7 characters:** no words at all

| | Character tokens | Word segmentation |
|---|---|---|
| Method | trivial: each hanzi is a token | needs a segmentation model |
| Ambiguity | none | different valid segmentations |
| Meaning per token | morpheme-level | word-level |

**In practice:** for Chinese it is common to **just use characters as tokens**, since each one already carries meaning. For **Thai and Japanese**, characters carry less meaning, so real **word segmentation** is needed. The standard approach is neural sequence models trained with supervised learning.

---

### CONCEPT-LM-EVAL-01 · explanation · Choosing Training Data
*Chapter 03_Language Modeling (slides), p. 50-52*

**Student:** How should I choose the training corpus for an N-gram language model, and why does it matter so much?

An N-gram model only knows the statistics of its training corpus, so it works well only on text that **looks like** that corpus.

**Genre matters.** The Wall Street Journal is not Shakespeare: a trigram model trained on WSJ generates *"ninety nine point six billion dollars from two hundred four oh six three percent of the rates of interest..."*, while one trained on Shakespeare generates *"This shall forbid it should be branded, if renown made it empty."* A WSJ model would be very surprised (high perplexity) by Shakespeare, and the other way round.

**Guidelines:**

1. **Task-specific LM: match the genre.** For legal or medical applications, train on large amounts of legal or medical documents.
2. **Cover dialects and varieties.** Include different speakers, authors and varieties of the language. For example, African-American Vernacular English (AAVE) can use the auxiliary *finna* to mark immediate future ("My phone finna die"). A model trained only on standard written English treats such sentences as very unlikely and performs worse for those speakers.
3. **General-purpose LM: diversity.** Use many kinds of text, not just one domain, author or language.

**And still:** even a well-chosen corpus will be surprised by the test set. That is why we also need smoothing and other ways to generalize to unseen N-grams.

---

### CONCEPT-LM-EVAL-02 · explanation · Bigram Probabilities
*Chapter 03_Language Modeling (slides), p. 22*

**Student:** What kinds of linguistic knowledge do bigram probabilities actually capture? Can you give examples?

Bigram probabilities are just counts, but they capture several kinds of knowledge. Examples from the Berkeley Restaurant corpus:

**Syntax (what can follow what grammatically):**
- $P(\text{to} \mid \text{want}) = 0.66$: *want* is very often followed by an infinitive *to*.
- $P(\text{eat} \mid \text{to}) = 0.28$: after *to* comes a verb.
- $P(\text{food} \mid \text{to}) = 0$ and $P(\text{want} \mid \text{spend}) = 0$: these word orders are ungrammatical, or at least very unusual.

**World and cultural knowledge (what people actually talk about):**
- $P(\text{chinese} \mid \text{want}) = 0.0065$ vs $P(\text{english} \mid \text{want}) = 0.0011$: users of this restaurant system asked for Chinese food much more often than English food. That is a fact about the world and the users, not about grammar.

**Discourse and task conventions (how utterances are structured):**
- $P(\text{i} \mid \texttt{<s>}) = 0.25$: in this dialogue system, a quarter of requests start with "I" ("I want...", "I'm looking for...").

**The limit:** all of this is **local** (one word of context) and specific to the corpus. The same model trained on another domain would encode different "world knowledge", and it cannot capture dependencies longer than two words.

---

### CONCEPT-LM-EVAL-03 · explanation · Add-one (Laplace) Smoothing
*Chapter 03_Language Modeling (slides), p. 62-64*

**Student:** What are 'reconstituted counts' in add-one smoothing, and what does the discount tell us?

**Reconstituted counts** translate the smoothed probabilities back into counts, so we can see directly how much smoothing changed the data:

$$c^*(w_{n-1} w_n) = \frac{[C(w_{n-1} w_n) + 1] \times C(w_{n-1})}{C(w_{n-1}) + V}$$

This is the count that, with the original denominator $C(w_{n-1})$, would give the add-one probability.

**The discount** $d = c^* / c$ is the ratio of the new count to the old one. It shows how much mass each seen bigram lost to the unseen ones.

Examples from the Berkeley Restaurant corpus:

| Bigram | Raw count $c$ | Reconstituted $c^*$ | Discount $d$ |
|---|---|---|---|
| *want to* | 608 | 238 | 0.39 |
| *to spend* | 211 | 133 | 0.63 |
| *chinese food* | 82 | 8.2 | 0.10 |

**What this tells us:** add-one smoothing is far too aggressive. A frequent, reliable bigram like *want to* keeps only 39% of its count, and *chinese food* keeps only 10%, because the context *chinese* is rare (158 occurrences), so adding $V$ (about 1,400) to its denominator swamps it. The equivalent view in probabilities: $P(\text{to} \mid \text{want})$ falls from 0.66 to 0.26.

This is why add-one is not used for N-gram LMs, and why methods that discount less (interpolation, backoff) are preferred.

---

### CONCEPT-LM-EVAL-04 · explanation · Zero Probabilities and Sparsity
*Chapter 03_Language Modeling (slides), p. 49*

**Student:** The slides say 99.96% of possible bigrams never appear in Shakespeare. What does that tell us about N-gram models?

**The numbers:** the Shakespeare corpus has $N = 884{,}647$ tokens and a vocabulary of $V = 29{,}066$ word types. The number of **possible** bigrams is $V^2 \approx 844$ million, yet Shakespeare used only about **300,000** distinct bigram types. So

$$1 - \frac{300{,}000}{844{,}000{,}000} \approx 99.96\%$$

of the possible bigrams have a **zero** count.

**What it tells us:**

1. **Sparsity is the central problem of N-gram language modeling.** Most cells of the bigram table are 0, and many of those zeros are perfectly plausible word pairs that just did not happen to occur. With maximum likelihood estimates, they all get probability 0.
2. **It gets worse with N.** There are $V^3$ possible trigrams and $V^4$ possible 4-grams, while the corpus stays the same size. Almost every 4-gram context occurs once, with a single continuation.
3. **That is why high-order samples look like real Shakespeare.** Because each 4-gram context has only one continuation it has ever seen, sampling just walks through the original text. The model is **memorizing**, not generalizing.

**Consequence:** MLE N-gram tables must be combined with methods that generalize to unseen events: **smoothing**, **backoff** and **interpolation**. Later, neural models do this by sharing information between similar words through embeddings.

---

### CONCEPT-LM-EVAL-05 · comparison · Unknown Words
*Chapter 03_Language Modeling (slides), p. 74*

**Student:** What is the difference between closed-vocabulary and open-vocabulary language modeling, and how does the <UNK> token help?

**Closed vocabulary:** we know all the words in advance. The vocabulary $V$ is fixed and the test set contains no new words. This is rare outside controlled tasks.

**Open vocabulary:** the test set can contain **out-of-vocabulary (OOV)** words never seen in training: new names, typos, rare words. This is the realistic case. An MLE model would give every OOV word probability 0, so any sentence containing one gets probability 0 and perplexity becomes undefined.

| | Closed vocabulary | Open vocabulary |
|---|---|---|
| Vocabulary | fixed, known in advance | new words can appear |
| OOV words at test time | none | yes |
| Needs special handling | no | yes: `<UNK>` |

**The `<UNK>` solution** treats "unknown word" as a word of its own:

1. **Fix a lexicon** $L$ of size $V$, for example the most frequent words in training.
2. **During text normalization,** replace every training word not in $L$ with `<UNK>`.
3. **Train normally:** `<UNK>` gets counts and N-gram probabilities like any other word, e.g. $P(\texttt{<UNK>} \mid \text{the})$.
4. **At test time,** map any word not in the training vocabulary to `<UNK>` and use its probabilities.

Now no test word has a zero unigram probability.

**Note:** perplexities are only comparable between models that use the same vocabulary, since mapping more words to `<UNK>` makes text artificially easier to predict.

---

### CONCEPT-NB-EVAL-01 · explanation · Authorship attribution: the Federalist papers
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 5, 18*

**Student:** What is the Federalist papers story and why is it mentioned in a chapter on Naive Bayes?

**The story:** in 1787-1788, Alexander Hamilton, James Madison and John Jay wrote anonymous essays to convince New York to ratify the U.S. Constitution. The **authorship of 12 of the essays was disputed** between Hamilton and Madison.

**The solution:** in 1963-1964, **Mosteller and Wallace** settled the question using **Bayesian methods**. It was the first application of Bayesian inference to text classification. They modelled how often each author used particular function words (like *upon*, *while* and *whilst*) and computed which author more probably produced each disputed essay. The evidence pointed strongly to Madison.

**Why it matters here:**
- It is a classic example of **authorship identification**, one of the standard text classification tasks.
- It shows the **Bayesian idea** behind Naive Bayes: choose the class (here, the author) with the highest posterior, computed from the prior and the likelihood of the observed words.
- It shows that **frequent, "uninteresting" words** can carry a strong signal. Style lives in function words, which is another reason not to throw away stop words.

---

### CONCEPT-NB-EVAL-02 · explanation · Language identification with Naive Bayes
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 50*

**Student:** How is Naive Bayes used for language identification, and what features work best?

**The task:** determine which language a piece of text is written in. It is often the first step of an NLP pipeline.

**Features: character n-grams**, not words. They work very well:
- 2-grams like *zw*, 3-grams like *nya*, 4-grams like *ie z* or *thei*,
- or, even simpler, **byte n-grams**.

Why characters? Each language has characteristic letter sequences and spelling patterns. They appear even in very short texts, and they don't require tokenising a language you haven't identified yet.

**Training data:** multilingual text such as Wikipedia (Lui and Baldwin, 2011, used Wikipedia in 68 languages) or newswire.

**Important:** train on **many varieties of each language**: regional and social varieties of English such as African American English or Indian English, for example. Otherwise the classifier works well for the "standard" variety and **misidentifies** text written by other groups as "not English". That is a documented performance disparity, and since language ID comes first in the pipeline, those writers' text may be dropped from everything downstream.

---

### CONCEPT-NB-EVAL-03 · comparison · MPQA lexicon vs General Inquirer
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 46-47*

**Student:** What are the MPQA Subjectivity lexicon and the General Inquirer, and how do they differ?

Both are **sentiment lexicons**: pre-built word lists annotated for polarity, used when there isn't enough labelled data to learn sentiment from scratch.

**MPQA Subjectivity Cues Lexicon** (Multi-Perspective QA)
- 6,885 words from 8,221 lemmas.
- 2,718 positive and 4,912 negative.
- Each entry is annotated for **intensity**: strong or weak.
- Positive: *admirable, beautiful, confident, dazzling, ecstatic, favor, glee, great*. Negative: *awful, bad, bias, catastrophe, cheat, deny, envious, foul, harsh, hate*.

**The General Inquirer**
- Positiv (1,915 words) and Negativ (2,291 words).
- Many **other categories** too: Strong vs Weak, Active vs Passive, Overstated vs Understated, Pleasure, Pain, Virtue, Vice, Motivation, Cognitive Orientation...
- Free for research use; downloadable as a spreadsheet.

| | MPQA | General Inquirer |
|---|---|---|
| Focus | subjectivity and polarity | broad content analysis |
| Extra annotation | strong/weak intensity | dozens of semantic and psychological categories |

In a classifier, either one is used the same way: add features that count how many words of the text are in the positive and negative lists.

---

### CONCEPT-NB-EVAL-04 · explanation · Censorship harms in toxicity detection
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 70*

**Student:** How can toxicity classifiers end up censoring the groups they are supposed to protect?

**Toxicity detection** classifies text as hate speech, abuse, harassment or other toxic language. It is widely used for **online content moderation**.

**The problem:** these classifiers **incorrectly flag non-toxic sentences that simply mention minority identities**. Studies found this for:
- sentences mentioning **women** (Park et al., 2018),
- sentences mentioning **disabled people**, e.g. containing the word *blind* (Hutchinson et al., 2020).

The classifier has learned that these identity words often appear in toxic training examples, since they are frequent *targets* of abuse, so it treats the words themselves as toxic.

**Downstream harms:**
- **censorship** of speech by disabled people and other groups,
- their speech becomes **less visible** online,
- writers may be **nudged to avoid these words**, making people less likely to write about themselves or their communities.

So a tool meant to protect these groups ends up silencing them. It is a clear case of a classifier that is accurate on average but harmful for specific groups, and it illustrates why per-group evaluation matters.

---

### CONCEPT-NB-EVAL-05 · explanation · Performance disparities across languages and varieties
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 71*

**Student:** What are performance disparities in text classification?

A performance disparity occurs when a classifier **works well for some groups of users or texts and badly for others**.

**Two sources:**

1. **Across languages.** Text classifiers perform worse on many of the world's languages because of **lack of data or labels**. Most labelled datasets are in English and a few other high-resource languages.

2. **Across varieties of the same language.** Even for English, classifiers perform worse on **non-standard varieties**.
   - Example task: **language identification** ("Is this post in English?"), often the first step of an NLP pipeline.
   - English detection performs worse for African American writers (Blodgett and O'Connor, 2017) and writers from India (Jurgens et al., 2017).

**Why it is serious:** if language ID wrongly says "not English", the post is **dropped before any later processing**: sentiment analysis, search, moderation. Those writers become invisible to every downstream system.

**Remedy:** train on **many varieties of each language**, and evaluate accuracy **separately per variety**, not only in aggregate.

---

### CONCEPT-NB-EVAL-06 · explanation · Topic classification of medical articles
*Chapter 04_Naive Bayes - Text Classification - SA (slides), p. 7-8*

**Student:** The slides show a MEDLINE article with MeSH categories. What kind of classification task is that?

It is **topic (subject category) classification**: assigning a document to one or more categories from a predefined set.

**MeSH** (Medical Subject Headings) is a controlled hierarchy of subject categories used to index the MEDLINE database of biomedical articles. Example categories: *Antagonists and Inhibitors*, *Blood Supply*, *Chemistry*, *Drug Therapy*, *Embryology*, *Epidemiology*...

**What makes it different from spam or sentiment:**
- **Many classes**, not two. Evaluation needs per-class precision and recall, combined by micro- or macro-averaging.
- Often **multi-label**: one article can be about both *Drug Therapy* and *Epidemiology*. A common approach is one binary classifier per category.
- The classes are organised in a **hierarchy**, so an error between sibling categories is less serious than one between distant branches.

**Why it matters:** indexing millions of articles by hand is slow and expensive. Automatic classification lets researchers find relevant literature by subject.

Bag-of-words Naive Bayes is a natural baseline here, since topic is largely determined by which content words occur (*receptor*, *dose*, *prevalence*...).

---

### CONCEPT-LR-EVAL-01 · explanation · Logistic regression as the basis of neural networks
*Chapter 05_Logistic Regression (slides), p. 3, 44*

**Student:** The slides say logistic regression is the foundation of neural networks. In what sense?

A logistic regression classifier is essentially **a single neural unit**:

- it computes a **weighted sum** of its inputs plus a bias: $z = \mathbf{w} \cdot \mathbf{x} + b$,
- applies a **non-linear activation**, the sigmoid $\sigma(z)$,
- and outputs a value between 0 and 1.

That is exactly what one neuron in a neural network does (Chapter 7). The multinomial version, with one weight vector per class and a **softmax** on top, is exactly the **output layer** of most neural classifiers and language models.

**The training machinery is also the same:**
- the **cross-entropy loss**,
- **gradient descent**, usually stochastic or mini-batch,
- **regularisation** to fight overfitting (L2, or dropout in neural nets).

**What neural networks add:** several layers of such units stacked together. The hidden layers **learn the features** automatically instead of having them designed by hand (lexicon counts, pronoun counts...).

**One important difference:** logistic regression's loss is **convex**, so gradient descent finds the global minimum. A multi-layer network's loss is **non-convex**, so training can end in a local minimum.

---

### CONCEPT-LR-EVAL-02 · explanation · Convexity of the logistic regression loss
*Chapter 05_Logistic Regression (slides), p. 44*

**Student:** Why does it matter that the logistic regression loss is convex?

A **convex function** has the shape of a bowl: **only one minimum**, and no local dips where an algorithm could get stuck.

**For logistic regression:**
- the cross-entropy loss, as a function of $w$ and $b$, is convex,
- so **gradient descent from any starting point is guaranteed to find the minimum**, given a suitable learning rate,
- that is why the weights can simply be initialised to 0, as in the worked example.

**Practical consequences:**
- Training is **reliable and reproducible**: different initialisations reach the same solution.
- If results are poor, the cause is the features, the data or the hyperparameters, not bad luck in optimisation.

**Contrast with neural networks:** the loss of a multi-layer network is **non-convex**. It has many local minima and saddle points, so:
- the starting point matters, and weights must be initialised **randomly** (with zeros, all units would learn the same thing),
- different runs can end at different solutions,
- extra techniques are needed to train well (learning-rate schedules, careful initialisation).

Adding L2 regularisation keeps the logistic regression objective convex.

---

### CONCEPT-LR-EVAL-03 · explanation · Softmax with two classes equals the sigmoid
*Chapter 05_Logistic Regression (slides), p. 73-76*

**Student:** Is binary logistic regression just a special case of softmax regression? How does softmax with two classes relate to the sigmoid?

Yes. With $K = 2$ classes, softmax reduces to the sigmoid.

Take two classes with scores $z_1 = \mathbf{w}_1 \cdot \mathbf{x} + b_1$ and $z_0 = \mathbf{w}_0 \cdot \mathbf{x} + b_0$. Softmax gives

$$p(y = 1 \mid x) = \frac{e^{z_1}}{e^{z_1} + e^{z_0}}$$

Divide the numerator and denominator by $e^{z_1}$:

$$p(y = 1 \mid x) = \frac{1}{1 + e^{-(z_1 - z_0)}} = \sigma(z_1 - z_0)$$

and

$$z_1 - z_0 = (\mathbf{w}_1 - \mathbf{w}_0) \cdot \mathbf{x} + (b_1 - b_0)$$

So a two-class softmax model is **exactly** a binary logistic regression with weights $\mathbf{w} = \mathbf{w}_1 - \mathbf{w}_0$ and bias $b = b_1 - b_0$.

**Consequences:**
- Only the **difference** between class scores matters. Adding the same constant to every class score doesn't change the softmax.
- Binary logistic regression needs only **one** weight vector instead of two: the second would be redundant.
- The multiclass cross-entropy $-\log \hat{y}_c$ reduces to the binary $-[y\log\hat{y} + (1-y)\log(1-\hat{y})]$, and the gradients match the binary $(\hat{y} - y)\,x$.

---

### CONCEPT-LR-EVAL-04 · explanation · Why cross-entropy is called that
*Chapter 05_Logistic Regression (slides), p. 34-36, 71*

**Student:** Why is the logistic regression loss called cross-entropy, and why do we maximise log probability?

**Maximum likelihood.** Training chooses the parameters that **maximise the log probability of the true labels** in the training data, given the observations. For one example this is $\log p(y \mid x)$. Flipping the sign gives a loss to minimise: $-\log p(y \mid x)$, the **negative log likelihood**.

**Why "cross-entropy".** In information theory, the cross-entropy between a true distribution $p$ and a model distribution $q$ is

$$H(p, q) = -\sum_k p_k \log q_k$$

Here the **true distribution** is the gold label as a one-hot vector $\mathbf{y}$, and the **model distribution** is the prediction $\hat{\mathbf{y}}$. So

$$H(\mathbf{y}, \hat{\mathbf{y}}) = -\sum_k y_k \log \hat{y}_k = -\log \hat{y}_c$$

which is exactly our loss. With two classes it becomes $-[y \log \hat{y} + (1-y)\log(1-\hat{y})]$.

**Why logs:**
- the log is monotonic, so maximising $\log p$ also maximises $p$,
- products over training examples become **sums**, which are easier to differentiate and numerically stable,
- the resulting gradient has the simple form $(\hat{y} - y)\,x$.

The same loss trains neural language models, where it is directly related to **perplexity**.

---

### CONCEPT-LR-EVAL-05 · explanation · Why use log of word count as a feature
*Chapter 05_Logistic Regression (slides), p. 25-26*

**Student:** In the sentiment features, why is x6 the log of the word count rather than the raw word count?

In the example, $x_6 = \ln(66) = 4.19$ for a 66-word review. Using the **log** instead of the raw count has several advantages:

- **Comparable scale.** The other features are small counts (3, 2, 3) or binary values (0/1). Raw lengths can be in the hundreds or thousands, so a raw length feature would dominate $z = \mathbf{w} \cdot \mathbf{x} + b$ unless its weight were tiny. The log brings it to a similar range: $\ln 66 = 4.19$, $\ln 1000 = 6.9$.
- **Diminishing effect.** The difference between a 50-word and a 100-word review is probably more meaningful than the difference between 1,050 and 1,100 words. The log captures this: equal **ratios** of length give equal changes in the feature.
- **Easier optimisation.** Features on very different scales make gradient descent zig-zag, since one learning rate doesn't suit all weights. Similar scales help it converge.

**General lesson:** in logistic regression, the feature designer chooses not only *which* properties to include but also *how to scale* them. Common choices are binary indicators, counts, logs of counts, and normalising features to zero mean and unit variance.

---

### CONCEPT-VEC-EVAL-01 · explanation · Basic-level categories
*Chapter 06_Vector Semantics and Embeddings (slides), p. 16-18*

**Student:** Between furniture, chair and rocking chair, why is 'chair' considered the basic level?

Concept hierarchies have three levels:

- **Superordinate:** *furniture*
- **Basic:** *chair*, *lamp*, *table*
- **Subordinate:** *office chair*, *piano chair*, *rocking chair*, *desk lamp*, *coffee table*

The **basic level** is special psychologically. Basic-level things are "**human-sized**", and they come with a **cluster of interactional properties**:

- We know **how to interact** with a chair: we sit on it. For *furniture* there is no single action.
- Try to "imagine a furniture" without picturing a specific chair, table or bed: you can't. Superordinate categories have no common shape.

**Properties of basic-level categories:**
- distinctive actions are associated with them,
- they are **learned earliest** in childhood,
- their **names are shortest** (*chair* vs *rocking chair*),
- their **names are most frequent**.

**For NLP:** basic-level words are the most frequent ones in text, so their embeddings are the best estimated. People also naturally use basic-level terms in questions and descriptions, so a system that only knows the precise subordinate or the abstract superordinate term may misunderstand ordinary language.

---

### CONCEPT-VEC-EVAL-02 · explanation · Connotation and affective dimensions
*Chapter 06_Vector Semantics and Embeddings (slides), p. 19-20*

**Student:** What is connotation, and how can a word's affective meaning be represented with valence, arousal and dominance?

**Connotation** is the **affective meaning** of a word: the feeling attached to it, beyond what it denotes.
- Positive connotation: *happy*. Negative: *sad*.
- It can be subtle. *Copy*, *replica*, *reproduction* are positive or neutral; *fake*, *knockoff*, *forgery* are negative, although they denote nearly the same thing.
- **Evaluation** (sentiment) is part of it: *great*, *love* vs *terrible*, *hate*.

**Osgood et al. (1957)** found that words vary along **three affective dimensions**:
- **Valence:** the pleasantness of the stimulus.
- **Arousal:** the intensity of emotion it provokes.
- **Dominance:** the degree of control it exerts.

Values from the NRC VAD Lexicon (Mohammad, 2018), from 0 to 1:

| | High | Low |
|---|---|---|
| Valence | *love* 1.000, *happy* 1.000 | *toxic* 0.008, *nightmare* 0.005 |
| Arousal | *elated* 0.960, *frenzy* 0.965 | *mellow* 0.069, *napping* 0.046 |
| Dominance | *powerful* 0.991, *leadership* 0.983 | *weak* 0.045, *empty* 0.081 |

So each word's connotation becomes a **point in a 3-dimensional space**. This was an early form of the idea at the heart of this chapter: **meaning as a vector**.

---

### CONCEPT-VEC-EVAL-03 · explanation · Human word-similarity ratings
*Chapter 06_Vector Semantics and Embeddings (slides), p. 11*

**Student:** How do we get human judgements of word similarity, for example in SimLex-999, and what are they used for?

We **ask people** to rate how similar two words are. **SimLex-999** (Hill et al., 2015) contains 999 word pairs rated for **similarity** on a scale from 0 to 10:

| word 1 | word 2 | similarity |
|---|---|---|
| vanish | disappear | 9.8 |
| behave | obey | 7.3 |
| belief | impression | 5.95 |
| muscle | bone | 3.65 |
| modest | flexible | 0.98 |
| hole | agreement | 0.3 |

SimLex deliberately measures **similarity, not relatedness**. Related but dissimilar pairs (like *coffee* and *cup*) get **low** scores.

**What it is used for: evaluating embeddings.**
1. For each pair, compute the **cosine** between the two word vectors.
2. Compare the model's ranking of pairs with the human ranking, usually with **Spearman correlation**.
3. A higher correlation means the embedding space better reflects human judgements.

This is an **intrinsic** evaluation: it tests the vectors directly, without a downstream task. Because SimLex separates similarity from relatedness, it penalises embeddings (e.g. trained with large windows) that put topically related words close together.

---

### CONCEPT-VEC-EVAL-04 · explanation · Diachronic embeddings and semantic change
*Chapter 06_Vector Semantics and Embeddings (slides), p. 100*

**Student:** How can word embeddings be used to study how word meanings change over time?

**Method:** train **separate embeddings on text from different decades** and compare a word's neighbourhood across them.

Hamilton, Leskovec and Jurafsky (2016) used about **30 million books from 1850 to 1990** (Google Books data).

**What it shows:** a word's **nearest neighbours shift** as its meaning shifts. Classic examples from that work:
- *gay*: from neighbours like *cheerful*, *bright* in the 1900s to *homosexual*, *lesbian* in the 1990s,
- *broadcast*: from sowing seeds (*sow*, *seed*) to radio and television,
- *awful*: from "full of awe" (*solemn*, *majestic*) to "very bad" (*terrible*, *horrible*).

**A technical point:** embeddings trained separately are in **different coordinate systems**, so vectors from different decades can't be compared directly. The spaces must first be **aligned** (e.g. by a rotation), or one can compare the **lists of neighbours**.

**Why it matters:** it gives linguists and historians a quantitative tool. The study found statistical regularities: more frequent words change meaning more slowly, and more polysemous words change faster.

It also explains why a model trained on old text can misunderstand modern usage, and vice versa.

---

### CONCEPT-VEC-EVAL-05 · explanation · Cultural bias in embedding analogies
*Chapter 06_Vector Semantics and Embeddings (slides), p. 101*

**Student:** What does it mean that word embeddings reflect cultural bias? What did the 'man is to computer programmer' study show?

Bolukbasi et al. (2016) applied the **analogy (parallelogram) method** to word2vec embeddings trained on news text:

- "Paris : France :: Tokyo : x" gives *x* = *Japan*, a correct, factual relation.
- "father : doctor :: mother : x" gives *x* = **nurse**.
- "man : computer programmer :: woman : x" gives *x* = **homemaker**.

**Why it happens:** embeddings are learned from co-occurrence in human-written text. If the corpus more often associates women with nursing and homemaking and men with doctors and programmers, the vectors **encode those stereotypes** as directions in space. The model is not "wrong" about its data; the data reflects historical and cultural bias.

**Why it is harmful:** embeddings are used as components in real systems. A hiring tool that searches for programmers using embeddings could rank men's CVs higher. That is a **representational harm** that becomes an **allocational** one.

**Responses:**
- **debiasing** methods, e.g. identifying a gender direction and removing it from words that should be neutral (the paper's proposal), although later work showed bias often remains,
- auditing embeddings before use, and evaluating downstream systems per group.

---

### CONCEPT-VEC-EVAL-06 · explanation · Embeddings as a tool to measure historical stereotypes
*Chapter 06_Vector Semantics and Embeddings (slides), p. 102*

**Student:** How did Garg et al. use embeddings to quantify 100 years of gender and ethnic stereotypes?

Garg, Schiebinger, Jurafsky and Zou (2018) turned the bias in embeddings into a **measurement tool** for social science.

**Method:**
1. Train embeddings on text from each decade of the 20th century.
2. For each adjective, compute a **bias score**: how much closer it is to words for women (*she*, *woman*...) than to words for men, or to names typical of a given ethnicity.
3. Track how the scores change over decades.

**Findings:**
- **Competence adjectives** (*smart, wise, brilliant, resourceful, thoughtful, logical*) were **biased towards men**, a bias that **slowly decreased from 1960 to 1990**.
- **Dehumanising adjectives** (*barbaric, monstrous, bizarre*) were **biased towards Asians in the 1930s**, with the bias decreasing over the 20th century.
- The embedding-based results **matched old surveys** of stereotypes done in the 1930s.

**Why it matters:** the same property that makes embeddings dangerous in applications, faithfully absorbing the associations in text, makes them useful for **studying** society. Embeddings act as a record of the stereotypes present in the writing of each era.

---

### CONCEPT-NN-EVAL-01 · explanation · Why non-linear activations are necessary
*Chapter 07_Neural Networks (slides), p. 5, 18-21*

**Student:** Why do neural networks need non-linear activation functions? Couldn't we just stack linear layers?

**Stacking linear layers gives nothing new.** Suppose two layers with no activation:

$$\mathbf{h} = W^{[1]}\mathbf{x} + \mathbf{b}^{[1]}, \qquad \mathbf{y} = W^{[2]}\mathbf{h} + \mathbf{b}^{[2]}$$

Substituting:

$$\mathbf{y} = W^{[2]}W^{[1]}\mathbf{x} + (W^{[2]}\mathbf{b}^{[1]} + \mathbf{b}^{[2]}) = W'\mathbf{x} + \mathbf{b}'$$

with $W' = W^{[2]}W^{[1]}$. That is **a single linear layer**. However many linear layers you stack, the network computes a linear function, so it can only draw a linear decision boundary.

**Consequence:** such a network **cannot solve XOR**, which is not linearly separable. It is no more powerful than logistic regression.

**With a non-linearity** $g$ (ReLU, tanh, sigmoid) between layers:

$$\mathbf{y} = W^{[2]}\, g(W^{[1]}\mathbf{x} + \mathbf{b}^{[1]}) + \mathbf{b}^{[2]}$$

the layers no longer collapse. The hidden layer can transform the input into a new space in which the problem *is* linearly separable, as in the XOR example. With enough hidden units, such networks can approximate a very wide range of functions.

That is why every unit applies $a = f(z)$ instead of just outputting $z$.

---

### CONCEPT-NN-EVAL-02 · comparison · ReLU vs sigmoid in hidden layers
*Chapter 07_Neural Networks (slides), p. 12, 82*

**Student:** Why is ReLU usually preferred over the sigmoid for hidden layers?

**ReLU** (rectified linear unit): $\text{ReLU}(z) = \max(0, z)$. **Sigmoid**: $\sigma(z) = \frac{1}{1+e^{-z}}$.

**Reasons ReLU usually wins in hidden layers:**

1. **No saturation for positive inputs.** The sigmoid flattens for large $|z|$, so its derivative approaches 0 and learning stalls. ReLU's derivative is exactly **1** for all positive $z$.
2. **Gradients survive depth.** Backpropagation multiplies one activation derivative per layer. The sigmoid's derivative is at most 0.25, so gradients shrink quickly through many layers (**vanishing gradients**). ReLU passes them unchanged through active units.
3. **Cheap to compute:** a comparison instead of an exponential.
4. **Sparse activations:** many units output exactly 0, which can make representations more efficient.

**Where the sigmoid is still used:** at the **output** of binary classifiers, where we need a probability in $(0,1)$, and inside gates (as in LSTMs).

**ReLU's weakness:** units whose input is always negative output 0 and receive **zero gradient**, so they can "die" and stop learning. Variants such as leaky ReLU keep a small slope for $z < 0$.

| | Sigmoid | ReLU |
|---|---|---|
| Output range | (0, 1) | [0, ∞) |
| Derivative | ≤ 0.25, vanishes at extremes | 0 or 1 |
| Typical use | output layer, gates | hidden layers |

---

### CONCEPT-NN-EVAL-03 · comparison · Concatenating vs pooling embeddings
*Chapter 07_Neural Networks (slides), p. 43-44, 56, 61*

**Student:** The feedforward language model concatenates its context embeddings, but the sentiment classifier averages them. Why the difference?

**Concatenation (feedforward LM):** $\mathbf{e} = [E\mathbf{x}_{t-3}; E\mathbf{x}_{t-2}; E\mathbf{x}_{t-1}]$, size $3d$.
- **Keeps position**: the first $d$ entries are always the word 3 positions back, the last $d$ the previous word. The weights in $W$ can treat each position differently.
- This matters for language modelling: the **previous word** is usually far more predictive of the next word than the word three positions back, and order matters ("dog bites" vs "bites dog").
- It requires a **fixed number** of words, which the sliding window guarantees.

**Pooling (sentiment classifier):** $\mathbf{x} = \text{mean}(e(w_1), \dots, e(w_n))$, size $d$.
- **Discards position**, giving a bag-of-embeddings.
- Works for texts of **any length**, which classification requires: reviews have very different lengths.
- For sentiment, **which** words occur matters more than where they occur, so losing order is an acceptable trade.

| | Concatenation | Pooling |
|---|---|---|
| Input size | $(N-1) \times d$ | $d$ |
| Word order | kept | lost |
| Variable length | no: needs a fixed window | yes |
| Suited to | next-word prediction | text classification |

RNNs and transformers remove this trade-off: they handle any length *and* keep order.

---

### CONCEPT-NN-EVAL-04 · explanation · Parameters of a feedforward neural LM
*Chapter 07_Neural Networks (slides), p. 55-61*

**Student:** In a feedforward neural language model, which parameters are learned during training, and how many are there?

Take a window of 3 context words, embedding size $d$, hidden size $d_h$ and vocabulary $V$.

**Learned parameters:**

| Parameter | Shape | Role |
|---|---|---|
| $E$ | $d \times |V|$ | embedding of every vocabulary word |
| $W$ | $d_h \times 3d$ | hidden layer weights |
| $\mathbf{b}$ | $d_h$ | hidden layer bias |
| $U$ | $|V| \times d_h$ | output layer: one score per vocabulary word |

**Example:** $|V| = 50{,}000$, $d = 300$, $d_h = 500$:
- $E$: $300 \times 50{,}000 = 15$ million
- $W$: $500 \times 900 = 450{,}000$
- $U$: $50{,}000 \times 500 = 25$ million

So almost all the parameters are in the **embedding matrix and the output layer**, both proportional to $|V|$.

**Training:** self-supervised, like word2vec. Every position in a corpus gives an example (the 3 previous words, the actual next word). The loss is the cross-entropy $-\log \hat{y}_{w_t}$, and **backpropagation updates all four**, including $E$. So the network **learns embeddings as a by-product** of language modelling.

**Alternative:** initialise $E$ with **pretrained** embeddings (word2vec, GloVe) and either freeze them or fine-tune them. Freezing helps when training data is small.

---

### CONCEPT-NN-EVAL-05 · explanation · Logistic regression as a one-layer network
*Chapter 07_Neural Networks (slides), p. 24-26*

**Student:** The slides draw binary and multinomial logistic regression as one-layer networks. What does that look like?

**Binary logistic regression = a 1-layer network with one output unit.**
- Inputs $x_1, \dots, x_n$ (the input layer, which is **not counted** as a layer).
- One output unit computing $\hat{y} = \sigma(\mathbf{w} \cdot \mathbf{x} + b)$.
- Each input connects to the output with one weight $w_i$.

**Multinomial logistic regression = a 1-layer, fully connected network with $K$ output units.**
- Every input connects to **every** output unit, so the weights form a matrix $W$ of shape $K \times n$.
- Output scores $\mathbf{z} = W\mathbf{x} + \mathbf{b}$, then $\hat{\mathbf{y}} = \text{softmax}(\mathbf{z})$.
- The softmax generalises the sigmoid: for $\mathbf{z} = [0.6, 1.1, -1.5, 1.2, 3.2, -1.1]$ it gives $[0.055, 0.090, 0.0067, 0.10, 0.74, 0.010]$.

**Why the view is useful:** it shows that a neural network is logistic regression **plus hidden layers**. Insert a hidden layer $\mathbf{h} = g(W\mathbf{x} + \mathbf{b})$ before the output and you get a 2-layer feedforward network: the output layer is the same logistic regression, but it now operates on **learned features** $\mathbf{h}$ instead of the raw inputs.

Training is unchanged: cross-entropy loss and gradient descent, with backpropagation to reach the hidden weights.

---

### CONCEPT-RNN-EVAL-01 · comparison · Simple RNN vs LSTM
*Chapter 08_RNNs-LSTMs (slides), p. 29-32, 37*

**Student:** Summarise the main differences between a simple RNN and an LSTM.

**Simple RNN**
- One state, the hidden state: $\mathbf{h}_t = g(U\mathbf{h}_{t-1} + W\mathbf{x}_t)$.
- The same hidden layer must both serve the **current decision** and **carry information forward**.
- The state is **completely rewritten** at every step by a matrix multiplication and a squashing function.
- Backpropagation through time multiplies gradients repeatedly, so they **vanish**. Information is in practice fairly local.

**LSTM**
- Two states: the **cell state** $\mathbf{c}_t$ (long-term memory) and the **hidden state** $\mathbf{h}_t$ (output).
- **Gates** (forget, input, output), each a sigmoid layer used as a soft mask, decide what to erase, what to add and what to expose.
- The cell is updated **additively**: $\mathbf{c}_t = \mathbf{c}_{t-1} \odot \mathbf{f}_t + \mathbf{i}_t$. With the forget gate near 1, information and gradients pass through many steps nearly unchanged.
- Handles long-distance dependencies such as *flights ... were*.

| | Simple RNN | LSTM |
|---|---|---|
| States | $\mathbf{h}$ | $\mathbf{c}$ and $\mathbf{h}$ |
| Weight matrices per layer | 1 set ($U$, $W$) | about 4 sets (3 gates + candidate) |
| Long-range memory | weak | strong |
| Cost | lower | about 4× the computation |

Both are trained by unrolling and backpropagation, and both process sequences one step at a time.

---

### CONCEPT-RNN-EVAL-02 · explanation · Why RNNs are slow to train on long sequences
*Chapter 08_RNNs-LSTMs (slides), p. 6-9*

**Student:** Why are RNNs hard to parallelise, and why does that matter?

**The recurrence is sequential.** To compute $\mathbf{h}_t = g(U\mathbf{h}_{t-1} + W\mathbf{x}_t)$, you need $\mathbf{h}_{t-1}$, which needs $\mathbf{h}_{t-2}$, and so on. The steps of one sequence **must be computed one after another**.

**Consequences:**
- **Forward pass:** for a sequence of length $n$, there are $n$ dependent steps. GPUs are fast at doing many independent operations at once, but here each step must wait for the previous one. The only easy parallelism is across different sequences in a mini-batch.
- **Backward pass:** backpropagation through time also goes step by step, in reverse, and the unrolled graph must keep all $n$ hidden states in memory.
- **Long documents** are therefore slow to process, and are often split into shorter chunks, which cuts long-range context.

**Why it matters historically:** this, together with the difficulty of using distant information, motivated the **transformer** (Chapter 9). Transformers remove the recurrence and use **attention** to relate all positions **at once**. Every position in a sequence can be computed **in parallel** during training, which is what made training on huge corpora, and therefore LLMs, practical.

---

### CONCEPT-RNN-EVAL-03 · explanation · Gradient flow through the LSTM cell state
*Chapter 08_RNNs-LSTMs (slides), p. 30-31, 37*

**Student:** Why does the LSTM's cell state help gradients flow back over many time steps?

**In a simple RNN**, the gradient flowing from $\mathbf{h}_t$ back to $\mathbf{h}_{t-1}$ passes through the recurrent weight matrix $U$ and the derivative of the activation (e.g. tanh). Over $k$ steps it is multiplied by roughly $k$ such factors. If they are mostly smaller than 1, it **vanishes** exponentially; if larger, it **explodes**.

**In an LSTM**, the cell state is updated by

$$\mathbf{c}_t = \mathbf{c}_{t-1} \odot \mathbf{f}_t + \mathbf{i}_t$$

So the derivative of $\mathbf{c}_t$ with respect to $\mathbf{c}_{t-1}$ along this direct path is just the **forget gate** $\mathbf{f}_t$, applied element-wise:
- **no multiplication by a weight matrix**,
- **no squashing derivative**.

If the network learns to keep the forget gate **close to 1** for a memory cell, the gradient passes back through many steps **almost unchanged**. That is why this path is sometimes called a "highway" for the gradient.

**Effect:** an error at time $t$ (e.g. predicting *were* wrongly) can send a useful signal back to the time step where *flights* was read. The network can therefore **learn** to store that information. The gates themselves decide, from data, how long each piece of memory is kept.

---

### CONCEPT-RNN-EVAL-04 · explanation · Dot-product attention example
*Chapter 08_RNNs-LSTMs (slides), p. 53*

**Student:** Compute the attention weights and context vector for decoder state h = [1, 0] and encoder states [1, 0], [0, 1] and [1, 1].

**Step 1: dot-product scores** between the decoder state $\mathbf{h}^d = [1, 0]$ and each encoder state:

- $\mathbf{h}^e_1 = [1, 0]$: score $= 1 \cdot 1 + 0 \cdot 0 = 1$
- $\mathbf{h}^e_2 = [0, 1]$: score $= 0$
- $\mathbf{h}^e_3 = [1, 1]$: score $= 1$

**Step 2: softmax** over the scores $[1, 0, 1]$:

$$e^1 = 2.718, \quad e^0 = 1, \quad e^1 = 2.718, \qquad \text{sum} = 6.437$$

$$\alpha = [0.422,\; 0.155,\; 0.422]$$

**Step 3: context vector** as the weighted sum of the encoder states:

$$\mathbf{c} = 0.422\,[1, 0] + 0.155\,[0, 1] + 0.422\,[1, 1] = [0.845,\; 0.578]$$

**Interpretation:** encoder states 1 and 3, which point in a direction similar to the decoder state, receive most of the weight. State 2, which is orthogonal to it, receives the least, but still some, because the softmax never gives exactly 0.

The resulting context is a **blend** dominated by the relevant states, and it changes at every decoding step as the decoder state changes.

---

### CONCEPT-RNN-EVAL-05 · explanation · Exposure bias
*Chapter 08_RNNs-LSTMs (slides), p. 17, 49*

**Student:** What problem arises because RNN language models are trained with teacher forcing but generate text using their own predictions?

**During training (teacher forcing):** at every step, the model is given the **correct** previous tokens from the training data, whatever it predicted.

**During generation:** there is no gold text. The model must feed in **its own** previously generated tokens.

**The mismatch is called exposure bias:**
- the model was **never exposed** during training to histories containing its own mistakes,
- at generation time, one unlikely or wrong word puts it in a context **unlike anything it was trained on**,
- it may then make further errors, which **compound** along the sequence: repetitions, drifting off topic, ungrammatical continuations.

**Why teacher forcing is still used:** without it, early in training the model would be conditioning on nonsense, so learning would be slow and unstable. Teacher forcing also allows every position of a sequence to be trained at once.

**Mitigations:**
- **Scheduled sampling:** gradually replace some gold inputs with the model's own predictions during training.
- **Better decoding:** beam search, or sampling strategies that avoid very unlikely tokens.
- **Larger, better models**, which make fewer early mistakes in the first place.

The same issue applies to the decoder of encoder-decoder models.

---

### CONCEPT-TRF-EVAL-01 · explanation · Attention for agreement and word sense
*Chapter 09_The Transformer (slides), p. 14-15*

**Student:** How can attention help with 'The keys to the cabinet are on the table' and 'I walked along the pond, and noticed one of the trees along the bank'?

Both examples show that the context needed to interpret a word can be **far away**, and not the closest word.

**1. Syntactic agreement:** *The **keys** to the cabinet **are** on the table.*
- The verb must agree with its subject *keys* (plural), not the closer noun *cabinet* (singular).
- When the model computes the representation for the verb position, an attention head can give a **high weight to *keys***, directly, however many words lie between them. A head that has learned to track subjects would do exactly this.
- A simple RNN must instead carry "plural subject" through its state past *cabinet*, and the closer singular noun tends to interfere.

**2. Word sense disambiguation:** *I walked along the **pond**, and noticed one of the trees along the **bank**.*
- *Bank* is ambiguous: riverside or financial institution.
- Attending to *pond* (and *trees*, *walked along*) pulls the contextual embedding of *bank* towards the **riverside** sense.

**The general point:** attention builds each token's contextual embedding by **selectively integrating** information from the relevant words, wherever they are. Stacking layers lets these integrations compound: later layers work with representations that are already contextualised.

---

### CONCEPT-TRF-EVAL-02 · explanation · Attention as the only cross-token component
*Chapter 09_The Transformer (slides), p. 43*

**Student:** In a transformer block, which components look at other tokens and which work on one token at a time?

**Per-token components** (each applies to a single residual stream, i.e. one position):
- the **feedforward network**: the same weights applied independently to each token's vector,
- **layer normalisation**: statistics computed over one token's vector,
- the **residual additions**.

**The only cross-token component: attention.** It is the only place where information about **other** tokens enters a token's representation.

**Elhage et al. (2021)** offer a useful picture: **attention heads literally move information from the residual stream of a neighbouring token into the current token's stream**. A head that attends from *it* to *chicken* copies (a projection of) the *chicken* information into the stream of *it*. The FFN can then process that combined information within the stream.

**Consequences:**
- Without attention, a transformer would process each token in isolation, like a bag of independent vectors.
- In a causal LM, the **mask on the attention** is enough to prevent any use of future tokens, because no other component mixes positions.
- The per-token components are what allow the whole block to be **parallelised** trivially across positions.

---

### CONCEPT-TRF-EVAL-03 · explanation · Worked example of one attention step
*Chapter 09_The Transformer (slides), p. 24*

**Student:** Compute the causal attention output for token 2, given q2 = [1, 1], keys k1 = [1, 0], k2 = [0, 1], values v1 = [2, 0], v2 = [0, 4] and d_k = 2.

Token 2 can attend to positions 1 and 2 (causal: $j \le 2$).

**1. Scaled scores:** $\sqrt{d_k} = \sqrt{2} \approx 1.414$.

$$\text{score}_{21} = \frac{\mathbf{q}_2 \cdot \mathbf{k}_1}{\sqrt{2}} = \frac{1 \cdot 1 + 1 \cdot 0}{1.414} = 0.707$$

$$\text{score}_{22} = \frac{\mathbf{q}_2 \cdot \mathbf{k}_2}{\sqrt{2}} = \frac{1 \cdot 0 + 1 \cdot 1}{1.414} = 0.707$$

**2. Softmax:** the two scores are equal, so

$$\alpha_{21} = \alpha_{22} = 0.5$$

**3. Weighted sum of values:**

$$\mathbf{a}_2 = 0.5\,[2, 0] + 0.5\,[0, 4] = [1, 2]$$

**Variation:** if instead $\mathbf{q}_2 = [2, 0]$, the scores would be $2/1.414 = 1.414$ and $0$, giving

$$\alpha_{21} = \frac{e^{1.414}}{e^{1.414} + e^{0}} = \frac{4.11}{5.11} \approx 0.80, \qquad \alpha_{22} \approx 0.20$$

and $\mathbf{a}_2 = 0.8\,[2, 0] + 0.2\,[0, 4] = [1.6, 0.8]$.

The query decides **which keys match**, and the output is built from the **values** of the matching positions.

---

### CONCEPT-TRF-EVAL-04 · explanation · Parameter count of a transformer block
*Chapter 09_The Transformer (slides), p. 31, 39, 54*

**Student:** Roughly how many parameters does one transformer block have with d = 512, 8 heads and d_ff = 2048?

Take $d = 512$, $h = 8$, $d_k = d_v = d/h = 64$, $d_{ff} = 2048$.

**Multi-head attention:**
- Each head has $W^Q$, $W^K$, $W^V$ of shape $512 \times 64$: $3 \times 32{,}768 = 98{,}304$ per head.
- 8 heads: $786{,}432$, which is $3d^2$.
- Output projection $W^O$: $(h d_v) \times d = 512 \times 512 = 262{,}144$, i.e. $d^2$.
- Total attention: $4d^2 = 1{,}048{,}576$ (plus small biases, if used).

**Feedforward network:**
- $W_1$: $512 \times 2048 = 1{,}048{,}576$, plus $b_1$: 2,048.
- $W_2$: $2048 \times 512 = 1{,}048{,}576$, plus $b_2$: 512.
- Total FFN: about $2{,}099{,}712$, i.e. $2 d\, d_{ff}$.

**Two layer norms:** $\gamma$ and $\beta$ each of size 512, so $2 \times 2 \times 512 = 2{,}048$.

**Block total: about 3.15 million parameters**, roughly **one third attention and two thirds FFN**.

A model with 12 such blocks has about 38 million parameters in its blocks, plus the embedding matrix ($|V| \times d$; with $|V| = 50{,}000$, another 25.6 million, shared with the output layer if weights are tied).

---

### CONCEPT-TRF-EVAL-05 · explanation · Relative position representations
*Chapter 09_The Transformer (slides), p. 61*

**Student:** What does it mean to represent relative rather than absolute position in a transformer?

**Absolute** position methods give each position its **own** vector ("this is position 17") and add it to the token embedding at the input.

**Relative** position methods instead encode **the distance between two tokens** ("this key is 3 positions before the query") directly in the **attention computation**.

**Why relative position is attractive:**
- Many linguistic relations depend on **relative** distance rather than absolute index. "The word just before me" matters wherever the sentence starts in the context window.
- A pattern learned at one position **transfers** to every other position automatically.
- Behaviour on **longer sequences** than those seen in training is often better, since distances seen in training still occur.
- It avoids the problem of absolute embeddings for **far positions**, which get few training examples.

**How it is done (in general terms):** the attention score between query $i$ and key $j$ is modified by a term that depends only on $i - j$, for example a learned bias per distance, or a **rotation** of the query and key vectors by angles proportional to their positions, so that their dot product depends on the offset (as in RoPE, widely used in current LLMs).

The slides mention these as "more complex positional embedding methods"; the textbook discusses them further.

---

### CONCEPT-LLM-EVAL-01 · explanation · LLMs and privacy
*Chapter 10_Large Language Models (slides), p. 65*

**Student:** How can a large language model leak private information?

**LLMs can memorise and reproduce parts of their training data.** An adversary can craft prompts that make the model **extract training text**, including a person's **name, phone number, email address or home address**. One news report was titled "How Strangers Got My Email Address From ChatGPT's Model".

**Why it happens:**
- web-scraped pretraining data contains personal information despite filtering,
- large models can memorise rare sequences they saw, especially ones that appear several times,
- generation can reproduce those sequences verbatim when prompted with the right prefix.

**Even more serious:** when an LLM is trained or finetuned on **extremely sensitive private datasets**, such as **electronic health records**, leaked text could reveal medical information about real patients.

**Mitigations:**
- filter PII from training data and **deduplicate** (memorisation is strongest for repeated text),
- techniques like differential privacy during training,
- output filters that block personal data,
- careful governance of what data is used for finetuning.

For our project, this is a reason to keep real student data (like the pilot study results) out of training data unless it is anonymised.

---

### CONCEPT-LLM-EVAL-02 · explanation · Copyright and misinformation risks
*Chapter 10_Large Language Models (slides), p. 66-67*

**Student:** What are the copyright and misinformation concerns around LLMs?

**Copyright:**
- LLMs are trained on large amounts of **copyrighted text**: novels, non-fiction books, newspaper articles.
- **Lawsuits:** authors sued OpenAI claiming mass infringement of hundreds of thousands of novels; **The New York Times** sued OpenAI and Microsoft, arguing that millions of its articles were used to train chatbots that **now compete with it**. Courts have so far dismissed some claims and allowed others to continue.
- The key open question is whether training is a **transformative fair use**, and what happens when a model can reproduce or substitute for the original works.

**Misinformation:**
- LLMs can be used by **malicious actors** to generate text for:
  - **misinformation** (e.g. false and misleading information about elections),
  - **phishing**,
  - other socially harmful activities such as **extremist propaganda**.
- LLMs make such text **cheap, fluent and produced at scale**, and also personalised.
- Even without malicious users, chatbots have generated **false information** on topics like elections (a hallucination problem).

Both issues show that LLM harms come not only from model errors but also from **how the models are built** (data) and **how they are used**.

---

### CONCEPT-LLM-EVAL-03 · comparison · Continued pretraining vs prompting
*Chapter 10_Large Language Models (slides), p. 10-13, 44*

**Student:** When should I adapt an LLM with continued pretraining instead of just prompting it?

**Prompting** (no training)
- Frame the task as a text prefix: "The sentiment of ... is:", "Q: ... A:", or text + "tl;dr".
- **No weights change**; works immediately with any pretrained model.
- Limited by what the model already knows and by the context window.
- Best when the task is general and the model already handles the domain well.

**Continued pretraining** (finetuning type 1)
- Further train **all parameters** on new domain text with the **same next-word objective** and cross-entropy loss.
- Teaches the model **new knowledge or language**: a specialised medical or legal domain, or a language that was rare in pretraining.
- Costs compute and memory, needs a good amount of in-domain text, and risks **forgetting** some general knowledge.

| | Prompting | Continued pretraining |
|---|---|---|
| Changes weights | no | yes, all of them |
| Needs | a good prompt | a domain corpus and GPUs |
| Adds new knowledge | no (only what fits in the prompt) | yes |
| Cost | inference only | training |

**Middle ground:** **parameter-efficient finetuning** such as LoRA, which adapts the model with a small fraction of trainable parameters, and **retrieval** (RAG), which adds knowledge through the prompt at inference time.

---

### CONCEPT-LLM-EVAL-04 · explanation · Temperature: a numeric example
*Chapter 10_Large Language Models (slides), p. 25-26*

**Student:** Given logits [3, 1, 0], what are the probabilities at temperature 1, 0.5 and 2?

$$\mathbf{y} = \text{softmax}(\mathbf{u}/\tau)$$

**$\tau = 1$:** logits $[3, 1, 0]$.
$e^3 = 20.09$, $e^1 = 2.72$, $e^0 = 1$, sum $= 23.81$.
Probabilities $\approx [0.84, 0.11, 0.04]$.

**$\tau = 0.5$:** logits become $[6, 2, 0]$.
$e^6 = 403.4$, $e^2 = 7.39$, $e^0 = 1$, sum $= 411.8$.
Probabilities $\approx [0.98, 0.018, 0.002]$.

**$\tau = 2$:** logits become $[1.5, 0.5, 0]$.
$e^{1.5} = 4.48$, $e^{0.5} = 1.65$, $e^0 = 1$, sum $= 7.13$.
Probabilities $\approx [0.63, 0.23, 0.14]$.

| $\tau$ | top word | second | third |
|---|---|---|---|
| 0.5 | 0.98 | 0.018 | 0.002 |
| 1 | 0.84 | 0.11 | 0.04 |
| 2 | 0.63 | 0.23 | 0.14 |

**Observations:**
- Lower temperature makes the distribution **sharper**, approaching greedy decoding.
- Higher temperature makes it **flatter**, so less likely words are sampled more often: more diverse, but riskier.
- The **ranking never changes**; only the gaps between the probabilities do.

---

### CONCEPT-LLM-EVAL-05 · comparison · Scaling model size vs scaling data
*Chapter 10_Large Language Models (slides), p. 52-55*

**Student:** With a fixed compute budget, should we train a bigger model or train on more data?

**The scaling laws** say loss falls as a **power law** in model size $N$, data size $D$ and compute $C$. With a fixed compute budget, roughly $C \propto N \times D$ (each training token costs work proportional to the number of parameters), so **making the model bigger means training it on fewer tokens**, and vice versa.

**Bigger model, less data**
- More capacity to store knowledge and patterns.
- But an under-trained large model wastes its capacity: it hasn't seen enough text to fill it.

**Smaller model, more data**
- Each parameter is better trained.
- Cheaper and faster to **run** afterwards, which matters because inference is paid for every query.
- But a model that is too small hits a capacity ceiling.

**What practice has shown:** the early scaling-law work (Kaplan et al., 2020) favoured growing models faster than data. Later work found that many large models were **under-trained**, and that compute-optimal training uses **many more tokens per parameter**. Recent models follow this: Llama 3.1 405B was trained on over 15 trillion tokens, and smaller Llama models were trained on similarly huge amounts of data.

**Rule of thumb:** balance both, and lean towards more data if the model will be used heavily, since a smaller model is cheaper to serve.

---

### CONCEPT-MLM-EVAL-01 · explanation · Why masked LMs aren't used to generate text
*Chapter 11_Masked Language Models (slides), p. 6, 12*

**Student:** Why isn't BERT used to write text the way GPT is?

**Its training objective doesn't match generation.**
- BERT is trained to fill in **masked tokens** using context on **both sides**. It never learns to model $P(w_t \mid w_{<t})$, the probability of the next word given only the past, which is exactly what left-to-right generation needs.
- At generation time the right-hand context **doesn't exist yet**, so the bidirectional attention has nothing to look at on that side, a situation the model never saw in training.

**Its architecture doesn't support it efficiently.**
- It is an **encoder only**: it maps $n$ input vectors to $n$ contextual output vectors of the same length. There is no decoder producing an open-ended output sequence.
- Every new token would change the representation of all earlier tokens (they can attend to it), so the whole sequence would need re-encoding at each step.

**What it is good at instead:** producing **contextualised representations** of a given text, used with small heads for classification, tagging, extractive question answering (pointing to a span) and retrieval.

So the slides say bidirectional encoders produce an encoding for each input token but **generally aren't used to produce running text by decoding or sampling**.

---

### CONCEPT-MLM-EVAL-02 · comparison · Classification head vs tagging head
*Chapter 11_Masked Language Models (slides), p. 24-29*

**Student:** When fine-tuning BERT, how does a sequence classification head differ from a sequence labelling head?

Both add a small classifier on top of the pretrained encoder; they differ in **which output vectors** they use and **how many decisions** they make.

**Sequence classification** (sentiment, topic, NLI)
- Input to the head: **one vector**, $\mathbf{z}_{CLS}$, the final output of the [CLS] token.
- Weights: $W_C \in \mathbb{R}^{c \times d_h}$, with $c$ the number of classes.
- Output: **one** distribution $\text{softmax}(W_C \mathbf{z}_{CLS})$ for the whole input.
- Loss: one cross-entropy per sequence.

**Sequence labelling** (POS tagging, NER)
- Input to the head: **every token's** output vector $\mathbf{z}_i$.
- Weights: $W_K \in \mathbb{R}^{k \times d_h}$, with $k$ the number of tags, **shared across positions**.
- Output: **one distribution per token**, $\text{softmax}(W_K \mathbf{z}_i)$; take the argmax tag for each.
- Loss: cross-entropy averaged over tokens.

| | Classification | Labelling |
|---|---|---|
| Vectors used | $\mathbf{z}_{CLS}$ | all $\mathbf{z}_i$ |
| Decisions | 1 per input | 1 per token |
| Example | 3-way sentiment: $3 \times 768$ | 17 POS tags: $17 \times 768$ |

In both cases training uses labelled data and cross-entropy, and the pretrained layers can be frozen or lightly updated.

---

### CONCEPT-MLM-EVAL-03 · explanation · Why only sampled tokens count in the MLM loss
*Chapter 11_Masked Language Models (slides), p. 14, 17*

**Student:** In masked language modelling, all tokens go through the model. Why do only the sampled tokens contribute to the loss?

**For unsampled tokens the task would be trivial.** In a bidirectional encoder, every position can attend to **itself**. If the model had to predict an unchanged, unsampled token, it could simply **copy its own input** through attention and the residual connections. The loss would teach nothing about language.

**Sampled tokens are hidden or unreliable.**
- For the 80% replaced with [MASK], the identity is **truly hidden**: it must be inferred from the surrounding words.
- For the 10% replaced with a random word, the visible token is **wrong**: the model must notice this from context.
- For the 10% left unchanged, the model doesn't know which positions are unchanged, so it must still check the word against the context rather than copy it blindly.

So the loss is computed only on the set $M$ of sampled tokens:

$$L_{MLM} = -\frac{1}{|M|}\sum_{i \in M}\log P(x_i \mid \mathbf{z}_i)$$

**The other tokens still matter:** they provide the **context** through self-attention. Every token participates in computing representations; only the sampled ones are used as prediction targets.

**Trade-off:** with about 15% of tokens sampled, each sequence gives fewer training signals than in causal LM training.

---

### CONCEPT-MLM-EVAL-04 · explanation · Choosing an encoder for a classification project
*Chapter 11_Masked Language Models (slides), p. 9-10, 23-27*

**Student:** I need to classify Arabic and English student questions by chapter. Would BERT or XLM-RoBERTa be a better choice, and how would I fine-tune it?

**Model choice:**
- The **original BERT** has an **English-only** vocabulary of 30,000 subword tokens. Arabic text would be broken into poor or unknown pieces, so it is a bad fit.
- **XLM-RoBERTa** was trained on about 300 billion tokens in **100 languages**, with a **250,000-token** multilingual vocabulary. It handles Arabic and English in the same model, so it fits mixed-language questions.
- Trade-off: XLM-R large has about **550M parameters** vs about 100M for BERT, so it is slower and needs more memory (a smaller "base" version exists).

**Fine-tuning plan (sequence classification):**
1. Collect labelled data: questions with their chapter labels (e.g. 14 classes).
2. Tokenise with the model's tokenizer; questions are short, far below the 512-token limit.
3. Add a classifier head on the [CLS]-position vector: $W_C \in \mathbb{R}^{14 \times d_h}$, followed by a softmax.
4. Train with cross-entropy. Start by updating the head and the **final few layers**, which the slides note usually gives reasonable performance with minimal changes.
5. Evaluate on held-out questions with accuracy and per-class F1.

Questions that are written in a mix of Arabic and English in one sentence are well handled by a single multilingual subword vocabulary.

---

### CONCEPT-MLM-EVAL-05 · comparison · MLM objective vs NSP objective
*Chapter 11_Masked Language Models (slides), p. 13-21*

**Student:** Compare BERT's two pretraining objectives, MLM and NSP.

**Masked Language Modelling (MLM)**
- **What is predicted:** the original identity of **sampled tokens** (15%; 80% [MASK], 10% random, 10% unchanged).
- **Output used:** the final vector $\mathbf{z}_i$ of each sampled token, through $W_V \in \mathbb{R}^{|V| \times d_h}$ and a softmax over the vocabulary.
- **Loss:** average cross-entropy over sampled tokens.
- **Knowledge learned:** **word-level** contextual representations: meaning, syntax, word sense.

**Next Sentence Prediction (NSP)**
- **What is predicted:** whether segment B **really follows** segment A (50% true pairs, 50% random).
- **Output used:** $\mathbf{z}_{CLS}$, through $W_{NSP} \in \mathbb{R}^{2 \times d_h}$ and a softmax over 2 classes.
- **Loss:** cross-entropy for each pair.
- **Knowledge targeted:** **sentence-pair** relations, useful for paraphrase, entailment and coherence tasks.

| | MLM | NSP |
|---|---|---|
| Unit | token | sentence pair |
| Classes | $|V|$ | 2 |
| Vector used | $\mathbf{z}_i$ (sampled) | $\mathbf{z}_{CLS}$ |
| Kept in later models | yes | dropped in RoBERTa |

In BERT the two losses are **combined**. RoBERTa showed that MLM alone, with more data and longer training, works at least as well.

---

### CONCEPT-MLM-EVAL-06 · explanation · Size of BERT's MLM output layer
*Chapter 11_Masked Language Models (slides), p. 9, 16*

**Student:** In BERT-base, how many parameters does the masked-LM output matrix W_V have, and how does that compare with a 3-class classification head?

**MLM output layer:** for each masked position, $\mathbf{y}_i = \text{softmax}(W_V \mathbf{z}_i)$ with $W_V \in \mathbb{R}^{|V| \times d_h}$.

For BERT-base, $|V| = 30{,}000$ subword tokens and $d_h = 768$:

$$30{,}000 \times 768 = 23{,}040{,}000 \approx 23 \text{ million parameters}$$

(plus 30,000 biases if a bias is used). That is close to a **quarter** of BERT's roughly 100 million parameters.

**In practice**, $W_V$ is usually **tied** to the input embedding matrix (also $30{,}000 \times 768$), so these weights are shared rather than added.

**3-class classification head:** $W_C \in \mathbb{R}^{3 \times 768}$:

$$3 \times 768 = 2{,}304 \text{ parameters}$$

**Comparison:** the fine-tuning head is about **10,000 times smaller** than the MLM output layer. The MLM head is only needed for **pretraining**: for fine-tuning it is discarded and replaced by the small task head on $\mathbf{z}_{CLS}$.

**For XLM-RoBERTa** ($|V| = 250{,}000$, $d_h = 1024$), the same matrix would have $256$ million entries, which shows how a large multilingual vocabulary dominates the model's size.

---

### CONCEPT-QA-EVAL-01 · explanation · Computing MRR for a test set
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 44-45*

**Student:** A QA system is tested on four questions. The first correct answer is at rank 1, rank 4, rank 2, and not returned at all. What is its MRR?

**Reciprocal rank of each question** ($1/\text{rank}$ of the first correct answer, 0 if none):

| Question | First correct at | RR |
|---|---|---|
| 1 | rank 1 | 1 |
| 2 | rank 4 | 0.25 |
| 3 | rank 2 | 0.5 |
| 4 | not returned | 0 |

**Standard MRR** (average over all questions):

$$MRR = \frac{1 + 0.25 + 0.5 + 0}{4} = \frac{1.75}{4} = 0.4375$$

**Variant that ignores questions with score zero:**

$$MRR = \frac{1.75}{3} \approx 0.583$$

**Remarks:**
- For question 2, the reciprocal rank is $\frac{1}{4}$, not $\frac{1}{2}$: three wrong answers before the right one put it at rank 4. (Slide 44 gives ½ for this same situation, which doesn't match the definition.)
- Always report which version is used, since ignoring zeros can make a system that often fails completely look much better.
- Improving question 2 from rank 4 to rank 1 would raise the MRR by $0.75 / 4 \approx 0.19$, more than fixing question 4 to rank 2 ($0.5 / 4 = 0.125$).

---

### CONCEPT-QA-EVAL-02 · explanation · Computing MAP for two queries
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 30-31*

**Student:** Query 1 returns R, N, R, N, N, R (3 relevant documents in total). Query 2 returns N, R, N, R (2 relevant in total). Compute the MAP.

**Average precision:** note the precision at each rank where a **relevant** document appears, and average these values.

**Query 1:** R N R N N R
- Rank 1 (R): precision $1/1 = 1.0$
- Rank 3 (R): $2/3 \approx 0.667$
- Rank 6 (R): $3/6 = 0.5$

$$AP_1 = \frac{1.0 + 0.667 + 0.5}{3} \approx 0.722$$

**Query 2:** N R N R
- Rank 2 (R): $1/2 = 0.5$
- Rank 4 (R): $2/4 = 0.5$

$$AP_2 = \frac{0.5 + 0.5}{2} = 0.5$$

**MAP:**

$$MAP = \frac{0.722 + 0.5}{2} \approx 0.611$$

**Interpretation:**
- Query 1 scores higher because a relevant document is at **rank 1**.
- In query 2, both relevant documents are found, but each is preceded by a non-relevant one, halving the precision at each hit.
- If query 2 had put its relevant documents at ranks 1 and 2, $AP_2$ would be 1.0 and the MAP 0.861: MAP rewards putting relevant documents at the top.

---

### CONCEPT-QA-EVAL-03 · explanation · BM25 saturation in numbers
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 14-17*

**Student:** Using BM25 with k = 1.2, how much does the term-frequency part grow for tf = 1, 2 and 10, compared with tf-idf's log tf? Also, what changes for a document twice the average length with b = 0.75?

**BM25 tf part** (with $b = 0$, so no length effect):

$$f(tf) = \frac{tf\,(k+1)}{tf + k} = \frac{2.2\,tf}{tf + 1.2}$$

| $tf$ | BM25 | tf-idf: $1 + \log_{10} tf$ | raw count |
|---|---|---|---|
| 1 | $2.2/2.2 = 1.00$ | 1.00 | 1 |
| 2 | $4.4/3.2 = 1.375$ | 1.30 | 2 |
| 10 | $22/11.2 = 1.96$ | 2.00 | 10 |
| $\infty$ | $\to 2.2$ | $\to \infty$ | $\to\infty$ |

BM25 **saturates** at $k + 1 = 2.2$: going from 10 to 1,000 occurrences barely changes the score, whereas the log keeps growing.

**Length normalisation**, $b = 0.75$, $|d| = 2 \times avgDL$:

$$k\left(1 - b + b\frac{|d|}{avgDL}\right) = 1.2\,(0.25 + 1.5) = 2.1$$

For $tf = 2$: $f = \frac{2 \times 2.2}{2 + 2.1} = \frac{4.4}{4.1} \approx 1.07$, versus $1.375$ for an average-length document.

So a long document needs **more occurrences** of a term to earn the same score: matching *transformer* twice in a 2,000-word chapter counts less than twice in a 1,000-word section.

---

### CONCEPT-QA-EVAL-04 · comparison · RAG vs plain LLM prompting for QA
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 3-6, 38-41*

**Student:** For a question answering system, what are the advantages and disadvantages of RAG compared with just prompting an LLM?

**Plain prompting** (`Q: ... A:`)
- Answers from knowledge **stored in the model's parameters**.
- Simple: one LLM call, no index to build.
- Works for common, stable facts.
- **Hallucinates**, especially in specialised domains (69-88% for legal questions in one study).
- **Cannot cite evidence.**
- Knows nothing **after its training cutoff** or about **private data**.

**RAG** (retrieve passages, then generate from them)
- Answers are **grounded** in retrieved text from a curated collection.
- Can show the **source passage**, so users can verify.
- Works on **proprietary** and **up-to-date** data: just add documents to the index.
- More components: chunking, an index, a retriever, maybe a re-ranker, a longer prompt (more cost and latency).
- **Depends on retrieval quality:** if the right passage isn't found, the answer may still be wrong or the model may fall back on hallucination.

| | Prompting | RAG |
|---|---|---|
| Knowledge source | parameters | retrieved documents + parameters |
| Evidence | none | source passages |
| Private / recent data | no | yes |
| Main failure | hallucination | retrieval misses |
| Complexity | low | higher |

For an assistant over specific material, such as a course's slides, RAG is the natural choice.

---

### CONCEPT-QA-EVAL-05 · explanation · Computing tf-idf weights
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 10*

**Student:** In a collection of 10 documents, the term 'attention' appears 10 times in document d and occurs in 1 document overall; the term 'model' appears 100 times in d and occurs in all 10 documents. Compute their tf-idf weights in d.

**Formulas:**

$$tf_{t,d} = 1 + \log_{10}\text{count}(t,d), \qquad idf_t = \log_{10}\frac{N}{df_t}$$

**attention:**
- $tf = 1 + \log_{10} 10 = 1 + 1 = 2$
- $idf = \log_{10}(10/1) = 1$
- tf-idf $= 2 \times 1 = 2$

**model:**
- $tf = 1 + \log_{10} 100 = 1 + 2 = 3$
- $idf = \log_{10}(10/10) = \log_{10} 1 = 0$
- tf-idf $= 3 \times 0 = 0$

**Interpretation:**
- *model* occurs ten times more often in the document, but because it appears in **every** document it doesn't help distinguish $d$ from the others, so its weight is **zero**.
- *attention* appears in only this document, so it gets the **full idf** and characterises the document.
- The log in tf compresses counts: 100 occurrences give tf = 3, not 100, so even without idf, *model* would only be 1.5 times as heavy as *attention*.

**Middle case:** a term in 5 of the 10 documents would get $idf = \log_{10} 2 \approx 0.301$.

---

### CONCEPT-QA-EVAL-06 · explanation · Building an inverted index
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 20-21*

**Student:** Build the inverted index for D1 'rag uses retrieval', D2 'retrieval needs an index', D3 'rag reduces hallucination', and show how the query 'rag retrieval' uses it.

**Inverted index** (term, document frequency in braces, then postings as doc [count]):

```
an            {1} -> 2 [1]
hallucination {1} -> 3 [1]
index         {1} -> 2 [1]
needs         {1} -> 2 [1]
rag           {2} -> 1 [1] -> 3 [1]
reduces       {1} -> 3 [1]
retrieval     {2} -> 1 [1] -> 2 [1]
uses          {1} -> 1 [1]
```

**Answering the query "rag retrieval":**
1. Look up *rag* in the dictionary: postings {1, 3}.
2. Look up *retrieval*: postings {1, 2}.
3. **Candidates** = union = {1, 2, 3}. Only these documents need scoring; in a large collection, most documents are never touched.
4. Score them with the stored counts and dfs. With $N = 3$, both terms have $idf = \log_{10}(3/2) \approx 0.176$.
   - D1 contains **both** terms, so it ranks first.
   - D2 and D3 each contain one; their exact order depends on normalisation (D3 and D2 differ in length).

**Note:** both query terms have the same df here, so neither is favoured by idf. In a real collection, the rarer term would weigh more.

---

### CONCEPT-QA-EVAL-07 · explanation · Interpolated precision for a short ranked list
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 26-27*

**Student:** A query has 4 relevant documents. The system returns R, R, N, N, R, N. Compute precision and recall at each rank and the interpolated precision at recall 0.25, 0.5, 0.75 and 1.0.

**Precision and recall at each rank** (4 relevant documents in total):

| Rank | Judgement | Precision | Recall |
|---|---|---|---|
| 1 | R | 1/1 = 1.00 | 1/4 = 0.25 |
| 2 | R | 2/2 = 1.00 | 2/4 = 0.50 |
| 3 | N | 2/3 = 0.67 | 0.50 |
| 4 | N | 2/4 = 0.50 | 0.50 |
| 5 | R | 3/5 = 0.60 | 3/4 = 0.75 |
| 6 | N | 3/6 = 0.50 | 0.75 |

**Interpolated precision:** $\text{IntPrecision}(r) = \max_{i \ge r}\text{Precision}(i)$, the best precision at any recall **at or above** $r$.

- $r = 0.25$: all points have recall ≥ 0.25 → max is **1.00**.
- $r = 0.5$: points at recall 0.5 or 0.75 → max(1.00, 0.67, 0.50, 0.60, 0.50) = **1.00**.
- $r = 0.75$: points at recall 0.75 → max(0.60, 0.50) = **0.60**.
- $r = 1.0$: the fourth relevant document is never retrieved, so no point reaches recall 1.0 → **0**.

**Observation:** the raw precision drops to 0.50 at rank 4 and recovers to 0.60 at rank 5. The interpolated curve ignores this dip and is non-increasing: 1.0, 1.0, 0.6, 0.

---

### CONCEPT-QA-EVAL-08 · explanation · Precision and recall of a result list
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 22*

**Student:** A search returns 10 documents, 6 of which are relevant. The collection contains 15 relevant documents for this query. What are precision and recall, and what do they not tell us?

**Definitions:** $T$ = returned documents, $R$ = relevant returned documents, $U$ = all relevant documents in the collection.

$$\text{Precision} = \frac{|R|}{|T|} = \frac{6}{10} = 0.6$$

$$\text{Recall} = \frac{|R|}{|U|} = \frac{6}{15} = 0.4$$

**Interpretation:**
- 60% of what the user sees is useful.
- The system found only 40% of the relevant documents that exist.
- F1 (harmonic mean): $\frac{2 \times 0.6 \times 0.4}{0.6 + 0.4} = 0.48$.

**What they don't tell us: the order.** These numbers are identical whether the 6 relevant documents are at ranks 1-6 or at ranks 5-10. A user who reads only the first few results would have a very different experience in the two cases.

**Better for ranked results:**
- precision and recall computed **at each rank**, giving a **precision-recall curve**, interpolated for comparison,
- **average precision / MAP**: with relevant documents at ranks 1-6, AP over the 15 relevant documents would be $6/15 = 0.4$; at ranks 5-10 it would be much lower ($\frac{1}{15}(\frac{1}{5}+\frac{2}{6}+\frac{3}{7}+\frac{4}{8}+\frac{5}{9}+\frac{6}{10}) \approx 0.17$).

---

### CONCEPT-QA-EVAL-09 · explanation · Designing a RAG pipeline for course material
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 35-41*

**Student:** How would you design a RAG system that answers students' questions from a course's lecture slides?

**1. Prepare the collection (offline).**
- Extract the text of each chapter's slides.
- **Chunk** it into passages of about 100-300 tokens, ideally along slide boundaries, so each passage is about one topic. Keep metadata: chapter, slide number.

**2. Index.**
- **Sparse:** build a **BM25** inverted index, good for exact terms like "BM25", "LoRA", "Viterbi".
- **Dense:** encode every passage once with a **bi-encoder** and store the vectors, good for paraphrased questions.

**3. Retrieve (per question).**
- Encode the question, take the top candidates from both indexes (a hybrid).
- Optionally **re-rank** the top 20-50 with a **cross-encoder**, keep the best 3-5.

**4. Generate.**
- Prompt the LLM with the passages, an instruction like "Based on these texts, answer this question; say if the answer isn't in them", and the question.
- Return the answer **with its source slides**, so students can check.

**5. Evaluate.**
- Retrieval: **MRR** or recall@k on questions with known source slides.
- Answers: **exact match** on multiple-choice items, **token F1** or human rating for free text.

**Pitfalls:** formulas and tables extract badly from slides; a question needing two chapters may need **multi-hop** retrieval.

---

### CONCEPT-QA-EVAL-10 · explanation · Why stop lists became less common
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 19*

**Student:** Why do modern IR systems rarely use stop lists, even though stop words carry little meaning?

**What stop lists were for:**
- removing very frequent function words (*the*, *a*, *to*) that carry **little semantic weight**,
- **shrinking the inverted index**: these words have the longest postings lists, since they appear in almost every document.

**Why they're less needed now:**

1. **idf already does the job.** A word that occurs in nearly every document has $idf = \log_{10}(N/df_t) \approx 0$, so its tf-idf or BM25 contribution to the score is close to zero. It is automatically down-weighted without being removed.

2. **Efficiency has improved.** Storage and index compression make the extra postings affordable, and query processing can skip low-idf terms when needed.

3. **Removing them hurts some queries.** Phrase and title search breaks: *to be or not to be* becomes just *not*; *The Who* or *Let It Be* lose their meaning. Positional queries can't match exact phrases containing removed words.

4. **Dense retrievers need them.** For BERT-based encoders, function words carry syntactic information ("flights **to** Paris" vs "flights **from** Paris"), so the full text is encoded.

**Still useful:** stop-word removal remains occasionally helpful in some NLP tasks, such as keyword extraction or building topic models.

---

### CONCEPT-QA-EVAL-11 · explanation · Scoring QA answers with exact match and F1
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 42*

**Student:** The gold answer is 'Charles Darwin'. Score the predictions 'Darwin' and 'the naturalist Charles Darwin' with exact match and token F1.

**Exact match:** both predictions differ from the gold string, so **EM = 0** for both.

**Token F1:** treat answers as bags of tokens.
- Precision = shared tokens / predicted tokens
- Recall = shared tokens / gold tokens
- $F1 = \frac{2PR}{P+R}$

**Prediction 1: "Darwin"**
- Shared: {darwin} → 1 token
- $P = 1/1 = 1.0$, $R = 1/2 = 0.5$
- $F1 = \frac{2 \times 1.0 \times 0.5}{1.5} \approx 0.67$

**Prediction 2: "the naturalist Charles Darwin"**
- Shared: {charles, darwin} → 2 tokens
- $P = 2/4 = 0.5$, $R = 2/2 = 1.0$
- $F1 \approx 0.67$

**With the usual normalisation** (lowercase, remove punctuation and articles such as *the*), prediction 2 becomes "naturalist charles darwin": $P = 2/3$, $R = 1$, $F1 = 0.8$.

**Interpretation:**
- EM gives no credit to either answer, although both identify the right person.
- F1 gives **partial credit**: prediction 1 is too short (missed a gold token), prediction 2 too long (extra tokens).
- The dataset's F1 is the **average** of these per-question scores. This is why free-text QA benchmarks like Natural Questions report F1 alongside EM.

---

### CONCEPT-QA-EVAL-12 · explanation · Why we can't easily tell when an LLM hallucinates
*Chapter 12_Question Answering, Information Retrieval and RAG (slides), p. 4, 6*

**Student:** Why is it hard to tell when an LLM-based QA system is hallucinating, and how does RAG help?

**Why it's hard:**
- **Fluency doesn't signal truth.** The model is trained to produce probable text, so a made-up answer is just as fluent and confident in tone as a correct one.
- **Poor calibration.** In a calibrated system, the confidence in an answer is highly correlated with the probability that it is correct, so wrong answers would come with low confidence. LLMs are **not well calibrated**: they can assign high probability to false statements.
- **No evidence.** A plainly prompted LLM can't point to where its answer came from, so the user has nothing to check.
- **The user often doesn't know the answer**, which is why they asked.

The scale can be large: in the legal domain, LLMs hallucinated 69-88% of the time in one study (Dahl et al., 2024).

**How RAG helps:**
- The answer is **grounded** in retrieved passages from a curated collection.
- The system can present the **passage or document** the answer came from, so users can **verify** it, or **spot** when the answer doesn't match the source.
- The prompt can instruct the model to answer **only from the texts**, and to say so when they don't contain the answer.

RAG doesn't eliminate hallucination (the model can still misread passages, or retrieval can fail), but it makes errors **checkable**.

---

### CONCEPT-CFG-EVAL-01 · explanation · CKY on a short sentence
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 45-48*

**Student:** Using the L1 grammar in CNF, fill the CKY table for 'I prefer a flight'. Is the sentence grammatical?

Positions: *0 I 1 prefer 2 a 3 flight 4*.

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

Note that [0,2] contains S ("I prefer" alone is a sentence), but CKY only accepts the whole input if S is in [0, n].

---

### CONCEPT-CFG-EVAL-02 · explanation · Converting a grammar fragment to CNF
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 39-42*

**Student:** Convert these rules to Chomsky Normal Form: NP -> Det Adj Noun, VP -> Verb 'up' NP, NP -> Pronoun (with Pronoun -> I | you).

**1. NP → Det Adj Noun** (right-hand side longer than 2)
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

**Check:** every rule is now either $A \rightarrow B\ C$ (two non-terminals) or $A \rightarrow w$ (one word). The language is unchanged: *the big dog*, *pick up the book* and *you* are still derivable, but the trees contain artificial nodes X1, X2 and UP, which would be removed when converting trees back to the original grammar.

---

### CONCEPT-CFG-EVAL-03 · explanation · Computing PARSEVAL scores
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 59-60*

**Student:** A reference parse has 8 labelled constituents. The parser's hypothesis has 7, of which 6 match a reference constituent exactly. Compute labelled precision, recall and F1.

A hypothesis constituent counts as **correct** if the reference has a constituent with the **same start, same end and same label**. Here 6 are correct.

$$\text{Labelled precision} = \frac{6}{7} \approx 0.857$$

$$\text{Labelled recall} = \frac{6}{8} = 0.75$$

$$F_1 = \frac{2 \times 0.857 \times 0.75}{0.857 + 0.75} = \frac{1.286}{1.607} = 0.80$$

(Equivalently, $F_1 = \frac{2 \times 6}{7 + 8} = \frac{12}{15} = 0.8$.)

**Interpretation:**
- One of the parser's constituents is **wrong** (precision < 1): e.g. a PP attached to the wrong phrase produces a span or label not in the reference.
- Two reference constituents are **missing** (recall < 1): the hypothesis tree is flatter or structured differently.

**Typical cause:** a single attachment error changes several constituents at once. If the PP *in my pyjamas* is attached inside the NP instead of the VP, the NP span becomes longer (wrong), and the reference's shorter NP is missing. PARSEVAL gives partial credit, so the rest of the tree still counts.

---

### CONCEPT-CFG-EVAL-04 · explanation · Checking agreement with features
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 25-28*

**Student:** With the rules S -> NP[NUM=?n] VP[NUM=?n] and NP[NUM=?n] -> Det[NUM=?n] N[NUM=?n], which of 'these dogs run', 'these dog runs' and 'the dog runs' are accepted?

Lexicon: *these* = Det[NUM=pl]; *the* = Det[NUM=?] (unspecified); *dog* = N[NUM=sg]; *dogs* = N[NUM=pl]; *runs* = V[NUM=sg]; *run* = V[NUM=pl]; and VP[NUM=?n] → V[NUM=?n].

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

**Point:** the same two rules handle all combinations. With plain category splitting, we would need separate SgNP/PlNP rules and two lexical entries for *the*.

---

### CONCEPT-CFG-EVAL-05 · explanation · Extracting rules from a treebank tree
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 32*

**Student:** Extract the grammar rules from the tree (S (NP (PRP She)) (VP (VBD booked) (NP (DT a) (NN flight)) (PP (IN to) (NNP Oran)))).

A treebank grammar is obtained by taking the **local rule** at each internal node: the node's label on the left, its children's labels on the right.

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

For CKY, the 3-child VP rule would need to be binarised: VP → X1 PP, X1 → VBD NP.

---

### CONCEPT-CFG-EVAL-06 · explanation · Identifying types of ambiguity
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 34-37*

**Student:** What kind of ambiguity is in each: 'Time flies like an arrow', 'She saw the man with the telescope', 'I bought fresh bread and milk'?

**1. "Time flies like an arrow": part-of-speech ambiguity** (which in turn creates different structures).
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

**How a parser handles these:** CKY represents all the readings in its table; a neural span-based parser (or a probabilistic one) **scores** them and picks the most plausible, using context and knowledge learned from treebanks.

---

### CONCEPT-CFG-EVAL-07 · explanation · Subcategorisation frames
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 17-19*

**Student:** Give the subcategorisation frames of 'sleep', 'put' and 'tell', and explain which strings a grammar without subcategorisation would wrongly accept.

**Frames (which arguments follow the verb):**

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

Modern grammars distinguish **hundreds** of such verb classes.

---

### CONCEPT-CFG-EVAL-08 · explanation · Choosing the best tree from span scores
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 57-58*

**Student:** A span-based parser gives the scores s(0,2,NP)=4, s(2,3,VP)=1, s(0,3,S)=3 for Tree A = {(0,2,NP),(2,3,VP),(0,3,S)} and s(0,1,NP)=2, s(1,3,VP)=1.5, s(0,3,S)=3 for Tree B = {(0,1,NP),(1,3,VP),(0,3,S)}. Ignoring word-level spans, which tree is chosen?

**Tree score:** the **sum** of the scores of its labelled spans:

$$s(T) = \sum_{(i,j,l)\in T} s(i,j,l)$$

**Tree A:** split after word 2.

$$s(A) = s(0,2,\text{NP}) + s(2,3,\text{VP}) + s(0,3,\text{S}) = 4 + 1 + 3 = 8$$

**Tree B:** split after word 1.

$$s(B) = s(0,1,\text{NP}) + s(1,3,\text{VP}) + s(0,3,\text{S}) = 2 + 1.5 + 3 = 6.5$$

**Chosen:** $\hat{T} = \operatorname{argmax}_T s(T) = $ **Tree A** (8 > 6.5).

**As the CKY recursion:** for span (0,3),

$$s_{best}(0,3) = \max_l s(0,3,l) + \max_k [s_{best}(0,k) + s_{best}(k,3)]$$

The label part is the same (S, 3) for both; the split part compares $k = 2$ ($4 + 1 = 5$) with $k = 1$ ($2 + 1.5 = 3.5$), so $k = 2$ wins.

**Interpretation:** for a sentence like *the flight left*, the classifier is very confident that *the flight* (0,2) is an NP, which makes the split after word 2 more attractive than treating *the* alone as an NP.

---

### CONCEPT-CFG-EVAL-09 · comparison · Hand-written grammars vs treebank grammars
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 9, 22-33*

**Student:** Compare hand-written grammars like L0 with grammars extracted from a treebank.

**Hand-written grammars** (L0, L1, feature grammars)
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

**Today:** neural parsers trained on treebanks go further and drop explicit rules entirely, learning span scores instead.

---

### CONCEPT-CFG-EVAL-10 · explanation · Why CKY runs in cubic time
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 38, 48*

**Student:** What is the time complexity of the CKY algorithm, and why is it so much better than enumerating parse trees?

**From the pseudocode:**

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

**Caveat:** *listing* all parses at the end can still be exponential; finding the **best** parse (neural or probabilistic CKY) stays $O(n^3)$.

---

### CONCEPT-CFG-EVAL-11 · comparison · CFGs for programming languages vs natural language
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 2, 5, 34-37*

**Student:** Context-free grammars are used for both programming languages and natural language. How do the two uses differ?

**Shared foundation:** both use CFGs (also called **Backus-Naur form** in computer science) with terminals, non-terminals, rules and a start symbol, and both produce parse trees.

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
| Invalid input | rejected | must still be handled |

---

### CONCEPT-CFG-EVAL-12 · explanation · Writing feature rules for subcategorisation
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 28-29*

**Student:** How does a feature grammar like NLTK's feat0 use IV and TV categories to reject 'Kim disappears the dog' and 'the girls likes'?

**Relevant rules:**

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

**Point:** separating **IV** and **TV** is category splitting for subcategorisation, while number and tense are handled with feature **variables**, so a few rules capture many constraints.

---

### CONCEPT-CFG-EVAL-13 · explanation · Deriving a sentence with L0
*Chapter 13_Context-Free Grammars and Constituency Parsing (slides), p. 9-13*

**Student:** Give a derivation and bracketed parse of 'I want a flight from Los Angeles' using the L0 grammar.

**Relevant L0 rules:** S → NP VP; NP → Pronoun | Proper-Noun | Det Nominal; Nominal → Noun; VP → Verb NP PP; PP → Preposition NP.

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

**Remark:** L0 has no rule NP → NP PP or Nominal → Nominal PP, so the PP can only attach to the **VP**, as an argument of *want*. Semantically, *from Los Angeles* describes the flight, so a better grammar (like L1, which has Nominal → Nominal PP) would also allow the NP attachment, and then the sentence would be ambiguous.

---

### CONCEPT-DEP-EVAL-01 · explanation · Tracing a parse of 'United canceled the flight'
*Chapter 14_Dependency Parsing (slides), p. 18-26*

**Student:** Trace the transition-based parse of 'United canceled the flight', whose gold tree is root -> canceled, canceled -> United, canceled -> flight, flight -> the.

| Step | Stack | Buffer | Action | Arc added |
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

**Count:** 4 words, 4 SHIFTs + 4 arcs = **8 transitions** = $2n$.

---

### CONCEPT-DEP-EVAL-02 · explanation · Generating oracle training instances
*Chapter 14_Dependency Parsing (slides), p. 27-28*

**Student:** Using the training oracle rules, list the (configuration, transition) training instances for 'I booked a flight' with gold arcs root -> booked, booked -> I, booked -> flight, flight -> a.

**Oracle rules:** LEFTARC if correct; else RIGHTARC if correct **and** $s_1$ has all its dependents; else SHIFT.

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

**Note row 4:** this is the key case where the "all dependents assigned" condition prevents a premature RIGHTARC.

---

### CONCEPT-DEP-EVAL-03 · explanation · Checking projectivity
*Chapter 14_Dependency Parsing (slides), p. 14*

**Student:** In 'JetBlue canceled our flight this morning which was already late', with arcs canceled -> JetBlue, canceled -> flight, flight -> our, canceled -> morning, morning -> this, flight -> late, is the tree projective?

**Definition:** an arc is **projective** if its head has a path to **every word between** the head and the dependent. A tree is projective if all its arcs are, equivalently if it can be drawn with **no crossing arcs**.

**Word positions:** 1 JetBlue, 2 canceled, 3 our, 4 flight, 5 this, 6 morning, 7 which, 8 was, 9 already, 10 late.

**Check the arc flight (4) → late (10):**
- Words in between: *this* (5), *morning* (6), *which*, *was*, *already*.
- *this* and *morning* hang from *canceled* (canceled → morning → this), **not** from *flight*.
- There is no path from *flight* to *this* or *morning*, so the arc is **non-projective**.

**Crossing test:** the arc canceled (2) → morning (6) spans positions 2-6, and the arc flight (4) → late (10) spans 4-10. One starts inside the other's span and ends outside it: drawn above the sentence, **they cross**.

**Conclusion:** the tree is **non-projective**.

**Consequences:**
- A basic transition-based parser (LEFTARC/RIGHTARC/SHIFT) **cannot produce** this tree: it would have to attach *late* to something else, e.g. *morning* or *canceled*.
- The structure is linguistically valid: the relative clause *which was already late* describes the flight but was placed after the time expression. Such cases are more frequent in languages with freer word order.

---

### CONCEPT-DEP-EVAL-04 · explanation · Labelling dependencies in a ditransitive sentence
*Chapter 14_Dependency Parsing (slides), p. 7-8*

**Student:** Give the labelled dependency analysis of 'We booked her the first flight to Miami'.

**Arcs (head → dependent, label):**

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
- 8 words, 8 arcs, one root, and no crossing arcs: a valid, **projective** tree.

---

### CONCEPT-DEP-EVAL-05 · explanation · Validating a dependency graph
*Chapter 14_Dependency Parsing (slides), p. 13*

**Student:** Is the arc set {root -> reads, reads -> She, reads -> books, books -> She} a valid dependency tree for 'She reads books'? What about {root -> reads, reads -> books, books -> She, She -> books}?

**The three constraints:**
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

**Note:** a transition-based parser can never produce sets 1 or 2: each arc transition removes the dependent from the stack, so a word can't receive a second head, and cycles can't form.

---

### CONCEPT-DEP-EVAL-06 · explanation · Feature extraction for a new configuration
*Chapter 14_Dependency Parsing (slides), p. 30-32*

**Student:** For the configuration stack [root, prefer, the], buffer [morning, flight], with tags prefer/VBP, the/DT, morning/NN, list the instantiated template features. What is the correct transition?

**Templates:** $\langle s_1.w\rangle$, $\langle s_2.w\rangle$, $\langle s_1.t\rangle$, $\langle s_2.t\rangle$, $\langle b_1.w\rangle$, $\langle b_1.t\rangle$, $\langle s_1.wt\rangle$, plus the combination $\langle s_1.t \circ s_2.t\rangle$.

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

Over the whole treebank, the classifier (e.g. logistic regression) learns a weight for each such feature-operator pair.

---

### CONCEPT-DEP-EVAL-07 · explanation · Converting a constituency tree to dependencies
*Chapter 14_Dependency Parsing (slides), p. 15*

**Student:** Convert (S (NP (DT The) (NN flight)) (VP (VBD left) (PP (IN at) (NN noon)))) into a dependency tree, using head rules.

**Head rules** say which child of each phrase is its **head**:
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

5 words, 5 arcs, a valid projective tree. This deterministic procedure is how some early dependency treebanks were created from constituency treebanks such as the Penn Treebank.

---

### CONCEPT-DEP-EVAL-08 · explanation · Counting transitions
*Chapter 14_Dependency Parsing (slides), p. 18-20*

**Student:** Why does the arc-standard transition-based parser always use exactly 2n transitions for a sentence of n words?

**SHIFTs:** every word starts in the buffer and must reach the stack before it can be linked. SHIFT is the **only** way to move a word to the stack, and nothing ever returns to the buffer. So each word is shifted **exactly once**: $n$ SHIFTs.

**Arc transitions:** each LEFTARC or RIGHTARC
- gives **one** word its head, and
- **removes that word** from the stack.

At the end, all $n$ words must be gone (only ROOT remains), and a word only leaves the stack through an arc transition. So there are **exactly $n$ arc transitions**, one per word, matching the fact that every word has exactly one head (including the main word's arc from ROOT).

**Total:** $n + n = 2n$ transitions.

**Check on the slides' example:** *Book me the morning flight*, $n = 5$: 5 SHIFTs (steps 0, 1, 3, 4, 5) and 5 arcs (book → me, flight → morning, flight → the, book → flight, root → book) = **10 transitions**.

**Consequences:**
- Parsing is **linear time** in sentence length: one classifier call per transition, $2n$ calls.
- The training oracle produces exactly $2n$ training instances per sentence.
- Compare with CKY's $O(n^3)$: for a 40-word sentence, 80 classifier decisions versus tens of thousands of cell-split combinations.

---

### CONCEPT-DEP-EVAL-09 · explanation · Legal transitions in given configurations
*Chapter 14_Dependency Parsing (slides), p. 18*

**Student:** Which transitions are legal in these configurations: (a) stack [root], buffer [Book, me]; (b) stack [root, book], buffer []; (c) stack [root, the, flight], buffer [left]?

**Preconditions:**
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

**Point:** preconditions only rule out **impossible** structures (arcs into ROOT, linking a single item). Choosing between legal transitions is the classifier's job.

---

### CONCEPT-DEP-EVAL-10 · explanation · From a dependency parse to a predicate
*Chapter 14_Dependency Parsing (slides), p. 9-11*

**Student:** From the dependency parse of 'The airline canceled two flights to Algiers yesterday', extract the predicate-argument structure.

**Dependency parse (main arcs):**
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

**Why dependencies make this easy:** the arguments are just the **subtrees under labelled arcs** of the verb. In a constituency tree, we would have to identify the subject as "the NP under S" and the object as "the NP inside VP", then work out which PPs belong to which NP. This is why dependency relations are described as a good proxy for semantic relationships.

---

### CONCEPT-DEP-EVAL-11 · comparison · Greedy parsing vs exploring alternatives
*Chapter 14_Dependency Parsing (slides), p. 19-20*

**Student:** Transition-based parsing is greedy. What are the advantages and risks of this compared with a parser that explores alternatives?

**Greedy transition-based parsing**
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

**In practice:** with a strong neural oracle that sees the whole sentence, greedy parsers make few early mistakes, so their speed advantage often wins.

---

### CONCEPT-DEP-EVAL-12 · explanation · Identifying UD relations
*Chapter 14_Dependency Parsing (slides), p. 7-8*

**Student:** Which Universal Dependencies relations appear in 'United, a unit of UAL, matched the fares'?

**Arcs (head → dependent, label):**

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
- Punctuation (the commas) would also be attached in a full UD analysis, usually to the head of the appositive (the *punct* relation).

---

### CONCEPT-DEP-EVAL-13 · comparison · Dependency structures and free word order
*Chapter 14_Dependency Parsing (slides), p. 2*

**Student:** Why do dependency grammars handle free word order better than constituency grammars?

**The issue:** in languages with relatively **free word order**, the **same grammatical relation** can be expressed with constituents in **many different orders**. Arabic, for example, allows both **VSO** and **SVO**:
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

Morphology (case markings) then signals the functions that word order doesn't.

---

### CONCEPT-DEP-EVAL-14 · explanation · Designing a neural oracle
*Chapter 14_Dependency Parsing (slides), p. 33*

**Student:** Describe the inputs, layers and output of a neural oracle for a transition-based parser that uses a BERT encoder with 768-dimensional outputs.

**1. Encode the sentence (once).**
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

**At parse time:** mask illegal transitions (preconditions), take the argmax, apply it, and repeat $2n$ times.

---

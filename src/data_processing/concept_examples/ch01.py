"""Chapter 1 (Introduction) concept examples. Eval concepts are absent from train."""

CHAPTER = 1
PREFIX = "CONCEPT-INTRO"
SOURCE = "Chapter 01_Introduction TALN (slides)"

TRAIN = [
("e", "Goal of NLP", "intro/goal", "4, 18",
 "What is the actual goal of NLP as a field? It seems to cover very different things.",
 r"""The goal of NLP is to **get computers to perform useful tasks involving human language**. The slides group these tasks into three purposes:

- **Enabling human-machine communication:** conversational agents such as Siri or Alexa, which must analyse spoken input (speech recognition + language understanding) and produce output (language generation + speech synthesis).
- **Improving human-human communication:** machine translation and speech-to-speech translation.
- **Useful processing of text or speech:** question answering, information extraction, summarisation, spell and grammar checking, sentiment analysis.

The tasks look different, but they all need the same underlying ingredients: **knowledge of the language** (sounds, words, structure, meaning, use) and **models and algorithms** that represent and use that knowledge.

NLP therefore sits at the crossroads of linguistics, computer science, mathematics and statistics. Its aim is to make the use of technology feel natural: you ask in your own language, and the system understands and answers."""),

("e", "What makes an application an NLP application", "intro/wc-example", "35-36",
 "Is the Unix `wc` command an NLP application? How do we decide what counts as NLP?",
 r"""**Criterion:** an application is an NLP application if it **requires knowledge of the structure of the human language** it processes. Being software that touches text is not enough.

Apply it to `wc`, which can count lines, bytes and words:

- **Counting lines and bytes: not NLP.** Lines and bytes are programming artefacts, not linguistic units. No knowledge of the language is needed.
- **Counting words: yes, NLP (a very simple one).** To count words you must know *what a word is* in that language. That is linguistic knowledge. A `wc` built for English, which splits on spaces, fails on Chinese, where words are not separated by spaces.

So the same program can be NLP for one function and not for another.

This is still a very simplistic case. A conversational agent like HAL from *2001: A Space Odyssey* needs much deeper and richer knowledge of the language: sounds, meanings, sentence structure and dialogue conventions."""),

("e", "Classes of NLP applications", "intro/app-classes", "37",
 "The slides split NLP applications into small, medium and big. What's the difference between these classes?",
 r"""The classes reflect **how much, and how varied, the linguistic knowledge** an application needs.

| Class | Examples | What it needs |
|---|---|---|
| **Small** | spelling correction, segmentation | local knowledge: what words look like and where they start and end |
| **Medium** | word sense disambiguation, named entity recognition, information retrieval | word meanings in context, recognising names and types, matching queries to documents |
| **Big** | question answering, conversational agents, machine translation | almost every level at once: words, syntax, meaning, discourse, world knowledge, and for dialogue, conversational conventions |

Big applications are hard because errors and ambiguities at every level combine. A translation system that picks the wrong sense of one word, or the wrong attachment of one phrase, produces a wrong sentence even if everything else is right.

That is why the course builds up from small tools (regular expressions, tokenisation, edit distance) to large systems (transformers, LLMs, question answering)."""),

("e", "Types of knowledge of language", "intro/knowledge-levels", "40",
 "What are the different types of linguistic knowledge an NLP system might need?",
 r"""The slides list six levels:

1. **Phonetics and phonology:** linguistic sounds, how words are pronounced and how sounds combine. Needed for speech recognition and synthesis.
2. **Morphology:** the meaningful components of words. *Unhappiness* = *un-* + *happy* + *-ness*.
3. **Syntax:** the structural relationships between words, i.e. how they group into phrases and sentences.
4. **Semantics** (lexical and compositional): meaning. Lexical semantics is the meaning of individual words; compositional semantics is how word meanings combine into the meaning of a sentence.
5. **Pragmatics:** how meaning relates to the speaker's goals and intentions. "Can you open the door?" is a request, not a question about ability.
6. **Discourse:** units larger than one utterance. In "How many states were in the US *that year*?", resolving *that year* needs earlier sentences (coreference resolution).

Each level comes with processes that use it, and interfaces let the levels communicate. That gives the classic **pipeline architecture**."""),

("c", "Semantics vs pragmatics", "intro/semantics-vs-pragmatics", "40",
 "I'm confused between semantics and pragmatics. Aren't both just about meaning?",
 r"""Both concern meaning, but at different levels.

| | Semantics | Pragmatics |
|---|---|---|
| Question it answers | What do the words and sentence literally mean? | What does the *speaker* mean by saying it here? |
| Depends on | words and how they combine | the speaker's goals and intentions, and the situation |
| Example: "Can you pass the salt?" | a question about your ability to pass the salt | a polite **request** to pass it |

**Semantics** has two parts. *Lexical* semantics is word meaning (e.g. the senses of *bank*). *Compositional* semantics builds the sentence meaning from word meanings and structure.

**Pragmatics** relates that meaning to intentions. HAL's "I'm sorry Dave, I'm afraid I can't do that" is literally an apology plus a statement of inability. Pragmatically, it is a polite **refusal**.

A system with only semantics would answer "Yes, I can" to the salt question and do nothing. Correct literal meaning, wrong behaviour."""),

("e", "Discourse and coreference", "intro/discourse", "40",
 "What is discourse knowledge and why does an example like 'that year' need it?",
 r"""**Discourse** knowledge concerns linguistic units **larger than a single utterance**: how sentences in a text or dialogue connect to each other.

The slide's example: *"How many states were in the US that year?"*

Looking only at this sentence, *that year* cannot be interpreted. It refers back to a year mentioned earlier in the conversation, e.g. after a question about when Alaska joined the union. Linking an expression to what it refers to elsewhere in the text is **coreference resolution**. Pronouns work the same way: in "Dave asked HAL to open the doors, but *it* refused", *it* must be linked to *HAL*.

Why it matters:

- **Question answering and dialogue:** follow-up questions are full of references to earlier turns.
- **Summarisation and information extraction:** facts about one entity are spread over many sentences under different names.

Without discourse knowledge, each sentence is processed in isolation, and anything that depends on context is lost."""),

("e", "Ambiguity: 'I made her duck'", "intro/made-her-duck", "42-43",
 "Why is 'I made her duck' such a famous example in NLP?",
 r"""Because one short, ordinary sentence has **at least five meanings**, each caused by ambiguity at a different level:

1. I cooked waterfowl **for** her.
2. I cooked waterfowl **belonging to** her.
3. I created the (wooden or ceramic) duck that she owns.
4. I caused her to quickly lower her head or body.
5. I waved my magic wand and turned her into a waterfowl.

The sources of ambiguity:

- **Part of speech:** *duck* is a noun (the bird) or a verb (to lower the head). *her* is possessive ("her duck") or a dative pronoun ("for her").
- **Word sense:** *make* can mean *cook*, *create*, *cause* or *transform into*.
- **Syntax:** *make* can take one object ([her duck]), two objects ([her] [into a duck]), or an object plus a verb ([her] [duck]).

A human picks the right reading from context without noticing. A system must decide **explicitly**, and the readings multiply across levels. That is why ambiguity is called a fundamental problem of computational linguistics."""),

("c", "Lexical category ambiguity vs lexical semantic ambiguity", "intro/pos-vs-sense-ambiguity", "44",
 "What's the difference between lexical category ambiguity and lexical semantic ambiguity?",
 r"""Both are ambiguities of a single word, but of different kinds.

**Lexical category ambiguity (part-of-speech ambiguity):** the word can belong to different **grammatical categories**.

- *duck*: noun (a waterfowl) or verb (to lower your head quickly).
- *her*: possessive ("the duck **of** her") or dative ("**for** her").

Resolving it is the job of **part-of-speech tagging**.

**Lexical semantic ambiguity (word sense ambiguity):** the word has **one category but several meanings**.

- *make* is a verb in every reading of "I made her duck", but it can mean *cook*, *create*, *cause* or *transform*.

Resolving it is the job of **word sense disambiguation**.

**Why the difference matters:** they are resolved with different knowledge. Category ambiguity is often settled by the neighbouring words (after *I made her*, both a noun and a verb are possible, so here even that fails). Sense ambiguity usually needs meaning and context, such as whether the surrounding text is about a kitchen or a magician."""),

("e", "Syntactic ambiguity of 'make'", "intro/make-subcategorisation", "45",
 "How does grammar create ambiguity in 'I made her duck'? What do transitive and ditransitive mean here?",
 r"""Verbs differ in which complements they accept (their **subcategorisation**). *Make* allows several patterns, and each gives a different structure, so a different meaning:

- **Transitive:** the verb takes one noun phrase as direct object.
  - I made [her duck]. One object: the duck that belongs to her (cooked or created).
- **Ditransitive:** the verb takes two noun phrases.
  - I made [her] [(into) a duck]. She becomes a duck. Or, with *make* = *cook for*: I made [her] [a duck].
- **Action-transitive:** the verb takes a direct object plus another verb.
  - I made [her] [duck]. I caused her to perform the action of ducking.

The words are identical in every case. What changes is how they are **grouped**: whether *her duck* is one phrase or two separate pieces.

This is why parsing (Chapters 13 and 14) is needed: the parser must choose a structure, and each structure gives a different meaning."""),

("e", "Phonetic ambiguity in speech", "intro/phonetic-ambiguity", "46",
 "How does speech make ambiguity even worse than text?",
 r"""In speech there are no spaces or spelling. The system hears a stream of sounds and must decide **where words start and end and which words they are**. The same sounds as "I made her duck" can be segmented as:

- *I mate or duck*
- *I'm eight or duck*
- *Eye maid; her duck*
- *Aye mate, her duck*
- *I mate her duck*

plus strings that are not grammatical English, such as *I'm ate or duck* (marked with \* on the slide).

So before any of the part-of-speech, word-sense and syntactic ambiguities of the written sentence, a speech system faces **word segmentation and homophone ambiguity** (*I / eye / aye*, *made / maid*, *her / or*).

This is where **language models** come in (Chapter 3). The acoustic model proposes candidate word sequences, and the language model prefers the ones that are likely as language. The ungrammatical candidates get very low probability."""),

("e", "Pipeline architecture and its problem", "intro/pipeline", "41, 47-48",
 "What's the pipeline architecture in NLP, and why do the slides say reality is 'more like' something else?",
 r"""**The pipeline idea:** each type of linguistic knowledge has its own processing stage, and stages pass their output forward through defined interfaces:

speech → phonology → morphology → syntax → semantics → pragmatics and discourse

It is clean and modular: each stage can be built and tested on its own.

**The problem:** ambiguity at one level often **cannot be resolved with that level's knowledge alone**. To choose whether *duck* is a noun or a verb, the syntax stage may need meaning (is the context cooking or magic?), and even discourse (what happened before?).

In a strict pipeline, an early stage must commit to a choice before later knowledge is available. If it chooses wrong, every later stage inherits the error.

So in reality the levels are **interconnected**: information flows backwards and sideways, not just forwards. That is the "it is actually more like..." diagram. Hence the different strategies for handling ambiguity discussed next: interaction between levels, delaying decisions, probabilities, or learning."""),

("c", "Interacting levels vs pipelined ambiguity handling", "intro/interaction-vs-pipeline", "49",
 "Compare handling ambiguity with strongly linked levels versus a pipeline that ignores it.",
 r"""**Approach 1: strongly linked levels.** The processing levels interact. Knowledge from other levels helps choose between ambiguous options as soon as they appear.

- **Pro:** decisions use all available information. Meaning can help syntax decide whether *duck* is a verb.
- **Con:** complex to design. Every level depends on every other, so the system is hard to build, debug and extend.

**Approach 2: pipeline that ignores ambiguity.** Each level does its own analysis without resolving ambiguity, and **hopes later levels eliminate the wrong structures**.

- **Pro:** simple and modular.
- **Con:** ambiguity can **explode**. If each level keeps every option, the number of combinations multiplies, and later levels may still lack the knowledge to filter them.

**In between:** the probabilistic approach (Approach 3) keeps a pipeline but at each level passes on the **n most plausible** analyses instead of one or all of them. That is a practical compromise between committing too early and keeping everything."""),

("c", "Probabilistic vs machine-learning approaches to ambiguity", "intro/probabilistic-vs-ml", "50",
 "The slides list probabilistic approaches and machine learning as separate ways to handle ambiguity. How are they different?",
 r"""**Approach 3: probabilistic.** Assign probabilities to the competing analyses and **choose the most plausible**. Or, to avoid committing too early, pass the **n best** choices to the next level.

- The focus is on **decision-making under uncertainty**: rank analyses by likelihood.
- Example: in speech recognition, pick "I saw a van" over "eyes awe of an" because a language model gives it a much higher probability.

**Approach 4: machine learning.** **Train models on large corpora** so that the system learns from examples how to resolve ambiguity, instead of being given rules.

- The focus is on **where the knowledge comes from**: data rather than hand-written rules.
- Example: a tagger trained on annotated text learns when *duck* is a verb.

**They often go together:** most learned models are probabilistic (Naive Bayes, logistic regression and neural LMs all output probabilities), and the probabilities are estimated from data. The slides separate them because one is about *how to choose* and the other about *how to acquire the knowledge*.

**Approach 5** is to do nothing, if the ambiguity has no effect on the task."""),

("c", "Models vs algorithms", "intro/models-vs-algorithms", "51-53",
 "In NLP, what's the difference between a model and an algorithm?",
 r"""**Model:** a **formalism used to capture a type of linguistic knowledge**. It is a representation of what we know. Examples from the slides:

- state machines (finite-state automata and transducers, weighted or not)
- production rules (regular grammars, context-free grammars, feature-augmented grammars)
- logical formalisms (first-order logic and others)
- probabilistic models (e.g. language models)
- vector-space models (TF-IDF, bag of words, word embeddings)

**Algorithm:** a procedure that **manipulates** those representations to solve a problem. Examples:

- search: DFS, BFS, A\*, dynamic programming (e.g. CKY parsing, Viterbi, edit distance)
- machine learning: classifiers (decision trees, SVMs, logistic regression), sequence models (HMMs, MEMMs), sequence-to-sequence models and transformers

**Example of the pair:** a **context-free grammar** is a model of English syntax, and **CKY** is an algorithm that uses it to parse a sentence. An **N-gram language model** is a model, and **maximum likelihood estimation** is the algorithm that fits it to a corpus.

The same model can be used by several algorithms, and choosing the right model is the first design decision."""),

("e", "Types of models in NLP", "intro/model-types", "52",
 "Can you go through the different kinds of models used in NLP and what each is good for?",
 r"""The slides list five families. Use whichever fits the purpose:

- **State machines** (FSA, FST, weighted variants): good for patterns and sequences with limited memory, such as morphology, tokenisation rules and regular expressions (Chapter 2).
- **Production rules** (regular grammars, CFGs, feature-augmented grammars): describe hierarchical structure such as phrases inside phrases. Used for syntax and parsing (Chapter 13).
- **Logical formalisms** (first-order logic and others): represent meaning precisely and support inference, e.g. deriving an answer that no single sentence states directly.
- **Probabilistic models:** handle uncertainty and ambiguity by assigning probabilities, e.g. N-gram language models (Chapter 3) and Naive Bayes (Chapter 4).
- **Vector-space models** (TF-IDF, bag of words, embeddings): represent words and documents as vectors, so similarity becomes geometry (Chapter 6). This family underlies modern neural NLP.

The course moves roughly from the symbolic families (rules, grammars) to the statistical and neural ones. Modern LLMs are probabilistic models built on vector representations."""),

("e", "Why NLP matters: data and multilingualism", "intro/why-nlp", "7, 15, 18",
 "Why do the slides say NLP is a key solution to the size of the datasphere and to multilingualism?",
 r"""**The data problem.** A huge amount of human knowledge is now electronic, and most of it is unstructured natural-language text: web pages, journals, Wikipedia, social media. The slides cite global data creation of about 180 zettabytes ($10^{21}$ bytes) projected for 2025. No human can read even a tiny fraction, so tools are needed that understand text automatically: search, question answering, summarisation, information extraction.

**The language problem.** Internet growth now comes largely from emerging markets (China, Russia, India, Brazil, Mexico...). The digital universe is **multilingual**: Chinese, Russian, Hindi, Portuguese, Spanish and so on, not just English. Users expect to read and ask in their own language.

**Why NLP answers both:** it aims to build tools that **understand and generate** natural language, so that people can:

- ask semantically rich questions and get answers from the web,
- get help through conversation (virtual assistants),
- read automatic summaries,
- read documents translated from other languages."""),

("c", "Hand-written rules vs trained models", "intro/rules-vs-trained", "33",
 "NLP apps can be built from expert rules or from trained models. How do these two approaches compare?",
 r"""All NLP applications exploit the structure of human language, sometimes in sophisticated ways and sometimes trivially. The knowledge can come from two sources.

**Expert-written rules**
- Linguists or engineers write the knowledge down: regular expressions, grammars, dictionaries, if-then rules.
- **Pros:** transparent and controllable; no training data needed; precise for narrow, well-understood patterns (e.g. a regex for dates).
- **Cons:** expensive to write; brittle when facing unexpected input; hard to cover the variety and ambiguity of real language.

**Trained models** (the more recent approach)
- The knowledge is learned from large corpora: Naive Bayes, logistic regression, neural networks, transformers.
- **Pros:** scale to real language variety; handle ambiguity with probabilities; improve with more data.
- **Cons:** need (often labelled) data; harder to interpret; can learn biases from the data.

In practice they are combined: rules for tokenisation and normalisation, learned models for classification and generation. This course covers both, from regex in Chapter 2 to LLMs in Chapter 10."""),

("e", "Text analytics", "intro/text-analytics", "31-32",
 "What is text analytics and what is it used for?",
 r"""**Text analytics** means deriving meaningful insights from unstructured text. It combines NLP, statistical analysis and machine learning to turn text into a **structured form** that can be analysed for patterns, trends and sentiments.

**Typical sources:** user-generated content such as weblogs, microblogs, forums, message boards and social media.

**Typical uses:**
- **Sentiment analysis:** are customers happy or unhappy with a product?
- **Product marketing:** what features do people mention and want?
- **Monitoring political opinions.**
- **Social media analytics.**
- **Tracking topics:** what is "hot" or being discussed right now.

**Why organisations use it:** to understand their customers better, find areas for improvement and make decisions based on real data, which ultimately improves customer satisfaction and loyalty.

Sentiment analysis is studied in detail in Chapter 4 (Naive Bayes) and Chapter 5 (logistic regression) as a text classification problem."""),

("e", "Web question answering", "intro/web-qa", "5, 29",
 "What kinds of questions does web question answering have to handle, and why are some much harder?",
 r"""The slides distinguish three kinds of question:

- **Definition questions:** "What is a tokenizer?" The answer is usually a sentence that already exists somewhere.
- **Factoid questions:** "What's the population of Timimoun?" The answer is a short fact (a number, a name, a date) that can be found in a text.
- **Complex questions** (how, why): "How did the Algerian people carry out the revolution?" These are much harder because the system may have to:
  - find information **embedded in other text** on a page, not stated as a direct answer,
  - **do inference**: draw conclusions from known facts,
  - **synthesise and summarise** information from multiple sources or pages.

Factoid QA is mostly retrieval plus extraction. Complex QA needs understanding, reasoning and generation, which is why modern systems use LLMs, often with retrieval (RAG, Chapter 12)."""),
]

EVAL = [
("e", "Evolution of machine translation", "intro/mt-evolution", "21-28",
 "The slides compare translations from 2005, 2017 and 2024 of the same text. What do they show about machine translation?",
 r"""They show **impressive progress over two decades**, using the same English browser error message translated into French and Arabic.

**2005 (SYSTRAN and other rule-based systems):** the output is close to word-for-word and often wrong:
- wrong word senses: "click" became *cliquetez*, "Refresh button" *bouton de régénération*, "connection settings" *arrangements de raccordement*,
- clumsy or ungrammatical structure, especially in Arabic, where *click* became *طقطقة* (the sound of clicking).

**2017 (Google Translate, neural MT):** fluent and mostly correct: *Cliquez sur le bouton Actualiser*, *paramètres de connexion*, and much more natural Arabic.

**2024:** further polish: better word choices (*réessayez*, *saisi*) and correct handling of quoted interface names and acronyms such as (LAN) and (ISP).

**The lesson:** the gains come from moving away from hand-crafted rules and word-by-word substitution towards models **trained on large parallel corpora**: statistical, then neural, then transformer-based MT. These models choose word senses and structure from context, the very ambiguity problem the chapter describes."""),

("e", "Ambiguity: pronoun reference", "intro/cows-milk", "42",
 "Why is 'If the baby does not thrive on cow's milk, boil it!' an example of ambiguity?",
 r"""Because of the pronoun **it**. Grammatically it can refer to either singular noun before it:

- **the cow's milk:** the intended reading, i.e. boil the milk so the baby digests it better,
- **the baby:** the absurd and horrifying reading, which is grammatically just as valid.

Humans don't even notice the second reading, because **world knowledge** and common sense rule it out instantly: you boil milk, you don't boil babies. Nothing in the syntax prevents it.

For an NLP system this is a **reference (coreference) ambiguity**, a discourse-level problem. Resolving it needs more than grammar:

- **semantics:** *boil* expects something like a liquid or food as its object,
- **world knowledge:** what is plausible in a real situation.

The example shows why language understanding cannot be reduced to word-level or syntactic processing: many ambiguities are resolved only with knowledge outside the sentence."""),

("c", "Language analysis vs language generation", "intro/analysis-vs-generation", "4",
 "A conversational agent has to both analyse and generate language. How do these two sides differ?",
 r"""A conversational agent like Siri, Alexa or HAL runs two opposite processes.

**Analysis (input side):** from sound to meaning.
- **Automatic speech recognition (ASR):** audio to words.
- **Natural language understanding (NLU):** words to meaning and intent. What is the user asking for?
- **Main difficulty: ambiguity.** Many inputs can map to many meanings, and the system must pick the intended one.

**Generation (output side):** from meaning to sound.
- **Natural language generation (NLG):** decide what to say and phrase it as fluent, appropriate text.
- **Speech synthesis (TTS):** text to audio.
- **Main difficulty: choice.** There are many ways to express one meaning, and the system must pick a fluent, polite and contextually appropriate one (e.g. "I'm afraid I can't do that" rather than "No").

Both sides need the same linguistic knowledge (vocabulary, grammar, pragmatics), used in opposite directions. Modern LLM-based agents merge NLU and NLG into a single model, but speech recognition and synthesis are usually still separate components."""),

("e", "NLP as an interdisciplinary field", "intro/interdisciplinary", "18, 34",
 "Why is NLP described as being at the crossroads of linguistics, computer science, mathematics and statistics?",
 r"""Because building a working NLP system draws on all four:

- **Linguistics:** what is there to model? Sounds, morphology, syntax, semantics, pragmatics, discourse. Linguistics tells us what a word is, how sentences are structured and where ambiguity comes from.
- **Computer science:** how to compute it efficiently. Finite-state machines, grammars and parsing, search and dynamic programming (edit distance, CKY, Viterbi), data structures for huge vocabularies and corpora.
- **Mathematics:** the formal tools. Probability (the chain rule, Bayes' rule), linear algebra (vectors, matrices, embeddings, attention), calculus and optimisation (gradient descent).
- **Statistics and data science:** learning from data and evaluating. Estimating probabilities from corpora, smoothing, hypothesis testing, measuring whether a system is really better.

The slide adapted from Schwartz shows the same mix from the application side: machine translation, sentiment analysis, speech recognition and question answering are built with logistic regression, probabilistic modelling, recurrent networks, transformers, dynamic programming and hypothesis testing."""),

("e", "What a conversational agent needs", "intro/hal-requirements", "38-39",
 "Take HAL's reply 'I'm sorry Dave, I'm afraid I can't do that.' What does a system need to know to produce an exchange like this?",
 r"""Big applications like conversational agents need a large amount and wide variety of knowledge. For Dave's "Open the pod bay doors, HAL" and HAL's reply, the system needs:

- **Speech analysis and generation:** recognise Dave's spoken words and speak the answer.
- **Word meanings:** *open*, *pod bay*, *doors*, including the right sense of each.
- **How words combine and what the combinations mean:** "open the pod bay doors" is an imperative, and the doors are the object of *open*.
- **Dialogue conventions,** which is pragmatics:
  - it is always polite to respond, whatever the purpose,
  - it is polite to appear cooperative even when refusing: "I'm sorry", "I'm afraid", instead of a bare "No".

So HAL's line is not just a correct sentence. It is a **socially appropriate refusal**, which requires knowing the user's intent (a command), its own goals (refuse), and how to phrase a refusal politely. This is why such applications are in the "big" class: they need every level of linguistic knowledge at once."""),
]

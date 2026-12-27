id: team-malak-ext-003
slot: MAL-E03
record_type: extension
task_type: grounded_answer
chapter: 1
lo_ids: ["1.4"]
topic: Models and algorithms (state machines, rules, probabilistic models, search, ML)
structure: two numbered passages, then an answer that cites them and says what they leave open
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: a probabilistic model can rank candidates by plausibility, and a search method such as dynamic programming is one possible way to explore them; the passages define no distance between spellings
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch01", "pdf_pages": [50, 51, 52, 53]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: Partial-answer case: the passages do not say how closeness between words is measured, and the answer says so (1 of the 2 partial rows required among the 8 rows from course material).

=== user ===
### Course material (numbered):
[1] In NLP, a model is a formalism that captures one kind of linguistic knowledge. Several families are used, chosen by purpose: state machines (including weighted ones and transducers), production rules such as regular and context-free grammars, logical formalisms such as first-order logic, probabilistic models, and vector-space models such as bag-of-words, TF-IDF and word embeddings. Probabilistic approaches choose the most plausible analysis, or pass the n best ones on to the next step.
[2] Algorithms are run on these representations to solve a problem. Two broad groups are named: algorithms that search a space of possibilities (depth-first and breadth-first search, A*, dynamic programming) and machine-learning algorithms, from classifiers such as decision trees, SVMs and logistic regression to sequence models and transformers.

### Student question:
I want to build a spell checker that suggests the closest correct word when someone types "graffe". Using only these passages: which kind of model and which kind of algorithm could I combine, and how exactly do I measure which dictionary word is closest?

=== assistant ===
The passages answer the first part of your question, but not the second.

**Model.** First, "closest" and "most likely meant" are not the same thing: a typo can be closest in spelling to one word while the user meant another. The passages speak to the second. Among the families in [1], probabilistic models are the ones described as choosing the most plausible case, and they can keep the n best candidates, which suits a list of suggestions [1].

**Algorithm.** One possible application, which the passages do not describe themselves: treat suggestion as a search, where you generate candidate words from *graffe* and explore them. [2] lists search methods in general, among them dynamic programming, but it does not mention spell checking or say which edits to try. In that design, the search produces candidates and the probabilistic model ranks them.

**Measuring closeness.** Here the passages stop. They define no edit operations and no distance between two spellings, so they cannot say how closeness is computed [2]. To answer this part, you need course material beyond these two passages.

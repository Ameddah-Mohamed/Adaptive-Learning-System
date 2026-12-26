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
answer_key.value: a probabilistic model to rank candidates and a search algorithm such as dynamic programming; the passages do not say how closeness between words is measured
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch01", "pdf_pages": [50, 51, 52, 53]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages and reran the examples.
verification.notes: Partial-answer case: the passages do not say how closeness between words is measured, and the answer says so (1 of the 2 partial rows required among the 8 rows from course material).

=== user ===
### Course material (numbered):
[1] In NLP, a model is a formalism that captures one kind of linguistic knowledge. Several families are used, chosen by purpose: state machines (including weighted ones and transducers), production rules such as regular and context-free grammars, logical formalisms such as first-order logic, probabilistic models, and vector-space models such as bag-of-words, TF-IDF and word embeddings. Probabilistic approaches choose the most plausible analysis, or pass the n best ones on to the next step.
[2] Algorithms are run on these representations to solve a problem. Two broad groups are named: algorithms that search a space of possibilities (depth-first and breadth-first search, A*, dynamic programming) and machine-learning algorithms, from classifiers such as decision trees, SVMs and logistic regression to sequence models and transformers.

### Student question:
I want to build a spell checker that suggests the closest correct word when someone types "graffe". Using only these passages: which kind of model and which kind of algorithm could I combine, and how exactly do I measure which dictionary word is closest?

=== assistant ===
The passages answer the first part of your question, but not the second.

**Model.** Your checker has to decide which correct word the user most plausibly meant. Among the families in [1], probabilistic models are the ones described as choosing the most plausible case, and they can even keep the n best candidates, which suits a list of suggestions [1].

**Algorithm.** Turning *graffe* into candidate words means exploring many possible edits, which is a search through a space of possibilities. [2] names search algorithms for this, among them dynamic programming. You would combine the two: the search produces candidates, and the probabilistic model ranks them.

**Measuring closeness.** Here the passages stop. They name dynamic programming as a search method, but they do not define any distance between two words or say how it is computed [2]. To answer this part, you need course material beyond these two passages.

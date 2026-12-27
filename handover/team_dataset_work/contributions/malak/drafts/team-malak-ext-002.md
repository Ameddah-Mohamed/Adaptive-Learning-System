id: team-malak-ext-002
slot: MAL-E02
record_type: extension
task_type: concept_explanation
chapter: 1
lo_ids: ["1.4"]
topic: Models and algorithms (state machines, rules, probabilistic models, search, ML)
structure: intuition, then one small state machine traced by its algorithm
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: a model describes the knowledge (here states and arrows); an algorithm uses it to compute an answer (here following the arrows to accept or reject)
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch01", "pdf_pages": [51, 52, 53]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
I'm new to NLP. The slides say a state machine is one kind of model, and then they list algorithms separately. What even is a state machine, and what is the algorithm's job? A tiny example would help.

=== assistant ===
Think of a **model** as a description of what the system knows, and an **algorithm** as the procedure that uses this description to get an answer. A state machine is one kind of model: a few states, and arrows between them labelled with characters.

Here is a tiny one that describes laughs written as *ha!*, *haha!*, *hahaha!*, and so on:

| from state | reads | goes to |
|---|---|---|
| 0 (start) | h | 1 |
| 1 | a | 2 |
| 2 | h | 1 |
| 2 | ! | 3 (accept) |

The machine holds the knowledge: a laugh is one or more *ha*, followed by *!*. By itself, it does nothing.

The algorithm does the work. Given a string, it starts in state 0, reads one character at a time and follows the matching arrow:

- *haha!*: 0 →h 1 →a 2 →h 1 →a 2 →! 3. The walk ends in the accept state, so the string is a laugh.
- *hah!*: 0 →h 1 →a 2 →h 1. Now it reads *!*, but state 1 has no arrow for *!*, so the algorithm stops and rejects the string.

Why keep the two apart? The same model can serve another algorithm: walking the arrows and printing their labels would generate laughs instead of checking them. In this machine, the next character always selects a single arrow. When a model allows several choices at the same point, the algorithm may need to search through the possibilities, which is where the search algorithms of the course come in.

The other models on the slides, such as grammars, probabilistic models and vector-space models, have the same division of labour: the model describes the knowledge, and an algorithm computes with it.

id: team-amani-fix-060
slot: AMA-C60
record_type: correction
task_type: misconception_correction
chapter: 13
lo_ids: ["13.1"]
topic: Context-Free Grammars
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: a grammar must also reject the incorrect sentences; one that accepts every correct sentence but also incorrect ones overgenerates.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch13", "pdf_pages": [11, 13, 15, 21]}]
original.id: v3-concept-cfg-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right about coverage, why a grammar must also reject strings, counterexamples from the slides, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-060.txt. The build step adds the question.

=== assistant ===
You are right that a good grammar must accept all correct sentences: a grammar that cannot derive a correct sentence is missing something. But that is only half of what a grammar does.

The slides list three things a CFG does: it generates the strings of the language, it **rejects** the strings that are not in the language, and it assigns structures (trees) to the strings it accepts. A sentence the grammar derives is called grammatical; one it cannot derive is ungrammatical. So a grammar that also accepts incorrect strings makes false claims about the language. Such a grammar is said to **overgenerate**.

**A counterexample.** The grammar $S \to Word\ S$, $S \to Word$, with every English word as a $Word$, accepts every correct sentence. It also accepts every incorrect one, so it describes nothing about English, and its trees are flat lists with no phrases.

The slides show smaller cases of the same problem:

- $NP \to Det\ Nominal$ accepts *this flight*, but also *these flight*, because the rule does not check number agreement;
- $VP \to V\ NP$ accepts *sneezed the book*, because it does not check that *sneeze* takes no object.

**Check yourself:** a grammar has the rules $NP \to Det\ Nominal$, $Det \to this \mid these$ and $Nominal \to flight \mid flights$. How many noun phrases does it accept, and how many of them are incorrect English?

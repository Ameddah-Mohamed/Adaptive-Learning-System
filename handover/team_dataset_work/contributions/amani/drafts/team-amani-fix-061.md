id: team-amani-fix-061
slot: AMA-C61
record_type: correction
task_type: misconception_correction
chapter: 13
lo_ids: ["13.3"]
topic: Treebanks
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: annotators follow guidelines, but the treebank grammar is read off the finished trees, taking each node and its children as a rule.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch13", "pdf_pages": [30, 32, 33]}]
original.id: v3-concept-treebank-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right about annotation guidelines, how the grammar is read off the trees, the Penn Treebank counterexample, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-061.txt. The build step adds the question.

=== assistant ===
You are right that annotation is not done without rules: the slides say that annotators need detailed guidelines, with a POS tag set, a grammar and instructions for particular constructions. But these guidelines say how to bracket sentences. They are not the grammar a parser uses, and that grammar is not written in advance.

A treebank is usually built by parsing the sentences automatically and having annotators correct each tree. Its grammar comes **afterwards**: take every node in every tree together with its children, write it as a rule, and collect the rules. The slides put it this way: the treebank implicitly defines a grammar. It is not complete, but a corpus of decent size gives decent coverage.

**A counterexample.** The Penn Treebank grammar has about 4,500 different rules for VPs alone. Nobody wrote these rules: they appear because the trees are flat, since the annotators avoided recursion to make their work easier. A linguist writing a grammar by hand would use a few recursive rules such as $VP \to VP\ PP$ instead. The rules come from the trees, not the other way round.

**Check yourself:** read the rules off this tree, not counting the rules that rewrite a tag as a word: [S [NP [Pro she]] [VP [V booked] [NP [Det a] [N flight]]]]. How many rules do you get?

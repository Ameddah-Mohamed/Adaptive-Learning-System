id: team-amani-ext-039
slot: AMA-E39
record_type: extension
task_type: tutoring_dialogue
chapter: 13
lo_ids: ["13.6"]
topic: CKY algorithm: table filling, backpointers, complexity
structure: tutoring_dialogue:stuck
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: Cells: [0,1] NP, [1,2] V and VP, [2,3] NP, [0,2] S, [1,3] VP, [0,3] S; S in [0,3], so the sentence is accepted.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch13", "pdf_pages": [38, 45, 46, 49]}]
dialogue.student_state: stuck
dialogue.misconception: 
dialogue.depends_on_earlier_turn: The tutor uses the word cells the student filled in turn 2 and the span-2 cells of turn 3 to fill cell [0,3].
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student does not know how to start or go on. Give hints that become stronger; the result comes only in the last answer.

=== user ===
CKY for "she eats fish" with S → NP VP, VP → V NP, VP → eats, V → eats, NP → she | fish. i dont know which cells to fill or in what order

=== assistant ===
Number the positions between the words: 0 she 1 eats 2 fish 3. Cell $[i, j]$ holds every non-terminal that can cover the words from position $i$ to position $j$. The whole sentence is cell $[0, 3]$.

Start with the shortest spans, the single words: $[0, 1]$, $[1, 2]$ and $[2, 3]$. Which non-terminals rewrite directly to each word?

=== user ===
[0,1] = NP, [1,2] = V and VP because both rules have eats, [2,3] = NP

=== assistant ===
Right, and keeping both V and VP in $[1, 2]$ matters. Now spans of two words. A cell $[i, j]$ is built from a split point $k$: a non-terminal $B$ in $[i, k]$, a non-terminal $C$ in $[k, j]$, and a rule $A \to B\ C$. For a span of two words there is only one split. What goes into $[0, 2]$ and $[1, 3]$?

=== user ===
[0,2]: NP + V or NP + VP. S → NP VP works so S. [1,3]: V + NP is VP, VP + NP is nothing. so VP

=== assistant ===
Both right: "she eats" is a sentence by itself, and "eats fish" is a VP. Now the last cell, $[0, 3]$, which has two splits:

- $k = 1$: $[0, 1]$ = NP and $[1, 3]$ = VP, and $S \to NP\ VP$ gives **S**;
- $k = 2$: $[0, 2]$ = S and $[2, 3]$ = NP, and no rule has S NP on its right side, so nothing.

The order matters: every cell is built from shorter spans, so they must already be filled, which is why CKY works bottom-up, from the words to the whole sentence.

| span | cell |
|---|---|
| she / eats / fish | NP / V, VP / NP |
| she eats / eats fish | S / VP |
| she eats fish | S |

**Result:** cell $[0, 3]$ contains S, so CKY accepts "she eats fish"

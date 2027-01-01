id: team-amani-ext-033
slot: AMA-E33
record_type: extension
task_type: tutoring_dialogue
chapter: 10
lo_ids: ["10.2"]
topic: Decoding: greedy, random sampling, top-k, top-p, temperature
structure: tutoring_dialogue:stuck
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: Top-k (k = 2): cat ≈ 0.714, dog ≈ 0.286. Top-p (p = 0.8): cat ≈ 0.588, dog ≈ 0.235, fish ≈ 0.176.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [17, 22, 23]}]
dialogue.student_state: stuck
dialogue.misconception: 
dialogue.depends_on_earlier_turn: The tutor uses the student's top-k renormalisation from turn 2 as the model for top-p, and the running sums from turn 3.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student does not know how to start or go on. Give hints that become stronger; the result comes only in the last answer.

=== user ===
next word probabilities: cat 0.5, dog 0.2, fish 0.15, bird 0.1, ant 0.05. i have to give the distribution we sample from with top-k (k = 2) and with top-p (p = 0.8). i dont know how they work

=== assistant ===
Both methods do the same two things: they **cut** the list of candidate words, then **renormalise** what is left so that it sums to 1 again. They differ only in how they cut.

Top-k is the simpler one: sort the words by probability and keep the $k$ most probable. Which words survive with $k = 2$? Then divide each kept probability by the sum of the kept probabilities.

=== user ===
cat and dog. sum is 0.7, so cat 0.5/0.7 = 0.714 and dog 0.2/0.7 = 0.286

=== assistant ===
Right. Top-p cuts by probability mass instead of by number of words: it keeps the **smallest** set of most probable words whose probabilities add up to at least $p$.

Go down the sorted list and keep a running sum. Where does it first reach 0.8?

=== user ===
cat 0.5, + dog = 0.7, not enough. + fish = 0.85, that's over 0.8. so cat dog fish, and then divide by 0.85?

=== assistant ===
Yes:

- $\frac{0.5}{0.85} \approx 0.588$, $\frac{0.2}{0.85} \approx 0.235$, $\frac{0.15}{0.85} \approx 0.176$

Here top-p keeps 3 words while top-k keeps 2. That is the point of top-p: when the model is unsure and the mass is spread out, it keeps more words; when one word dominates, it keeps fewer. A fixed $k$ cannot adapt. Greedy decoding would be the extreme case, keeping only *cat*.

**Result:** top-k: cat $\approx 0.714$, dog $\approx 0.286$; top-p: cat $\approx 0.588$, dog $\approx 0.235$, fish $\approx 0.176$

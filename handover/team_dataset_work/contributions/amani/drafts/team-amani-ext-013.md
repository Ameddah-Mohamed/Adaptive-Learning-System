id: team-amani-ext-013
slot: AMA-E13
record_type: extension
task_type: multi_step_exercise
chapter: 10
lo_ids: ["10.2"]
topic: Decoding: greedy, random sampling, top-k, top-p, temperature
structure: one distribution, three methods, renormalisation, comparison
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: Greedy: only the. Top-k (k = 3): the 0.5, a 0.3125, this 0.1875. Top-p (p = 0.6): the about 0.6154, a about 0.3846. None of them can produce my.
provenance.author: amani
provenance.created: 2027-01-01
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [17, 22, 23]}]
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The same next-word distribution under greedy decoding, top-k and top-p: which words can each method produce?

=== user ===
After the prompt "I will read", a language model gives the next-word distribution: the 0.40, a 0.25, this 0.15, my 0.12, one 0.08.

1. Which word or words can greedy decoding produce?
2. Top-k sampling with $k = 3$: which words remain, and with what renormalised probabilities?
3. Top-p sampling with $p = 0.6$: which words remain, and with what probabilities?
4. Which of the three methods can produce "my"?

=== assistant ===
**1. Greedy.** Greedy decoding always takes the most probable word, so it produces only "the", every time.

**2. Top-k, $k = 3$.** Keep the three most probable words, the, a and this, and divide by their total mass so they sum to 1.

$0.40 + 0.25 = 0.65$ and $0.65 + 0.15 = 0.80$

$0.40 / 0.80 = 0.5$, $0.25 / 0.80 = 0.3125$, $0.15 / 0.80 = 0.1875$

Check: $0.5 + 0.3125 = 0.8125$ and $0.8125 + 0.1875 = 1$.

**3. Top-p, $p = 0.6$.** Keep the smallest set of top words whose mass reaches $p$. "the" alone has $0.40 < 0.6$. Adding "a" gives $0.40 + 0.25 = 0.65 \ge 0.6$, so the set is {the, a}.

$0.40 / 0.65 \approx 0.6154$ and $0.25 / 0.65 \approx 0.3846$

**4. "my".** It is fourth in the ranking, so none of the three methods can produce it. Only plain random sampling from the full distribution could, with probability 0.12.

**Comparison.** Top-k always keeps 3 words; top-p adapts to the distribution and here keeps 2. A flatter distribution would make top-p keep more words, a peaked one fewer.

**Result:** greedy gives only "the"; top-k keeps the 0.5, a 0.3125, this 0.1875; top-p keeps the $\approx 0.6154$ and a $\approx 0.3846$; none of them can produce "my".

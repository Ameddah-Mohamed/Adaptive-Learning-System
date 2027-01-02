id: team-amani-ext-012
slot: AMA-E12
record_type: extension
task_type: multi_step_exercise
chapter: 9
lo_ids: ["9.7"]
topic: Language modelling head, unembedding, weight tying, final model
structure: shapes, logits as dot products, softmax, why tying
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 0.494
provenance.author: amani
provenance.created: 2027-01-01
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [58, 62, 63, 64]}]
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Language-model head with tied embeddings: a hidden vector of size 3 and a vocabulary of four words give logits, then the most likely word.

=== user ===
A tiny transformer language model has the vocabulary {cat, dog, sat, ran} and $d = 3$. The embedding matrix $E$ ($|V| \times d$, one row per word) has the rows cat $(1, 0, 1)$, dog $(1, 1, 0)$, sat $(0, 1, -1)$ and ran $(0, -1, 2)$. The language-model head is tied: the unembedding matrix is $E^T$. The final hidden vector of the last token is $h = (1, 0.5, -0.5)$.

1. Give the shapes of $h$, $E^T$ and the logit vector $u = h E^T$.
2. Compute the logits.
3. Which word is most likely, and with what probability (four decimals)?
4. Why does tying make sense?

=== assistant ===
**1. Shapes.** $h$ is $1 \times 3$ and $E^T$ is $3 \times 4$, so $u$ is $1 \times 4$: one logit per word. Logit $u_w$ is the dot product of $h$ with the embedding of $w$, so it measures how well $h$ matches that word.

**2. Logits.** Multiply matching entries, then add. In full for sat:

$1 \cdot 0 = 0$, $0.5 \cdot 1 = 0.5$, $-0.5 \cdot (-1) = 0.5$, so $0 + 0.5 + 0.5 = 1$

The same way: cat $1 + 0 + (-0.5) = 0.5$, dog $1 + 0.5 + 0 = 1.5$, ran $0 + (-0.5) + (-1) = -1.5$.

**3. Softmax.** The largest logit gives the largest probability, so the answer is dog. Its probability needs the whole sum:

$e^{0.5} \approx 1.6487$, $e^{1.5} \approx 4.4817$, $e^{1} \approx 2.7183$, $e^{-1.5} \approx 0.2231$

$1.6487 + 4.4817 = 6.1304$

$6.1304 + 2.7183 = 8.8487$

$8.8487 + 0.2231 = 9.0718$

$P(\text{dog}) \approx 4.4817 / 9.0718 \approx 0.4940$

Check: sat, the runner-up, gets $2.7183 / 9.0718 \approx 0.2996$, and $4.4817 / 2.7183 \approx 1.6487 = e^{0.5}$, the logit gap.

**4. Tying.** $E$ maps words to vectors, and $E^T$ scores a vector against every word with the same embeddings. One matrix does both jobs and saves $|V| \times d$ parameters.

**Result:** logits $(0.5, 1.5, 1, -1.5)$ for cat, dog, sat, ran; the most likely word is dog with $P \approx 0.494$.

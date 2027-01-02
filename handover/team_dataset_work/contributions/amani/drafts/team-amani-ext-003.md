id: team-amani-ext-003
slot: AMA-E03
record_type: extension
task_type: multi_step_exercise
chapter: 7
lo_ids: ["7.5"]
topic: Feedforward neural LM: forward inference, why it beats n-grams
structure: table of shapes, then parameter sum, then why E is shared
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 2530200
provenance.author: amani
provenance.created: 2027-01-01
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch07", "pdf_pages": [55, 56, 59, 60, 61]}]
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Feed-forward language model with a window of three words: shapes of every matrix, then the number of parameters.

=== user ===
A feedforward neural language model predicts the next word from the three previous words. The vocabulary has $|V| = 10{,}000$ words, the embeddings have $d = 50$ dimensions and the hidden layer has $d_h = 200$ units. With one-hot input vectors $x$ it computes

$e = [E x_{t-3}; E x_{t-2}; E x_{t-1}]$, $h = \sigma(W e + b)$, $z = U h$, $\hat{y} = \text{softmax}(z)$.

1. Give the shape of every vector and matrix in these equations.
2. How many parameters does the model have?
3. $E$ is used three times. Why is it counted only once?

=== assistant ===
**1. Shapes.** $E$ has one column per word, so $E x$ selects one embedding; a matrix mapping size $m$ to size $n$ is $n \times m$.

- $x_{t-i}$: $10{,}000 \times 1$ (one-hot); $E$: $50 \times 10{,}000$
- $e$: three embeddings stacked, $3 \times 50 = 150$, so $150 \times 1$
- $W$: $200 \times 150$; $b$ and $h$: $200 \times 1$
- $U$: $10{,}000 \times 200$; $z$ and $\hat{y}$: $10{,}000 \times 1$

**2. Parameters.** $E$, $W$, $b$ and $U$ are learned; $z = Uh$ has no output bias.

$E$: $50 \times 10{,}000 = 500{,}000$

$W$: $200 \times 150 = 30{,}000$

$b$: $200$

$U$: $10{,}000 \times 200 = 2{,}000{,}000$

$500{,}000 + 30{,}000 = 530{,}000$

$530{,}000 + 200 = 530{,}200$

$530{,}200 + 2{,}000{,}000 = 2{,}530{,}200$

**Check.** $U$ alone is $2{,}000{,}000 / 2{,}530{,}200 \approx 0.79$ of the model: the output layer needs a row for every word.

**3. Why one $E$.** "cat" gets the same embedding whether it is one or three words back, so there is one $E$ of 500,000 parameters, not three. Position is handled by $W$: its columns 1–50 read $w_{t-3}$, 51–100 read $w_{t-2}$, 101–150 read $w_{t-1}$.

**Result:** shapes as listed above; the model has $2{,}530{,}200$ parameters, of which $500{,}000$ are in the shared $E$.

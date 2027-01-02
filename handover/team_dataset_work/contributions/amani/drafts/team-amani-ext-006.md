id: team-amani-ext-006
slot: AMA-E06
record_type: extension
task_type: multi_step_exercise
chapter: 8
lo_ids: ["8.2"]
topic: RNN language models: forward inference, teacher forcing, weight tying, generation
structure: inputs under teacher forcing, loss per step, mean, check by product
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 0.7675
provenance.author: amani
provenance.created: 2027-01-01
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [17, 49]}]
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Teacher forcing: the model's distribution at three steps is given. Compute the loss of each step and the mean.

=== user ===
An RNN language model is trained on the sentence "the cat sat" followed by the end token `</s>`, with teacher forcing. The first input is "the". At each step the model gives this distribution for the next token:

| step | P(the) | P(cat) | P(dog) | P(sat) | P(`</s>`) |
|---|---|---|---|---|---|
| 1 | 0.05 | 0.5 | 0.3 | 0.1 | 0.05 |
| 2 | 0.35 | 0.05 | 0.05 | 0.25 | 0.3 |
| 3 | 0.05 | 0.05 | 0.05 | 0.05 | 0.8 |

1. What is the input at steps 2 and 3, and why?
2. Compute the loss of each step (natural log, four decimals).
3. Compute the mean loss over the sentence.

=== assistant ===
**1. Inputs.** Teacher forcing feeds the correct previous token from the training text, not the model's own guess. The inputs are "the", "cat" and "sat". At step 2 the model prefers "the" (0.35) to the correct "sat" (0.25), but the input at step 3 is still "sat". A wrong guess therefore never derails the later steps during training.

**2. Loss per step.** The target distribution is one-hot, so cross-entropy keeps only the term of the correct next token: $L_t = -\log P(w_{t+1})$.

Step 1, target "cat": $L_1 = -\log 0.5 \approx 0.69315$

Step 2, target "sat": $L_2 = -\log 0.25 \approx 1.38629$

Step 3, target `</s>`: $L_3 = -\log 0.8 \approx 0.22314$

**3. Mean.**

$0.69315 + 1.38629 = 2.07944$

$2.07944 + 0.22314 = 2.30258$

$2.30258 / 3 \approx 0.76753$

**Check.** A sum of logs is the log of a product: $0.5 \cdot 0.25 = 0.125$ and $0.125 \cdot 0.8 = 0.1$, so the sum is $-\log 0.1 \approx 2.30259$, as above. Step 2 has the largest loss because the model gave the correct token only 0.25. The 0.35 on "the" does not enter the loss directly; it matters only because it takes probability away from "sat".

**Result:** inputs "the", "cat", "sat"; losses $\approx 0.6931$, $1.3863$ and $0.2231$; mean loss $\approx 0.7675$.

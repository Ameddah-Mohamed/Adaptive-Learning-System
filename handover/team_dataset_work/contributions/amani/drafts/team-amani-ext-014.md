id: team-amani-ext-014
slot: AMA-E14
record_type: extension
task_type: multi_step_exercise
chapter: 10
lo_ids: ["10.3"]
topic: Pretraining: self-supervision, cross-entropy LM loss, teacher forcing
structure: input/target pairs, loss per position, mean, check by product
difficulty: beginner
request_style: none
answer_key.type: number
answer_key.value: 1.0338
provenance.author: amani
provenance.created: 2027-01-01
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [30, 31, 33]}]
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Build inputs and targets for language-model pretraining from one text of eight tokens, then compute the mean loss from given probabilities.

=== user ===
A pretraining text has eight tokens: `<s>` students read books and write notes `</s>`.

1. Build the input and target sequences for next-token prediction. How many predictions does this text give?
2. With teacher forcing, the model assigns these probabilities to the correct next tokens, in order: 0.5, 0.25, 0.1, 0.8, 0.4, 0.2, 0.9. Compute each loss (natural log) and the mean loss, to four decimals.
3. Why is this training called self-supervised?

=== assistant ===
**1. Inputs and targets.** The target sequence is the input shifted by one token: the inputs are tokens 1 to 7, the targets tokens 2 to 8.

`<s>` → students, students → read, read → books, books → and, and → write, write → notes, notes → `</s>`

Eight tokens give $8 - 1 = 7$ predictions. With teacher forcing, position $t$ always sees the true tokens up to $t$.

**2. Losses.** The target is one-hot, so cross-entropy keeps only $L_t = -\log p_t$. Five decimals are carried.

$-\log 0.5 \approx 0.69315$, $-\log 0.25 \approx 1.38629$, $-\log 0.1 \approx 2.30259$, $-\log 0.8 \approx 0.22314$

$-\log 0.4 \approx 0.91629$, $-\log 0.2 \approx 1.60944$, $-\log 0.9 \approx 0.10536$

$0.69315 + 1.38629 = 2.07944$

$2.07944 + 2.30259 = 4.38203$

$4.38203 + 0.22314 = 4.60517$

$4.60517 + 0.91629 = 5.52146$

$5.52146 + 1.60944 = 7.13090$

$7.13090 + 0.10536 = 7.23626$

$7.23626 / 7 \approx 1.03375$

**Check.** The product of the probabilities is $0.5 \cdot 0.25 = 0.125$, $0.125 \cdot 0.1 = 0.0125$, $0.0125 \cdot 0.8 = 0.01$, $0.01 \cdot 0.4 = 0.004$, $0.004 \cdot 0.2 = 0.0008$ and $0.0008 \cdot 0.9 = 0.00072$, and $-\log 0.00072 \approx 7.23626$, the same sum. The hardest step is "read → books", with loss 2.3026.

**3. Self-supervised.** The targets are the text itself: no one labels anything, the next word is the label.

**Result:** 7 input-target pairs; the mean loss is $\approx 1.0338$.

id: team-amani-ext-008
slot: AMA-E08
record_type: extension
task_type: multi_step_exercise
chapter: 8
lo_ids: ["8.6"]
topic: Encoder-decoder with RNNs; training; attention for seq2seq
structure: flow of states, then parameter count per part, then assumption check
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 32200
provenance.author: amani
provenance.created: 2027-01-01
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [42, 44, 46, 49]}]
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Encoder-decoder without attention: which state feeds which step, and how many parameters each part has.

=== user ===
An RNN encoder-decoder translates a 3-word source sentence into a 3-word target sentence followed by `</s>`. There is no attention: the encoder's final hidden state is the context $c$, and it only initialises the decoder, $h_0^d = c$. The source vocabulary has 800 words and the target vocabulary 1,000. Both languages use embeddings of size 8 and both RNNs have hidden size 16. Each RNN has an input matrix $W$, a recurrent matrix $U$ and a bias. The decoder's output layer has a weight matrix and a bias over the target vocabulary.

1. Which state feeds which step? Describe the flow from the first source word to the last output.
2. Count the parameters of the source embeddings, the encoder, the target embeddings, the decoder RNN and the output layer, and give the total.

=== assistant ===
**1. Flow of states.**

- Encoder: $h_t^e$ comes from $x_t$ and $h_{t-1}^e$, starting from $h_0^e = 0$. Only the final state is kept: $c = h_3^e$.
- Decoder: $h_0^d = c$. Step 1 reads the separator token; step $t$ reads the previous target token, the correct one in training (teacher forcing) and its own output at inference. Each $h_t^d$ gives $\hat{y}_t$ by softmax, over 4 steps (3 words and `</s>`).

All of the source passes through the 16 numbers of $c$: the bottleneck attention removes.

**2. Parameters.** A matrix mapping size $m$ to size $n$ is $n \times m$.

Source embeddings $800 \times 8 = 6{,}400$

Encoder: $W^e$ is $16 \times 8 = 128$, $U^e$ is $16 \times 16 = 256$, bias 16

$128 + 256 = 384$, then $384 + 16 = 400$

Target embeddings $1{,}000 \times 8 = 8{,}000$; decoder RNN, same shapes as the encoder but its own weights, 400

Output layer: $1{,}000 \times 16 = 16{,}000$, plus a bias of 1,000

$16{,}000 + 1{,}000 = 17{,}000$

Total:

$6{,}400 + 400 = 6{,}800$

$6{,}800 + 8{,}000 = 14{,}800$

$14{,}800 + 400 = 15{,}200$

$15{,}200 + 17{,}000 = 32{,}200$

**Check.** The target-vocabulary parts hold $8{,}000 + 17{,}000 = 25{,}000$, about $25{,}000 / 32{,}200 \approx 0.78$ of the model. If $c$ also fed every decoder step, as in the slides' formal version, one more $16 \times 16$ matrix would give $32{,}200 + 256 = 32{,}456$.

**Result:** $c = h_3^e = h_0^d$, and each decoder step takes the previous target token; the model has $32{,}200$ parameters (embeddings 6,400 and 8,000, encoder 400, decoder RNN 400, output layer 17,000).

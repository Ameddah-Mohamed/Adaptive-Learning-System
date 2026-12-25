"""Chapter 11 (Masked language models) concept examples."""

CHAPTER = 11
PREFIX = "CONCEPT-MLM"
SOURCE = "Chapter 11_Masked Language Models (slides)"

TRAIN = [
("e", "Bidirectional transformer encoders", "mlm/bidirectional-encoder", "3, 5",
 "What is a bidirectional transformer encoder?",
 r"""A **bidirectional transformer encoder** is a pretrained language model in which every token can attend to **all other tokens in the input**, both to its **left and to its right**.

**How it is trained:** instead of predicting the following word, we **mask** a word in the middle of the text and ask the model to **guess it from the words on both sides**. This is called **masked language modelling (MLM)**.

**What it is for:** its focus is on **computing contextualised representations** of the tokens of an input sequence: one output vector per token, informed by the whole sentence. These representations are useful in many NLP applications such as classification, tagging and question answering.

**What it is not for:** it produces an encoding for each input token but is generally **not used to generate running text** by decoding or sampling, since it was never trained to predict text left to right.

**The best-known example** is **BERT**: *Bidirectional Encoder Representations from Transformers*. Other examples include RoBERTa and the multilingual XLM-RoBERTa."""),

("c", "Causal vs bidirectional self-attention", "mlm/causal-vs-bidirectional-attention", "5, 8",
 "How does self-attention in a bidirectional encoder differ from self-attention in a causal (decoder) language model?",
 r"""**Causal self-attention (GPT-style):**
- Each output is computed using **only the information seen earlier** in the context: token $i$ attends to tokens $1 \dots i$.
- This is enforced by a **mask** that sets the scores of future positions to $-\infty$ before the softmax (the upper triangle of $QK^\top$).
- Needed because the model is trained to **predict the next word**, which must not be visible.

**Bidirectional self-attention (BERT-style):**
- Each output is computed using **all inputs, both before and after** the current one.
- The computation is the same, with the mask **removed**:

$$\text{SelfAttention}(Q, K, V) = \text{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}\right)V$$

so the full $N \times N$ matrix of scores $\mathbf{q}_i \cdot \mathbf{k}_j$ is used.

| | Causal | Bidirectional |
|---|---|---|
| Context for token $i$ | left only | left and right |
| Mask | upper triangle masked | none |
| Training objective | next-word prediction | masked-word prediction |
| Main use | generation | representations, understanding |

**Example:** in "The **bank** raised interest rates", a causal model building the vector for *bank* cannot see *interest rates*; a bidirectional encoder can, and so gets the financial sense."""),

("c", "Pretraining vs fine-tuning of a masked LM", "mlm/pretrain-vs-finetune", "21-27",
 "What is the difference between the pretraining phase and the fine-tuning phase of a model like BERT?",
 r"""**Pretraining**
- **Data:** huge amounts of **unannotated** text (3.3 billion words for BERT, about 300 billion tokens for XLM-R).
- **Objective:** **self-supervised**: masked language modelling (plus next sentence prediction in BERT).
- **What is trained:** **all** parameters of the encoder, plus the MLM output layer $W_V$.
- **Result:** a general model with rich **contextual representations** of words and sentences, not tied to any task.
- **Cost:** very high, done once, usually by a large lab.

**Fine-tuning**
- **Data:** a much smaller **labelled** dataset for one application (e.g. sentences with sentiment labels).
- **Objective:** **supervised** cross-entropy on the task labels.
- **What is trained:** a new lightweight **classifier head** ($W_C$ on $\mathbf{z}_{CLS}$, or $W_K$ per token), and optionally the pretrained weights, often only the final few layers.
- **Result:** a model specialised for the task.
- **Cost:** low; feasible on one GPU.

| | Pretraining | Fine-tuning |
|---|---|---|
| Labels | none | task labels |
| Data size | billions of tokens | thousands of examples |
| Parameters updated | all | head (+ some layers) |
| Knowledge | general language | task-specific |

Together they form the **pretrain-finetune paradigm**, an instance of **transfer learning**."""),

("e", "Why BERT uses only an encoder", "mlm/encoder-only", "6",
 "Why does BERT use only the encoder part of the transformer and no decoder?",
 r"""The original transformer for translation has two parts:
- an **encoder** that reads the input text,
- a **decoder** that produces an output (the prediction for the task, e.g. the translation).

**BERT's goal is different:** it is meant to produce **representations** of the input, a *language model* in the sense of an encoding of the text, not to generate a new text. So **only the encoder is necessary**.

**What the encoder does:** it uses self-attention to map the input embeddings $(\mathbf{x}_1, \dots, \mathbf{x}_n)$ to output embeddings $(\mathbf{a}_1, \dots, \mathbf{a}_n)$ **of the same length**. Each output vector has been contextualised using information from the **entire input sequence**.

**Consequence:** BERT produces an encoding for every input token but is generally **not used to produce running text** by decoding or sampling. For a task, a small **classifier head** is placed on top of these outputs: one for the whole sequence ([CLS]) or one per token.

Decoder-only models (GPT) are used for generation; encoder-decoder models (the original transformer, T5) for mapping one text to another."""),

("e", "BERT's size and architecture", "mlm/bert-architecture", "9",
 "What are the main architecture numbers of the original BERT, and how does XLM-RoBERTa compare?",
 r"""**Original English BERT (base):**
- an **English-only subword vocabulary** of **30,000 tokens** (WordPiece),
- hidden layers of size **768**,
- **12 layers** of transformer blocks, each with **12 bidirectional attention heads**,
- about **100 million parameters**,
- input window of 512 tokens.

**Multilingual XLM-RoBERTa (large):**
- a multilingual subword vocabulary of **250,000 tokens** (it must cover 100 languages),
- **24 layers** with **16 attention heads** each,
- hidden size **1024**,
- input context window of **512 tokens**,
- about **550 million parameters**.

**Why the vocabulary matters for size:** the embedding matrix has $|V| \times d$ entries. For XLM-R that is $250{,}000 \times 1024 \approx 256$ million parameters, almost half of the model, just to represent tokens of 100 languages.

**Per-head dimension:** in BERT, $768 / 12 = 64$; in XLM-R, $1024 / 16 = 64$. Both keep the usual 64-dimensional heads.

These encoders are much smaller than today's generative LLMs (billions of parameters), so they are still popular for classification tasks where speed matters."""),

("e", "The input length of BERT", "mlm/input-length", "10",
 "Why do BERT and XLM-RoBERTa use a fixed input size of 512 tokens?",
 r"""The size of the input layer dictates the complexity of the model.

**The constraint:** in a transformer, both **time and memory grow quadratically** with the input length $N$: self-attention computes a score for every pair of tokens, an $N \times N$ matrix in every head of every layer.

**The trade-off:** the input length should be
- **long enough** to provide sufficient context for the model to function (a sentence pair, a paragraph), and yet
- still **computationally tractable** to train on large data.

For BERT and XLM-RoBERTa, a fixed input size of **512 subword tokens** was chosen.

**Consequences:**
- Doubling the window to 1024 would multiply the attention cost by about 4.
- Longer documents must be **truncated** or split into chunks of at most 512 tokens (minus the special tokens [CLS] and [SEP]) and processed separately.
- During pretraining, inputs are filled up to this length (sentence pairs or packed contiguous sentences).

This is one reason why, for tasks on long documents, retrieval systems split texts into passages before encoding them."""),

("e", "Masked language modelling", "mlm/mlm-objective", "12-14",
 "What is masked language modelling and why can't bidirectional encoders be trained with next-word prediction?",
 r"""**Why not next-word prediction:** a causal LM is trained by iteratively predicting the next word. This does **not work for a bidirectional encoder**: since every token sees the whole input, **the next word is already given in the context**. The model could simply copy it.

**The alternative:** train the encoder by **predicting missing elements** of a text. Given an input sequence with one or more elements hidden, the task is to predict them. For each missing item, the model must produce a probability distribution over the vocabulary.

**Masked Language Modelling (MLM)**, the original approach:
1. Take **unannotated text** from a large corpus (no labels needed: self-supervised).
2. Select a **random sample of tokens** from each training sequence.
3. Hide or corrupt them (mostly by replacing them with a special **[MASK]** token).
4. Train the model to predict the **original tokens** at those positions, using the context on **both sides**.

**Training signal:** the cross-entropy loss on these predictions drives the training of **all** the parameters of the model.

It works like a cloze test: "Thanks for all the [MASK]" → *fish*."""),

("e", "The 80/10/10 masking scheme", "mlm/masking-scheme", "13",
 "In BERT's masked language modelling, why are some selected tokens replaced with random words or left unchanged instead of all being replaced with [MASK]?",
 r"""**BERT's scheme:** **15%** of the input tokens of each training sequence are sampled for learning. Of these:
- **80%** are replaced with the special token **[MASK]**,
- **10%** are replaced with **another token from the vocabulary**, randomly sampled according to unigram probabilities,
- **10%** are **left unchanged**.

The model must predict the original token at every sampled position.

**Why not always [MASK]?**
- **[MASK] never appears at fine-tuning or test time.** If the model only ever predicted at [MASK] positions, it could learn to produce good representations only for masked slots and neglect real tokens. Mixing in real tokens reduces this **mismatch between pretraining and use**.
- **Random replacements** force the model to check every token against its context: it cannot assume a visible word is correct, so it builds good representations for all positions.
- **Unchanged tokens** make sure the model also learns representations of actual observed words, biased towards keeping a correct word.

**Example:** for "So long and thanks for all the fish", *long* and *thanks* may be masked, *the* replaced by *apricot*, and the model must recover all three."""),

("e", "The MLM loss", "mlm/mlm-loss", "16-17",
 "How is the loss computed for masked language modelling?",
 r"""**Producing predictions:** for each **sampled** position $i$, the output vector $\mathbf{z}_i$ of the final transformer layer is multiplied by a learned set of classification weights $W_V \in \mathbb{R}^{|V| \times d_h}$ and passed through a softmax:

$$\mathbf{y}_i = \text{softmax}(W_V \mathbf{z}_i)$$

giving a distribution over the vocabulary.

**Loss for one sampled token** $x_i$ (cross-entropy with the original token):

$$L_{MLM}(x_i) = -\log P(x_i \mid \mathbf{z}_i)$$

**Loss for a training sequence**, with $M$ the set of sampled tokens: the **average** over the sampled items,

$$L_{MLM} = -\frac{1}{|M|}\sum_{i \in M} \log P(x_i \mid \mathbf{z}_i)$$

The gradients for the weight updates are based on this average.

**Important:** **all** input tokens take part in self-attention (they provide the context), but **only the tokens in $M$ contribute to the loss**. In "So long and thanks for all the fish" with *long*, *thanks* and *the* sampled, the other five words give no loss term.

Since only about 15% of positions are learned from, MLM uses training data less efficiently than next-word prediction, where every position counts."""),

("e", "Next sentence prediction", "mlm/nsp", "18-20",
 "What is next sentence prediction (NSP) in BERT and why was it introduced?",
 r"""**Motivation:** masked-word prediction produces good **word-level** representations. But many applications depend on the **relationship between two sentences**:
- **paraphrase detection:** do the two sentences have similar meanings?
- **entailment:** does one sentence entail or contradict the other?
- **discourse coherence:** do two neighbouring sentences form a coherent discourse?

To capture this kind of knowledge, BERT added a second objective: **Next Sentence Prediction (NSP)**.

**Training data:** pairs of sentences.
- **50%** are **positive pairs**: the second sentence really follows the first in the corpus.
- **50%**: the second sentence is **randomly selected** from elsewhere in the corpus.

**Input:** `[CLS] sentence A [SEP] sentence B [SEP]`.

**Prediction:** the final-layer output vector $\mathbf{z}_{CLS}$ of the [CLS] token is multiplied by learned weights $W_{NSP} \in \mathbb{R}^{2 \times d_h}$ and passed through a softmax, giving a two-class prediction (IsNext / NotNext). The NSP loss is the cross-entropy of this prediction.

**Later finding:** RoBERTa dropped NSP and trained on contiguous text only, without loss of performance, so the objective is not essential."""),

("e", "The [CLS] and [SEP] tokens", "mlm/cls-sep", "19, 24",
 "What are the [CLS] and [SEP] tokens in BERT used for?",
 r"""BERT adds two special tokens to the vocabulary and inserts them after subword tokenisation.

**[CLS]** ("classification")
- **Prepended** to the start of every input sequence, both during pretraining and when encoding.
- Its **final-layer output vector** $\mathbf{z}_{CLS}$ is used to **represent the entire input sequence**: a **sentence embedding**.
- In pretraining, it carries the **next sentence prediction**.
- In fine-tuning, it is the input to the **classifier head** for sequence classification (e.g. sentiment).
- Because attention is bidirectional, [CLS] can attend to every token, so its vector can summarise the whole input.

**[SEP]** ("separator")
- Placed **between the two sentences** of a pair, and **after the final token** of the second sentence.
- Tells the model where one segment ends and the next begins.
- In RoBERTa-style training, an extra separator also marks document boundaries when contiguous sentences from several documents are packed into one input.

**Example input:**
`[CLS] the cat sat on the mat [SEP] it was very comfortable [SEP]`

(BERT also adds a segment embedding to tell tokens of sentence A from those of sentence B.)"""),

("e", "Training data and regime of masked LMs", "mlm/training-regime", "21",
 "How was BERT trained in practice, and how did RoBERTa change the training regime?",
 r"""**Data:**
- The original BERT models were trained on about **3.3 billion words** (books and English Wikipedia).
- Modern masked LMs use much larger web-text datasets: **XLM-RoBERTa** was trained on about **300 billion tokens in 100 languages**.

**Original BERT regime:**
1. Select **pairs of text segments** according to the NSP **50/50 scheme** (true next segment or random segment).
2. Keep pairs whose combined length is **under 512 tokens**.
3. **Mask** tokens within these pairs with the MLM approach (15%, 80/10/10).
4. The final loss **combines the MLM and NSP losses**.

**RoBERTa regime:**
- **Drops next sentence prediction.**
- Instead of sampling sentence pairs, the input is simply a series of **contiguous sentences**.
- If the document ends before 512 tokens, an **extra separator token** is added and sentences from the **next document** are packed in until the input reaches 512 tokens.
- The loss is MLM only.

RoBERTa also trained longer, on more data and with larger batches. These changes alone gave better results than BERT, showing that the original model was under-trained."""),

("e", "Fine-tuning and transfer learning", "mlm/finetuning-transfer", "23",
 "What does fine-tuning a pretrained encoder mean, and why is it a form of transfer learning?",
 r"""**Why pretraining helps:** pretrained LMs extract **generalisations from huge amounts of text** that are useful for many NLP applications.

**Fine-tuning:** take the network learned during pretraining and **train it further**, via an **added neural classifier** that takes the top layer of the network as input, to perform a task such as sequence classification or named entity tagging.

- The **pretraining phase** learns rich representations of word meaning, so the model can more easily learn the requirements of a **downstream language understanding task**.
- The **fine-tuning phase** uses **labelled data** for the application to train the additional **task-specific parameters**. It either **freezes** the pretrained parameters or makes only **minimal adjustments** to them.

**Transfer learning:** the **pretrain-finetune paradigm** is an instance of transfer learning: knowledge is learned in one task or domain (predicting masked words on general text), then **applied (transferred)** to solve a new task (e.g. sentiment classification).

**Practical benefit:** a task with only a few thousand labelled examples can reach high accuracy, because most of the linguistic knowledge comes from pretraining on unlabelled text."""),

("e", "Sequence classification with BERT", "mlm/sequence-classification", "24-26",
 "How is BERT fine-tuned for a sequence classification task such as sentiment analysis?",
 r"""**Representing the sequence:** classification needs a single representation of the whole input. In BERT this is the **final-layer output vector of the [CLS] token**, $\mathbf{z}_{CLS}$, the sentence embedding.

**Classifier head:** learn a weight matrix $W_C$ that maps $\mathbf{z}_{CLS}$ to scores over the classes, then apply a softmax:

$$\mathbf{y} = \text{softmax}(W_C\, \mathbf{z}_{CLS})$$

For three-way sentiment (positive, negative, neutral) with hidden size $d_h$: $W_C \in \mathbb{R}^{3 \times d_h}$. For BERT-base that is $3 \times 768 = 2{,}304$ weights.

**Training:** requires **supervised data**: input sequences labelled with the correct class. The **cross-entropy loss** between the softmax output and the correct answer is used to learn $W_C$, in the usual way.

**Classifying a new document:**
1. pass the text through the pretrained model to get $\mathbf{z}_{CLS}$,
2. multiply by $W_C$,
3. apply the softmax and take the most probable class.

The classifier head can be a single linear layer (logistic regression) or a small feedforward network."""),

("c", "Frozen encoder vs full fine-tuning", "mlm/frozen-vs-full", "23, 27",
 "When fine-tuning BERT for classification, should the pretrained weights be frozen or updated?",
 r"""**Option 1: freeze the pretrained LM, train only the classifier head $W_C$**
- The loss updates only the new weights.
- Very cheap: few parameters, no gradients through the 12 layers.
- The encoder acts as a fixed feature extractor.
- Works if the pretrained [CLS] representation already captures what the task needs.

**Option 2: update the pretrained LM as well**
- The loss is backpropagated into the transformer, so the **representations themselves adapt** to the task.
- Usually gives **better accuracy**.
- More expensive, needs care with learning rate (small) to avoid destroying pretrained knowledge.

**In practice (slides):** reasonable classification performance is typically achieved with **only minimal changes to the LM parameters**, often limited to **updates over the final few layers** of the transformer.

| | Head only | Final layers + head | All layers |
|---|---|---|---|
| Trainable parameters | thousands | millions | ~100M (BERT-base) |
| Cost | lowest | medium | highest |
| Accuracy | lower | good | usually best |
| Risk of forgetting | none | small | larger |

The choice depends on the amount of labelled data and compute; with little data, updating fewer layers reduces overfitting."""),

("e", "Sequence labelling with BERT", "mlm/sequence-labelling", "28-29",
 "How is a bidirectional encoder used for sequence labelling tasks like POS tagging or named entity recognition?",
 r"""Sequence labelling follows the same classification idea, but **per token** instead of per sequence.

**Method:**
1. Pass the sentence through the pretrained encoder.
2. Take the **final output vector $\mathbf{z}_i$ for each input token**.
3. Pass each $\mathbf{z}_i$ to a simple **$k$-way classifier**, where $k$ is the number of possible tags:

$$\mathbf{y}_i = \text{softmax}(W_K\, \mathbf{z}_i), \qquad W_K \in \mathbb{R}^{k \times d_h}$$

4. Take the **argmax tag** for each token as the output.

With a single feedforward layer and softmax, $W_K$ is the only additional set of weights to learn (e.g. for 17 universal POS tags and BERT-base: $17 \times 768$ weights).

**Training:** cross-entropy between each predicted tag distribution and the gold tag, averaged over tokens, using labelled data.

**Why bidirectional encoders are good at this:** the tag of a word often depends on words to its **right** as well as its left ("They **can** fish" vs "a **can** of fish"), and every $\mathbf{z}_i$ sees the whole sentence.

**Subword detail:** if a word is split into several subwords, usually only the first subword's prediction is used as the word's tag."""),

("c", "Masked LMs vs causal LMs", "mlm/mlm-vs-causal", "3, 12",
 "Compare masked language models like BERT with causal language models like GPT.",
 r"""**Causal LMs (GPT)**
- **Decoder-only** transformer with a **causal mask**: each token sees only previous tokens.
- Trained by **next-word prediction**; every position contributes to the loss.
- Naturally **generate text** left to right.
- Used for chat, completion, translation via prompting.

**Masked LMs (BERT)**
- **Encoder-only** transformer, **bidirectional** attention: each token sees the whole input.
- Trained by **masked-word prediction** (plus NSP in BERT): only the ~15% sampled tokens contribute to the loss.
- Produce **contextual representations** of each token; not used to generate running text.
- Used by fine-tuning a small head for classification, tagging, extractive QA, retrieval.

| | Causal LM | Masked LM |
|---|---|---|
| Context | left only | left and right |
| Objective | predict next word | predict masked words |
| Output used | next-token distribution | token / [CLS] vectors |
| Typical use | generation | understanding tasks |
| Typical size | billions of parameters | ~100M-550M |

**Rule of thumb:** to *understand or label* a given text, a masked LM is efficient and strong; to *produce* text, use a causal LM."""),

("e", "MLM worked example", "mlm/worked-example", "15-16",
 "Walk through the masked language modelling example 'So long and thanks for all the fish'.",
 r"""**Step 1: sample tokens.** Three tokens are selected for learning: *long*, *thanks* and *the*.

**Step 2: corrupt them.**
- *long* → **[MASK]**
- *thanks* → **[MASK]**
- *the* → **apricot** (a random token)

Input: "So [MASK] and [MASK] for all apricot fish".

**Step 3: embed.** Each token's word embedding is retrieved from the embedding matrix and **added to its positional embedding**.

**Step 4: encode.** The sequence goes through the stack of **bidirectional transformer blocks**, giving an output vector $\mathbf{z}_i$ for every position.

**Step 5: predict.** For each of the three sampled positions only, compute $\mathbf{y}_i = \text{softmax}(W_V \mathbf{z}_i)$, a distribution over the vocabulary.

**Step 6: loss.** Take $-\log$ of the probability of the **original** word at each position: $-\log P(\text{long})$, $-\log P(\text{thanks})$, $-\log P(\text{the})$, and average the three.

The other five words (*So, and, for, all, fish*) serve as context in self-attention but **play no role in the training loss**. In BERT these would actually be subword tokens."""),

("e", "Sentence embedding", "mlm/sentence-embedding", "24",
 "What is a sentence embedding in BERT?",
 r"""A **sentence embedding** is a single vector that stands for an **entire input sequence**, as opposed to the per-token vectors.

**Why it's needed:** sequence classification applications (sentiment, topic, spam detection) must make one decision for a whole input, so they need one **consolidated representation**.

**How BERT provides it:**
- An additional token, **[CLS]**, is added to the vocabulary.
- It is **prepended** to the start of every input sequence, during pretraining and encoding alike.
- Its **output vector in the final layer**, $\mathbf{z}_{CLS}$, represents the entire input sequence.

**Why [CLS] can summarise the sentence:** with bidirectional attention, the [CLS] position attends to every token in every layer, so its final vector gathers information from the whole input. Pretraining with next sentence prediction, which is computed from $\mathbf{z}_{CLS}$, and fine-tuning push it to encode what is needed.

**Use:** $\mathbf{z}_{CLS}$ serves as the input to a **classifier head**, a logistic regression or neural classifier that makes the decision.

**Alternative:** averaging (mean-pooling) all the output token vectors is another common way to get a sentence vector, often used for semantic similarity and retrieval."""),

("e", "Subword tokenisation in masked LMs", "mlm/subword-input", "9, 14-15",
 "How is input text prepared before it enters BERT?",
 r"""**1. Subword tokenisation.** The original text is first tokenised with a **subword model** (WordPiece for BERT, with a 30,000-token vocabulary; SentencePiece for XLM-RoBERTa, 250,000 tokens). Rare words are split into pieces, e.g. *unaffable* → *un*, *##aff*, *##able*, so there are no unknown words.

**2. Special tokens.** **[CLS]** is prepended, **[SEP]** is placed between segments and at the end.

**3. Truncation / packing.** The sequence must fit in the fixed **512-token** window.

**4. Masking (pretraining only).** The tokens sampled for MLM are chosen **from among the tokenised inputs**, so a single subword can be masked, not necessarily a whole word.

**5. Embeddings.** For each token, the **word (token) embedding** is retrieved from the embedding matrix and **combined (added) with a positional embedding**; BERT also adds a segment embedding (sentence A or B). The result is the input to the transformer.

**Why subwords:** a fixed, moderate vocabulary covers any word, including rare words, typos and many languages. The cost is that words may be split into several tokens, which tasks like tagging must handle."""),

("c", "BERT vs RoBERTa", "mlm/bert-vs-roberta", "21",
 "What are the differences between BERT and RoBERTa?",
 r"""RoBERTa ("Robustly optimised BERT approach") keeps BERT's **architecture** but changes **how it is trained**.

**BERT**
- Objectives: **MLM + next sentence prediction**, losses combined.
- Inputs: **pairs of segments**, sampled with the 50/50 NSP scheme, under 512 tokens.
- Data: about 3.3 billion words (books + Wikipedia).

**RoBERTa**
- Objective: **MLM only**; NSP is dropped.
- Inputs: **contiguous sentences**; when a document ends before 512 tokens, a separator is added and the next document's sentences are packed in until 512 tokens.
- Trained **longer**, on **much more data**, with larger batches (and dynamic masking: a new mask each time a sequence is seen).

| | BERT | RoBERTa |
|---|---|---|
| Architecture | encoder | same encoder |
| NSP | yes | no |
| Input construction | sentence pairs | packed contiguous text |
| Training data | ~3.3B words | much larger |
| Results | baseline | better on most benchmarks |

**Lesson:** NSP was not needed, and much of the improvement came from simply training more. **XLM-RoBERTa** applies the RoBERTa recipe to 100 languages."""),

("e", "Paraphrase, entailment and coherence", "mlm/sentence-pair-tasks", "18",
 "What sentence-pair tasks motivated next sentence prediction?",
 r"""Some NLP applications are about the **relationship between two sentences**, not single words:

**Paraphrase detection:** do the two sentences have **similar meanings**?
- "The company bought the startup." / "The startup was acquired by the company." → paraphrase.

**Entailment** (natural language inference): does the first sentence **entail** the second, **contradict** it, or neither?
- "A man is playing a guitar on stage." → "A man is performing music." (entailment)
- → "The man is asleep." (contradiction)

**Discourse coherence:** do two **neighbouring sentences** form a coherent discourse?
- "I missed the bus. So I was late for class." → coherent.
- "I missed the bus. Penguins live in Antarctica." → not coherent.

**Why word-level MLM is not enough:** predicting masked words teaches representations of tokens in context, but not explicitly whether two whole segments belong together.

**BERT's answer:** the **next sentence prediction** objective, with the input `[CLS] A [SEP] B [SEP]`. At fine-tuning, the same input format is used for these tasks, with a classifier on $\mathbf{z}_{CLS}$ predicting the relation label."""),

("c", "Fine-tuning an encoder vs prompting an LLM for classification", "mlm/finetune-encoder-vs-prompt-llm", "23-27",
 "For a text classification task, when should I fine-tune a BERT-style encoder instead of prompting a large generative LLM?",
 r"""**Fine-tuned encoder (BERT, RoBERTa, XLM-R)**
- Add a small **classifier head** on $\mathbf{z}_{CLS}$ ($W_C \in \mathbb{R}^{c \times d_h}$) and train with cross-entropy on **labelled examples**, updating the head and often the final few layers.
- Needs a labelled training set (typically hundreds to thousands of examples).
- **Small and fast:** about 100M-550M parameters, cheap to run on many texts.
- Outputs a **probability for each class**: easy to threshold and evaluate.
- Usually very accurate on a well-defined task with enough data.

**Prompted generative LLM**
- Describe the task in a prompt ("The sentiment of this review is:") and read the predicted word or answer.
- Needs **no labelled training data**, or just a few examples in the prompt.
- **Large and slower**: billions of parameters, cost per query.
- Output is text that must be mapped to a label; may be inconsistent.
- Flexible: easy to change the label set or task description.

| | Fine-tuned encoder | Prompted LLM |
|---|---|---|
| Labelled data | needed | none / few |
| Inference cost | low | high |
| Accuracy with enough data | usually higher | lower or similar |
| Changing the task | retrain | edit the prompt |

**Rule of thumb:** with a fixed label set, a decent labelled dataset and lots of texts to classify, fine-tune an encoder. With little data or a frequently changing task, prompt an LLM, and perhaps use it to create labels for training an encoder later."""),

]

EVAL = [
("e", "Why masked LMs aren't used to generate text", "mlm/no-generation", "6, 12",
 "Why isn't BERT used to write text the way GPT is?",
 r"""**Its training objective doesn't match generation.**
- BERT is trained to fill in **masked tokens** using context on **both sides**. It never learns to model $P(w_t \mid w_{<t})$, the probability of the next word given only the past, which is exactly what left-to-right generation needs.
- At generation time the right-hand context **doesn't exist yet**, so the bidirectional attention has nothing to look at on that side, a situation the model never saw in training.

**Its architecture doesn't support it efficiently.**
- It is an **encoder only**: it maps $n$ input vectors to $n$ contextual output vectors of the same length. There is no decoder producing an open-ended output sequence.
- Every new token would change the representation of all earlier tokens (they can attend to it), so the whole sequence would need re-encoding at each step.

**What it is good at instead:** producing **contextualised representations** of a given text, used with small heads for classification, tagging, extractive question answering (pointing to a span) and retrieval.

So the slides say bidirectional encoders produce an encoding for each input token but **generally aren't used to produce running text by decoding or sampling**."""),

("c", "Classification head vs tagging head", "mlm/cls-head-vs-token-head", "24-29",
 "When fine-tuning BERT, how does a sequence classification head differ from a sequence labelling head?",
 r"""Both add a small classifier on top of the pretrained encoder; they differ in **which output vectors** they use and **how many decisions** they make.

**Sequence classification** (sentiment, topic, NLI)
- Input to the head: **one vector**, $\mathbf{z}_{CLS}$, the final output of the [CLS] token.
- Weights: $W_C \in \mathbb{R}^{c \times d_h}$, with $c$ the number of classes.
- Output: **one** distribution $\text{softmax}(W_C \mathbf{z}_{CLS})$ for the whole input.
- Loss: one cross-entropy per sequence.

**Sequence labelling** (POS tagging, NER)
- Input to the head: **every token's** output vector $\mathbf{z}_i$.
- Weights: $W_K \in \mathbb{R}^{k \times d_h}$, with $k$ the number of tags, **shared across positions**.
- Output: **one distribution per token**, $\text{softmax}(W_K \mathbf{z}_i)$; take the argmax tag for each.
- Loss: cross-entropy averaged over tokens.

| | Classification | Labelling |
|---|---|---|
| Vectors used | $\mathbf{z}_{CLS}$ | all $\mathbf{z}_i$ |
| Decisions | 1 per input | 1 per token |
| Example | 3-way sentiment: $3 \times 768$ | 17 POS tags: $17 \times 768$ |

In both cases training uses labelled data and cross-entropy, and the pretrained layers can be frozen or lightly updated."""),

("e", "Why only sampled tokens count in the MLM loss", "mlm/sampled-only-loss", "14, 17",
 "In masked language modelling, all tokens go through the model. Why do only the sampled tokens contribute to the loss?",
 r"""**For unsampled tokens the task would be trivial.** In a bidirectional encoder, every position can attend to **itself**. If the model had to predict an unchanged, unsampled token, it could simply **copy its own input** through attention and the residual connections. The loss would teach nothing about language.

**Sampled tokens are hidden or unreliable.**
- For the 80% replaced with [MASK], the identity is **truly hidden**: it must be inferred from the surrounding words.
- For the 10% replaced with a random word, the visible token is **wrong**: the model must notice this from context.
- For the 10% left unchanged, the model doesn't know which positions are unchanged, so it must still check the word against the context rather than copy it blindly.

So the loss is computed only on the set $M$ of sampled tokens:

$$L_{MLM} = -\frac{1}{|M|}\sum_{i \in M}\log P(x_i \mid \mathbf{z}_i)$$

**The other tokens still matter:** they provide the **context** through self-attention. Every token participates in computing representations; only the sampled ones are used as prediction targets.

**Trade-off:** with about 15% of tokens sampled, each sequence gives fewer training signals than in causal LM training."""),

("e", "Choosing an encoder for a classification project", "mlm/choose-encoder", "9-10, 23-27",
 "I need to classify Arabic and English student questions by chapter. Would BERT or XLM-RoBERTa be a better choice, and how would I fine-tune it?",
 r"""**Model choice:**
- The **original BERT** has an **English-only** vocabulary of 30,000 subword tokens. Arabic text would be broken into poor or unknown pieces, so it is a bad fit.
- **XLM-RoBERTa** was trained on about 300 billion tokens in **100 languages**, with a **250,000-token** multilingual vocabulary. It handles Arabic and English in the same model, so it fits mixed-language questions.
- Trade-off: XLM-R large has about **550M parameters** vs about 100M for BERT, so it is slower and needs more memory (a smaller "base" version exists).

**Fine-tuning plan (sequence classification):**
1. Collect labelled data: questions with their chapter labels (e.g. 14 classes).
2. Tokenise with the model's tokenizer; questions are short, far below the 512-token limit.
3. Add a classifier head on the [CLS]-position vector: $W_C \in \mathbb{R}^{14 \times d_h}$, followed by a softmax.
4. Train with cross-entropy. Start by updating the head and the **final few layers**, which the slides note usually gives reasonable performance with minimal changes.
5. Evaluate on held-out questions with accuracy and per-class F1.

Questions that are written in a mix of Arabic and English in one sentence are well handled by a single multilingual subword vocabulary."""),

("c", "MLM objective vs NSP objective", "mlm/mlm-vs-nsp", "13-21",
 "Compare BERT's two pretraining objectives, MLM and NSP.",
 r"""**Masked Language Modelling (MLM)**
- **What is predicted:** the original identity of **sampled tokens** (15%; 80% [MASK], 10% random, 10% unchanged).
- **Output used:** the final vector $\mathbf{z}_i$ of each sampled token, through $W_V \in \mathbb{R}^{|V| \times d_h}$ and a softmax over the vocabulary.
- **Loss:** average cross-entropy over sampled tokens.
- **Knowledge learned:** **word-level** contextual representations: meaning, syntax, word sense.

**Next Sentence Prediction (NSP)**
- **What is predicted:** whether segment B **really follows** segment A (50% true pairs, 50% random).
- **Output used:** $\mathbf{z}_{CLS}$, through $W_{NSP} \in \mathbb{R}^{2 \times d_h}$ and a softmax over 2 classes.
- **Loss:** cross-entropy for each pair.
- **Knowledge targeted:** **sentence-pair** relations, useful for paraphrase, entailment and coherence tasks.

| | MLM | NSP |
|---|---|---|
| Unit | token | sentence pair |
| Classes | $|V|$ | 2 |
| Vector used | $\mathbf{z}_i$ (sampled) | $\mathbf{z}_{CLS}$ |
| Kept in later models | yes | dropped in RoBERTa |

In BERT the two losses are **combined**. RoBERTa showed that MLM alone, with more data and longer training, works at least as well."""),

("e", "Size of BERT's MLM output layer", "mlm/mlm-head-size", "9, 16",
 "In BERT-base, how many parameters does the masked-LM output matrix W_V have, and how does that compare with a 3-class classification head?",
 r"""**MLM output layer:** for each masked position, $\mathbf{y}_i = \text{softmax}(W_V \mathbf{z}_i)$ with $W_V \in \mathbb{R}^{|V| \times d_h}$.

For BERT-base, $|V| = 30{,}000$ subword tokens and $d_h = 768$:

$$30{,}000 \times 768 = 23{,}040{,}000 \approx 23 \text{ million parameters}$$

(plus 30,000 biases if a bias is used). That is close to a **quarter** of BERT's roughly 100 million parameters.

**In practice**, $W_V$ is usually **tied** to the input embedding matrix (also $30{,}000 \times 768$), so these weights are shared rather than added.

**3-class classification head:** $W_C \in \mathbb{R}^{3 \times 768}$:

$$3 \times 768 = 2{,}304 \text{ parameters}$$

**Comparison:** the fine-tuning head is about **10,000 times smaller** than the MLM output layer. The MLM head is only needed for **pretraining**: for fine-tuning it is discarded and replaced by the small task head on $\mathbf{z}_{CLS}$.

**For XLM-RoBERTa** ($|V| = 250{,}000$, $d_h = 1024$), the same matrix would have $256$ million entries, which shows how a large multilingual vocabulary dominates the model's size."""),

]

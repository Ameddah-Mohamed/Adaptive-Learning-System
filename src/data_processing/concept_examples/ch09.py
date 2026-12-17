"""Chapter 9 (The transformer) concept examples."""

CHAPTER = 9
PREFIX = "CONCEPT-TRF"
SOURCE = "Chapter 09_The Transformer (slides)"

TRAIN = [
("e", "Overview of the transformer", "trf/overview", "3, 8-9",
 "What are the main components of a transformer language model?",
 r"""The transformer is the standard architecture for large language models. A left-to-right (causal) transformer LM has **three major components**:

**1. Input encoding.** Each input token becomes a vector using
- an **embedding matrix** $E$ (token embeddings), and
- a mechanism for encoding **token position**.

**2. Columns of transformer blocks.** For each input position $i$ there is a column of stacked blocks (from 12 to 96 or more). Each block is a multilayer network containing
- a **multi-head (self-)attention** layer,
- a **feedforward** network,
- **layer normalisation** (and residual connections).

The blocks map an entire context window of input vectors $(\mathbf{x}_1, \dots, \mathbf{x}_n)$ to output vectors $(\mathbf{h}_1, \dots, \mathbf{h}_n)$ **of the same length**.

**3. A language-modelling head** on top of each column. It takes the output of the final block, multiplies it by an **unembedding matrix**, and applies a **softmax over the vocabulary** to predict the next token.

The key ingredient is **self-attention**: a way to build a contextual representation of each token by attending to, and integrating information from, the surrounding tokens."""),

("c", "Static vs contextual embeddings", "trf/static-vs-contextual", "10-13",
 "Why aren't static embeddings like word2vec enough? What is a contextual embedding?",
 r"""**Static embeddings** give each word **one fixed vector**, whatever its context.

Compare:
1. *The chicken didn't cross the road because **it** was too tired.*
2. *The chicken didn't cross the road because **it** was too wide.*

A static vector for *it* can at best encode "a pronoun used for animals and inanimate things". But in sentence 1, *it* means **the chicken**; in sentence 2, **the road**. The word's meaning depends on context, and a static vector can't show that.

**Contextual embeddings** give each word a **different vector in each context**, expressing its meaning given the surrounding words. The vector for *it* in sentence 1 should be close to *chicken*; in sentence 2, close to *road*.

| | Static (word2vec, GloVe) | Contextual (transformer) |
|---|---|---|
| Vectors per word type | 1 | one per occurrence |
| *bank* (river vs money) | same vector | different vectors |
| How computed | lookup table | a network reading the whole context |

**How to compute them:** with **attention**. At each layer, a token's representation is updated by integrating information from the relevant neighbouring tokens."""),

("e", "Attention: intuition and definition", "trf/attention-intuition", "14-17",
 "What is the intuition behind attention, and how is it defined formally?",
 r"""**The observation:** the words that determine a word's meaning in context can be **far away**:
- *The chicken didn't cross the road because **it** was too tired*: *it* depends on *chicken*.
- *The **keys** to the cabinet **are** on the table*: *are* agrees with *keys*, not with the closer *cabinet*.

**The intuition:** build up a word's contextual embedding by **selectively integrating information from all the neighbouring words**. A word "**attends to**" some neighbours more than others. When computing *it*, the model should attend strongly to *chicken*.

**Layer by layer:** at each layer, the representation of token $i$ combines **information about $i$ from the previous layer** with **information about neighbouring tokens**. Representations become richer and more contextual as they go up the stack.

**Formal definition:** attention is a mechanism that computes the embedding for a token by selectively attending to and integrating information from surrounding tokens (at the previous layer). More formally, it is **a method for computing a weighted sum of vectors**, where the weights express how relevant each vector is to the current token.

In a causal language model, a token can attend only to itself and the tokens **before** it."""),

("e", "Simplified self-attention", "trf/simplified-attention", "18-19",
 "What is the simplified version of attention that just uses dot products between the input vectors?",
 r"""Given token embeddings $\mathbf{x}_1, \mathbf{x}_2, \dots, \mathbf{x}_i$, produce for position $i$ an output $\mathbf{a}_i$ that is a **weighted sum of the vectors up to $i$**, weighted by their **similarity to $\mathbf{x}_i$**.

**1. Score** each preceding token (and $\mathbf{x}_i$ itself) by its dot product with $\mathbf{x}_i$:

$$\text{score}(\mathbf{x}_i, \mathbf{x}_j) = \mathbf{x}_i \cdot \mathbf{x}_j$$

**2. Normalise** the scores with a softmax over $j \le i$:

$$\alpha_{ij} = \text{softmax}(\text{score}(\mathbf{x}_i, \mathbf{x}_j)) \quad \forall j \le i$$

**3. Weighted sum:**

$$\mathbf{a}_i = \sum_{j \le i} \alpha_{ij}\, \mathbf{x}_j$$

**Attention is left to right:** the sums run only over $j \le i$, so a token never uses information from tokens after it. That is what makes it usable for language modelling.

**Limitation:** each vector $\mathbf{x}_j$ is used in three different roles: to be compared as the current token, to be compared as a previous token, and to be summed. Real attention heads give each role its **own learned projection**: queries, keys and values."""),

("e", "Queries, keys and values", "trf/qkv", "20-23",
 "What are the query, key and value vectors in attention, and why do we need three of them?",
 r"""In attention, each input vector $\mathbf{x}_i$ plays **three separate roles**:

- **Query:** as the **current element**, being compared to the preceding inputs. "What am I looking for?"
- **Key:** as a **preceding input**, being compared to the current element to determine a similarity. "What do I offer to be matched against?"
- **Value:** the content of a preceding element that **gets weighted and summed**. "What information do I pass on if selected?"

Each role gets its **own learned projection matrix**:

$$\mathbf{q}_i = \mathbf{x}_i W^Q, \qquad \mathbf{k}_i = \mathbf{x}_i W^K, \qquad \mathbf{v}_i = \mathbf{x}_i W^V$$

Then:
- similarity between the current element $i$ and a prior element $j$ is the dot product $\mathbf{q}_i \cdot \mathbf{k}_j$,
- instead of summing the raw $\mathbf{x}_j$, we sum the **values** $\mathbf{v}_j$.

**Why three:** using $\mathbf{x}$ directly forces one vector to serve all purposes. With separate projections, the model can learn that what makes a token *relevant* (its key) differs from what it should *contribute* (its value), and from what the current token is *searching for* (its query). For *it*, the query might look for "an animate noun earlier in the sentence"."""),

("e", "Equations of one attention head", "trf/attention-head", "24-25",
 "What are the complete equations for one causal self-attention head?",
 r"""For the current position $i$ and each prior position $j \le i$:

**1. Projections:**

$$\mathbf{q}_i = \mathbf{x}_i W^Q, \qquad \mathbf{k}_j = \mathbf{x}_j W^K, \qquad \mathbf{v}_j = \mathbf{x}_j W^V$$

**2. Scaled dot-product scores:**

$$\text{score}(\mathbf{x}_i, \mathbf{x}_j) = \frac{\mathbf{q}_i \cdot \mathbf{k}_j}{\sqrt{d_k}}$$

**3. Attention weights** (softmax over the allowed positions):

$$\alpha_{ij} = \text{softmax}(\text{score}(\mathbf{x}_i, \mathbf{x}_j)) \quad \forall j \le i$$

**4. Output:** weighted sum of the values:

$$\mathbf{a}_i = \sum_{j \le i} \alpha_{ij}\, \mathbf{v}_j$$

**Example (computing $\mathbf{a}_3$):** form $\mathbf{q}_3$; compare it with $\mathbf{k}_1, \mathbf{k}_2, \mathbf{k}_3$; scale by $\sqrt{d_k}$; softmax to get $\alpha_{31}, \alpha_{32}, \alpha_{33}$; output $\mathbf{a}_3 = \alpha_{31}\mathbf{v}_1 + \alpha_{32}\mathbf{v}_2 + \alpha_{33}\mathbf{v}_3$.

**Shapes:** $\mathbf{x}$ is $[1 \times d]$; $W^Q$ and $W^K$ are $[d \times d_k]$; $W^V$ is $[d \times d_v]$. So $\mathbf{a}_i$ has dimension $d_v$."""),

("e", "Why attention scores are scaled by the square root of d_k", "trf/scaling", "24, 29, 68",
 "Why do we divide the attention score q·k by the square root of d_k?",
 r"""$$\text{score}(\mathbf{x}_i, \mathbf{x}_j) = \frac{\mathbf{q}_i \cdot \mathbf{k}_j}{\sqrt{d_k}}$$

**The problem:** a dot product sums $d_k$ products, $\mathbf{q} \cdot \mathbf{k} = \sum_{m=1}^{d_k} q_m k_m$. If the components are roughly independent with mean 0 and variance 1, the dot product has **variance $d_k$**, so its typical size grows like $\sqrt{d_k}$. With $d_k = 64$, scores of ±8 or more are common.

**Why large scores are harmful:** the softmax exponentiates them. With large differences between scores, the softmax becomes **extremely peaked**: almost all the weight goes to one position. In that saturated region its **gradients are tiny**, so learning becomes slow and unstable.

**The fix:** divide by $\sqrt{d_k}$. This brings the variance back to about 1, whatever the head size, so the softmax stays in a range where it gives useful gradients and can spread attention over several tokens.

**About $d_k$:** it is a **hyperparameter**, fixed before training and usually smaller than the model dimension $d$. For example, with $d = 512$ and 8 heads, $d_k = 64$. Larger $d_k$ means larger matrices and more computation."""),

("e", "How the attention matrices are learned", "trf/learning-qkv", "26-30",
 "How are the matrices W^Q, W^K and W^V learned?",
 r"""They are **ordinary learnable parameters**, learned during training by **backpropagation**, like every other weight in the network.

**The process:**
1. **Forward pass:** compute queries, keys and values from the embeddings, the attention weights $\text{softmax}(\mathbf{q}_i \cdot \mathbf{k}_j / \sqrt{d_k})$, and the outputs (weighted sums of values). Continue through the rest of the network to the prediction.
2. **Loss:** typically **cross-entropy**. For language modelling, it is the negative log probability of the actual next token.
3. **Backward pass:** compute the gradients of the loss with respect to all parameters, including $\frac{\partial L}{\partial W^Q}$, $\frac{\partial L}{\partial W^K}$, $\frac{\partial L}{\partial W^V}$.
4. **Update** with stochastic gradient descent or a variant such as **Adam**: $W^Q \leftarrow W^Q - \eta \frac{\partial L}{\partial W^Q}$, and likewise for $W^K$ and $W^V$.

**What they learn:** nobody tells the model which tokens to attend to. The projections end up making queries and keys **align** for pairs of tokens where attending helps reduce the loss, such as a pronoun and its antecedent, or a verb and its subject.

For language models, the training labels come from the text itself (the next token), so training is **self-supervised**."""),

("e", "Multi-head attention", "trf/multi-head", "31, 33, 67",
 "What is multi-head attention and how are the heads combined?",
 r"""Instead of one attention head, a transformer layer has **$h$ heads**, each with **its own** query, key and value matrices. For head $c$ ($1 \le c \le h$):

$$\mathbf{q}^c_i = \mathbf{x}_i W^{Qc}, \qquad \mathbf{k}^c_j = \mathbf{x}_j W^{Kc}, \qquad \mathbf{v}^c_j = \mathbf{x}_j W^{Vc}$$

$$\alpha^c_{ij} = \text{softmax}\left(\frac{\mathbf{q}^c_i \cdot \mathbf{k}^c_j}{\sqrt{d_k}}\right) \quad \forall j \le i, \qquad \text{head}^c_i = \sum_{j \le i} \alpha^c_{ij}\, \mathbf{v}^c_j$$

**Combining the heads:** **concatenate** their outputs and apply an output projection $W^O$:

$$\mathbf{a}_i = (\text{head}^1 \oplus \text{head}^2 \oplus \dots \oplus \text{head}^h)\, W^O$$

**Dimensions:** each head outputs $d_v$ values, so the concatenation has $h \cdot d_v$ dimensions. $W^O$ has shape $[h d_v \times d]$ and **projects back down to the model dimension $d$**, so the output can be added to the residual stream.

**Why it helps:** each head computes its own attention pattern, so different heads can capture **different relationships** at the same time. The concatenation and $W^O$ let the model combine their distinct insights."""),

("e", "Why use several attention heads", "trf/why-multi-head", "32",
 "Why do transformers use multiple attention heads instead of one big one?",
 r"""Because **each head can learn to attend for a different purpose**. A single head produces one set of attention weights per token, i.e. one way of deciding what is relevant. Language involves many relationships at once.

The slides' examples of what different heads might learn:
- **Local dependencies:** attend to nearby words, e.g. an adjective and its noun.
- **Long-range dependencies:** relationships between tokens far apart, e.g. a verb agreeing with a distant subject (*the keys to the cabinet ... are*).
- **Syntax or semantics:** grammatical relations (subject, object) or meaning-related patterns.
- **Word alignment** across phrases or languages, e.g. in translation.

**Why not one large head?** One softmax per token must spread a **single** distribution over the context. If it focuses on the subject, it can't focus on the previous word at the same time. With $h$ heads, the token gets $h$ independent distributions.

**Cost:** each head usually works in a smaller dimension ($d_k = d/h$, e.g. 64 for $d = 512$, $h = 8$), so multi-head attention costs about the same as a single full-size head.

These roles are **not assigned**: they emerge from training, and in practice heads are often only partly interpretable."""),

("e", "Inside the transformer block", "trf/block-components", "36, 41-42",
 "What layers make up a transformer block?",
 r"""A transformer block contains four kinds of component:

1. **A self-attention layer** (multi-head): the core of the block, and the only part that combines information **across tokens**.
2. **A feedforward layer**: a 2-layer network applied to each token separately, adding non-linearity.
3. **Residual connections**: the input of each sublayer is **added** to its output.
4. **Layer normalisation** ("layer norm"): keeps the vectors in a stable range.

**A transformer is a stack of these blocks.** All the vectors throughout the stack have the **same dimensionality $d$** (the model dimension). That is what allows the blocks to be stacked: the output of one block is a valid input to the next, and every component can add its output to the residual stream.

**Per token:** for a single position $i$, the block maps an input vector $\mathbf{x}_i$ (shape $[1 \times d]$) to an output vector $\mathbf{h}_i$ (shape $[1 \times d]$). Across a sequence, it maps $N$ inputs to $N$ outputs.

Large models simply stack many more blocks (dozens) with larger $d$ and more heads."""),

("e", "The residual stream", "trf/residual-stream", "37-38",
 "What is the residual stream view of a transformer block?",
 r"""The **residual stream** view treats the processing of one token $i$ as a **single stream of $d$-dimensional vectors** flowing up through the layers.

- The stream **starts with the original input vector** $\mathbf{x}_i$ (token embedding + position embedding).
- Each component **reads its input from the stream** and **adds its output back into the stream**.

**Within one block (as described on the slides):**
1. The vector for token $i$ passes through a **layer norm** and the **attention** layer.
2. The result is **added back** into the stream, i.e. to the original $\mathbf{x}_i$.
3. This summed vector passes through another **layer norm** and the **feedforward** layer.
4. That output is **added back** into the stream.
5. The result is $\mathbf{h}_i$, the block's output for token $i$, which starts the stream for the next block.

**Why it matters:**
- Each component makes an **additive update**, so information from lower layers is preserved unless explicitly changed.
- The addition gives gradients a **direct path** back to early layers, which makes deep stacks trainable.

In earlier descriptions, the same additions were called **residual connections**."""),

("e", "The feedforward layer in a transformer", "trf/ffn", "39",
 "What does the feedforward layer in a transformer block do, and how big is it?",
 r"""$$\text{FFN}(\mathbf{x}_i) = \text{ReLU}(\mathbf{x}_i W_1 + \mathbf{b}_1)\, W_2 + \mathbf{b}_2$$

- A **fully connected 2-layer network** with one hidden layer.
- **Why it is needed:** attention outputs are weighted sums of value vectors, which are linear operations apart from the softmax weights. The FFN adds **non-linearity**, letting the model transform each token's representation in complex ways.
- **Weights are shared across positions** within a layer: the same $W_1$, $W_2$ are applied to every token independently. They **differ from layer to layer**.
- **The hidden layer is wider than the model:** its dimension $d_{ff}$ is commonly larger than $d$. In the original transformer, $d = 512$ and $d_{ff} = 2048$.

**Shapes:** $W_1$ is $[d \times d_{ff}]$, $W_2$ is $[d_{ff} \times d]$. The output is back in dimension $d$, so it can be added to the residual stream.

**Size:** with $d = 512$ and $d_{ff} = 2048$, the FFN has about $2 \times 512 \times 2048 \approx 2.1$ million weights, twice the roughly $4d^2 \approx 1$ million of the attention projections. A large share of a transformer's parameters sit in these FFN layers."""),

("e", "Layer normalisation", "trf/layer-norm", "40",
 "How does layer normalisation work in a transformer?",
 r"""Layer norm normalises **a single vector** (one token's hidden representation) so that its components have **mean 0 and standard deviation 1**, then rescales it with learned parameters.

For a vector $\mathbf{x}$ of dimension $d$:

$$\mu = \frac{1}{d} \sum_{i=1}^{d} x_i, \qquad \sigma = \sqrt{\frac{1}{d} \sum_{i=1}^{d} (x_i - \mu)^2}$$

$$\hat{\mathbf{x}} = \frac{\mathbf{x} - \mu}{\sigma}$$

$$\text{LayerNorm}(\mathbf{x}) = \gamma\, \frac{\mathbf{x} - \mu}{\sigma} + \beta$$

where $\gamma$ (gain) and $\beta$ (offset) are **two learnable parameter vectors**. They let the network undo or adjust the normalisation where useful. (In practice a small $\epsilon$ is added to $\sigma$ to avoid division by zero.)

**Notes:**
- The statistics are computed **over the $d$ dimensions of one token's vector**, not over a batch, so the result doesn't depend on the other examples or tokens.
- In a transformer block, the vector is normalised **twice**: around the attention sublayer and around the feedforward sublayer.

**Why:** keeping activations in a consistent range across many stacked layers makes training **more stable and faster**."""),

("c", "Post-norm vs pre-norm transformer blocks", "trf/post-vs-pre-norm", "38, 55",
 "Where does layer norm go in a transformer block? The slides seem to show it in two different places.",
 r"""There are two common arrangements, and the slides show both.

**Post-norm** (original 2017 transformer; the equations on slide 55): normalise **after** adding the residual.

$$\mathbf{O} = \text{LayerNorm}(\mathbf{X} + \text{MultiHeadAttention}(\mathbf{X}))$$

$$\mathbf{H} = \text{LayerNorm}(\mathbf{O} + \text{FFN}(\mathbf{O}))$$

**Pre-norm** (most modern LLMs; the residual-stream description on slide 38): normalise the **input of each sublayer**, and add the sublayer's output to the un-normalised stream.

$$\mathbf{T} = \mathbf{X} + \text{MultiHeadAttention}(\text{LayerNorm}(\mathbf{X}))$$

$$\mathbf{H} = \mathbf{T} + \text{FFN}(\text{LayerNorm}(\mathbf{T}))$$

| | Post-norm | Pre-norm |
|---|---|---|
| Residual path | passes through every LayerNorm | **clean**: pure additions from input to output |
| Training deep stacks | harder; needs learning-rate warm-up | more stable |
| Used in | original transformer, BERT | GPT-2 onwards, most LLMs |

(The step-by-step version on slide 55 writes $T^5 = T^4 + T^3$; in the post-norm formula above, the residual added around the FFN is $\mathbf{O}$, which is the $T^3$ there, so they agree.)

Both contain the same components. Pre-norm is usually preferred because the uninterrupted residual stream gives gradients a direct path through very deep models."""),

("e", "Parallel attention with matrices", "trf/parallel-attention", "45-48",
 "How is self-attention computed for all tokens at once using matrices?",
 r"""The attention computation for each token is **independent** of the computation for the other tokens (given the previous layer), and so is the rest of the block. So the whole sequence can be processed **in parallel** with matrix multiplications.

**1. Pack the inputs.** Put the $N$ token vectors as rows of $X$, shape $[N \times d]$. ($N$ can be 1K to 32K tokens or more.)

**2. Project all tokens at once:**

$$Q = XW^Q, \qquad K = XW^K, \qquad V = XW^V$$

**3. All scores in one product:** $QK^{\top}$ has shape $[N \times N]$. Entry $(i, j)$ is $\mathbf{q}_i \cdot \mathbf{k}_j$.

**4. Scale, mask, softmax, weight:**

$$A = \text{softmax}\left(\text{mask}\left(\frac{QK^{\top}}{\sqrt{d_k}}\right)\right) V$$

The softmax is applied **row by row**. $A$ has shape $[N \times d_v]$: one attention output per token.

The entire self-attention step for one head over the whole sequence reduces to this single formula. That is the main practical advantage over RNNs: during training, all positions are computed **simultaneously** on a GPU instead of one after another."""),

("e", "Causal masking", "trf/masking", "49-50",
 "What does the mask do in causal self-attention, and why is it implemented with minus infinity?",
 r"""**The problem:** $QK^{\top}$ contains a score for **every query with every key**, including keys of tokens that come **after** the query. For a language model, that would let position $i$ see the word it is supposed to predict. Guessing the next word is easy if you already know it.

**The mask:** set every entry in the **upper triangle** (key position $j >$ query position $i$) to $-\infty$ **before** the softmax:

| | $k_1$ | $k_2$ | $k_3$ | $k_4$ |
|---|---|---|---|---|
| $q_1$ | $q_1 \cdot k_1$ | $-\infty$ | $-\infty$ | $-\infty$ |
| $q_2$ | $q_2 \cdot k_1$ | $q_2 \cdot k_2$ | $-\infty$ | $-\infty$ |
| $q_3$ | $q_3 \cdot k_1$ | $q_3 \cdot k_2$ | $q_3 \cdot k_3$ | $-\infty$ |
| $q_4$ | $q_4 \cdot k_1$ | $q_4 \cdot k_2$ | $q_4 \cdot k_3$ | $q_4 \cdot k_4$ |

**Why $-\infty$:** $e^{-\infty} = 0$, so the softmax gives those positions **exactly zero weight**, and the remaining weights of each row still **sum to 1**. Setting the scores to 0 instead would not work: $e^0 = 1$, so future tokens would still get weight.

**Result:** row $i$ attends only to positions $1..i$. This is what keeps parallel training equivalent to left-to-right processing, and lets every position be trained at once."""),

("e", "Quadratic cost of attention", "trf/quadratic", "51",
 "Why is attention said to be quadratic in the input length, and what does that imply?",
 r"""The score matrix $QK^{\top}$ has **one entry for every pair of tokens**: for a sequence of $N$ tokens it is $N \times N$.

- Computing it takes on the order of $N^2 d_k$ operations.
- Storing it (and the softmax of it) takes $N^2$ memory per head per layer.

So **doubling the input length quadruples** the cost of attention.

| $N$ | entries in $QK^{\top}$ |
|---|---|
| 1,000 | 1 million |
| 4,000 | 16 million |
| 32,000 | about 1 billion |

**Implication:** attention over **very long documents**, such as entire novels, is **expensive**. This limits the **context window** of a transformer.

By contrast, the feedforward layers and the projections cost only **linearly** in $N$, since each token is processed independently.

**Nonetheless,** modern LLMs manage to use quite long contexts: thousands to tens of thousands of tokens, or more, thanks to efficient implementations and variants of attention designed to reduce this cost."""),

("e", "Multi-head attention in parallel", "trf/multi-head-parallel", "53-55",
 "With matrices, how is multi-head attention computed for the whole sequence, and what are the shapes?",
 r"""**For each head $i$**, with its own projection matrices:

$$Q^i = XW^{Qi}, \qquad K^i = XW^{Ki}, \qquad V^i = XW^{Vi}$$

$$\text{head}_i = \text{softmax}\left(\text{mask}\left(\frac{Q^i K^{i\top}}{\sqrt{d_k}}\right)\right) V^i$$

**Combine the heads:**

$$\text{MultiHeadAttention}(X) = (\text{head}_1 \oplus \text{head}_2 \oplus \dots \oplus \text{head}_h)\, W^O$$

**Shapes**, with $N$ tokens, model dimension $d$ and $h$ heads:

| Matrix | Shape |
|---|---|
| $X$ | $N \times d$ |
| $W^{Qi}$, $W^{Ki}$ | $d \times d_k$ |
| $W^{Vi}$ | $d \times d_v$ |
| $\text{head}_i$ | $N \times d_v$ |
| concatenation of $h$ heads | $N \times h d_v$ |
| $W^O$ | $h d_v \times d$ |
| output $A$ | $N \times d$ |

The final projection $W^O$ **reshapes back to dimension $d$**, so the output can be added to the residual stream and passed to the feedforward layer. The FFN is then applied **in parallel to each of the $N$ token vectors**."""),

("e", "Token embeddings in a transformer", "trf/token-embeddings", "57-58",
 "How are input tokens turned into vectors at the bottom of a transformer?",
 r"""The input matrix $X$ (shape $[N \times d]$) has one vector per token in the context. Each vector is the **sum of two embeddings**: a **token embedding** and a **positional embedding**.

**Token embeddings** come from an embedding matrix $E$ of shape $[|V| \times d]$: one row per token in the vocabulary, each a $d$-dimensional row vector.

**Example** with the string "Thanks for all the":
1. **Tokenise** it (e.g. with BPE) and convert to vocabulary indices: $w = [5, 4000, 10532, 2224]$.
2. **Select the corresponding rows** of $E$: rows 5, 4000, 10532 and 2224. Each row is that token's embedding.

Equivalently, represent each token as a **one-hot** vector and multiply it by $E$; this selects the same row. Real implementations just index.

**Notes:**
- $E$ is **learned** with the rest of the model.
- The units are **subword tokens**, not words, so the vocabulary is fixed (e.g. 50,000 entries) and any string can be encoded.
- The same $E$ is often reused, transposed, in the **language-modelling head** (weight tying)."""),

("e", "Absolute position embeddings", "trf/absolute-position", "59-60",
 "Why does a transformer need position embeddings, and how do learned absolute position embeddings work?",
 r"""**Why:** self-attention is a weighted sum over the context. Without extra information, it treats the input as a **set**: "dog bites man" and "man bites dog" would give the same attention computations. Order must be added explicitly.

**Learned absolute position embeddings** (the simplest method):
- Create a position embedding matrix $E_{pos}$ with **one row per position**, up to a maximum length $N$: shape $[N \times d]$. (The slide writes $[1 \times N]$, but each position needs a $d$-dimensional vector to be added to a token embedding.)
- Start with **random** embeddings, one for each integer up to the maximum length. Just as there is an embedding for the token *fish*, there is one for position 3 and one for position 17.
- They are **learned** along with all other parameters during training.

**Composite input embedding:** for each input token, **add** its token embedding and the embedding of its position:

$$\mathbf{x}_i = E[w_i] + E_{pos}[i]$$

The resulting vector carries both **what** the token is and **where** it is. Since every block keeps dimension $d$, this information travels up the residual stream."""),

("c", "Learned vs sinusoidal position embeddings", "trf/learned-vs-sinusoidal", "61",
 "What is the drawback of learned absolute position embeddings, and how do sinusoidal position encodings differ?",
 r"""**Learned absolute position embeddings**
- One trainable vector per position, up to a maximum length.
- **Problem:** there are plenty of training examples for the **initial** positions, since every sequence has a position 1, 2, 3..., but **fewer for positions near the length limit**. Those embeddings may be **poorly trained and generalise badly** at test time.
- Positions beyond the maximum length have no embedding at all.
- Nothing tells the model that position 4 is "closer" to 5 than to 17; it must learn that.

**Sinusoidal (static) position encodings** (original transformer)
- A **fixed function**, not learned, maps each integer position to a real-valued vector.
- It uses **sine and cosine functions with different frequencies** in different dimensions.
- It captures **relationships between positions**: nearby positions get similar vectors, so position 4 is more closely related to 5 than to 17.
- It is defined for any position, including ones longer than those seen in training.

| | Learned | Sinusoidal |
|---|---|---|
| Parameters | $N_{max} \times d$ | none |
| Rare far positions | poorly trained | same quality as any other |
| Relation between positions | must be learned | built in |

More complex methods encode **relative** position instead of absolute position."""),

("e", "The language modelling head", "trf/lm-head", "62-64",
 "How does the language modelling head turn the final transformer output into next-word probabilities?",
 r"""**Job:** take the output of the **final transformer layer** at the **last token** $N$ and predict the token at position $N+1$.

**1. Unembedding.** A linear layer projects $\mathbf{h}^L_N$ (shape $[1 \times d]$) to a **logit vector** $\mathbf{u}$, one score per vocabulary entry (shape $[1 \times |V|]$). With weight tying, this layer is the transpose of the embedding matrix:

$$\mathbf{u} = \mathbf{h}^L_N\, E^{\top}$$

**2. Softmax** turns the logits into a probability distribution over the vocabulary:

$$\mathbf{y} = \text{softmax}(\mathbf{u})$$

$\mathbf{y}[k]$ is the probability that the next token is vocabulary item $k$.

**The context:** for a transformer LM, the conditioning context is everything in the **context window**, which can be large: 2K, 4K, even 32K tokens or more for very large models. Compare an N-gram model's $N-1$ words.

**During training,** the head is applied at **every** position $i$, predicting token $i+1$ from $\mathbf{h}^L_i$. All positions are trained in parallel, with causal masking guaranteeing that each one sees only earlier tokens."""),

("e", "Weight tying", "trf/weight-tying", "63",
 "What is weight tying in a transformer language model?",
 r"""**Weight tying** means using **the same weights for two different matrices**: the input **embedding matrix** $E$ and the output **unembedding** layer of the language-modelling head.

- **Embedding:** $E$ has shape $[|V| \times d]$ and maps a token to a $d$-dimensional vector (row lookup).
- **Unembedding:** maps a $d$-dimensional vector to $|V|$ scores. With tying, it is simply $E^{\top}$, of shape $[d \times |V|]$:

$$\mathbf{u} = \mathbf{h}^L_N\, E^{\top}$$

So the logit for token $k$ is the **dot product** between the final hidden state and token $k$'s own embedding. The model predicts tokens whose embeddings are **similar** to its output vector.

**During training,** $E$ is optimised to be good at **both** mappings at once: representing input tokens, and scoring output tokens.

**Why do it:**
- **Saves parameters:** $|V| \times d$ is huge. With $|V| = 50{,}000$ and $d = 768$, that is about 38 million weights saved.
- **Consistency:** a token's input and output representations live in the same space.
- It often **improves** language-model quality, especially for less frequent tokens."""),

("c", "RNNs vs transformers", "trf/rnn-vs-transformer", "6, 45, 51",
 "What are the main differences between RNNs and transformers for language modelling?",
 r"""**RNN / LSTM**
- Processes tokens **one at a time**; context is carried in a **hidden state** passed from step to step.
- Distant information must survive many state updates, so it tends to fade (vanishing gradients), even with LSTMs.
- **Sequential**: step $t$ needs step $t-1$, so training can't be parallelised across positions.
- Cost per token is constant, so the total is **linear** in the sequence length.

**Transformer**
- Every token **attends directly** to every earlier token through self-attention. The path between any two positions is a **single step**.
- Long-range dependencies (pronoun and antecedent, verb and distant subject) are easy to capture.
- All positions are computed **in parallel** with matrix multiplications and causal masking, which makes training on huge corpora feasible.
- Attention cost is **quadratic** in the context length, which limits the context window.

| | RNN | Transformer |
|---|---|---|
| Access to distant tokens | indirect, through the state | direct, by attention |
| Parallel training over positions | no | yes |
| Cost in sequence length | linear | quadratic (attention) |
| Order information | built into processing | added with position embeddings |

The 2017 transformer paper showed that self-attention could **replace recurrence**, offering better scalability and performance. It became the foundation of modern LLMs."""),

("e", "Choosing d_k", "trf/choosing-dk", "68",
 "How is the key dimension d_k chosen in a transformer?",
 r"""$d_k$, the dimension of the query and key vectors (and usually of the values, $d_v$), is a **hyperparameter**: chosen **before training** and kept **fixed**.

**Typical choice:** smaller than the model dimension $d$. Usually $d_k = d / h$, where $h$ is the number of heads. For example, with $d = 512$, a common choice is $d_k = 64$ (8 heads) or 128 (4 heads).

**Why $d/h$:** the $h$ heads' outputs are concatenated, giving $h \cdot d_v$ dimensions. With $d_v = d/h$, that is exactly $d$, so the cost of multi-head attention is about the same as one full-size head, and $W^O$ is square.

**What $d_k$ affects:**
- **Expressiveness of each head:** a larger $d_k$ lets a head represent richer query-key matching criteria.
- **Computation and memory:** larger $d_k$ means larger projection matrices and more work per score.
- **Score scale:** dot products grow with $d_k$, which is why scores are divided by $\sqrt{d_k}$.

**Trade-off with $h$:** for a fixed $d$, more heads means a smaller $d_k$ per head: more distinct attention patterns, each lower-dimensional."""),
]

EVAL = [
("e", "Attention for agreement and word sense", "trf/agreement-wsd-examples", "14-15",
 "How can attention help with 'The keys to the cabinet are on the table' and 'I walked along the pond, and noticed one of the trees along the bank'?",
 r"""Both examples show that the context needed to interpret a word can be **far away**, and not the closest word.

**1. Syntactic agreement:** *The **keys** to the cabinet **are** on the table.*
- The verb must agree with its subject *keys* (plural), not the closer noun *cabinet* (singular).
- When the model computes the representation for the verb position, an attention head can give a **high weight to *keys***, directly, however many words lie between them. A head that has learned to track subjects would do exactly this.
- A simple RNN must instead carry "plural subject" through its state past *cabinet*, and the closer singular noun tends to interfere.

**2. Word sense disambiguation:** *I walked along the **pond**, and noticed one of the trees along the **bank**.*
- *Bank* is ambiguous: riverside or financial institution.
- Attending to *pond* (and *trees*, *walked along*) pulls the contextual embedding of *bank* towards the **riverside** sense.

**The general point:** attention builds each token's contextual embedding by **selectively integrating** information from the relevant words, wherever they are. Stacking layers lets these integrations compound: later layers work with representations that are already contextualised."""),

("e", "Attention as the only cross-token component", "trf/attention-moves-information", "43",
 "In a transformer block, which components look at other tokens and which work on one token at a time?",
 r"""**Per-token components** (each applies to a single residual stream, i.e. one position):
- the **feedforward network**: the same weights applied independently to each token's vector,
- **layer normalisation**: statistics computed over one token's vector,
- the **residual additions**.

**The only cross-token component: attention.** It is the only place where information about **other** tokens enters a token's representation.

**Elhage et al. (2021)** offer a useful picture: **attention heads literally move information from the residual stream of a neighbouring token into the current token's stream**. A head that attends from *it* to *chicken* copies (a projection of) the *chicken* information into the stream of *it*. The FFN can then process that combined information within the stream.

**Consequences:**
- Without attention, a transformer would process each token in isolation, like a bag of independent vectors.
- In a causal LM, the **mask on the attention** is enough to prevent any use of future tokens, because no other component mixes positions.
- The per-token components are what allow the whole block to be **parallelised** trivially across positions."""),

("e", "Worked example of one attention step", "trf/attention-numeric", "24",
 "Compute the causal attention output for token 2, given q2 = [1, 1], keys k1 = [1, 0], k2 = [0, 1], values v1 = [2, 0], v2 = [0, 4] and d_k = 2.",
 r"""Token 2 can attend to positions 1 and 2 (causal: $j \le 2$).

**1. Scaled scores:** $\sqrt{d_k} = \sqrt{2} \approx 1.414$.

$$\text{score}_{21} = \frac{\mathbf{q}_2 \cdot \mathbf{k}_1}{\sqrt{2}} = \frac{1 \cdot 1 + 1 \cdot 0}{1.414} = 0.707$$

$$\text{score}_{22} = \frac{\mathbf{q}_2 \cdot \mathbf{k}_2}{\sqrt{2}} = \frac{1 \cdot 0 + 1 \cdot 1}{1.414} = 0.707$$

**2. Softmax:** the two scores are equal, so

$$\alpha_{21} = \alpha_{22} = 0.5$$

**3. Weighted sum of values:**

$$\mathbf{a}_2 = 0.5\,[2, 0] + 0.5\,[0, 4] = [1, 2]$$

**Variation:** if instead $\mathbf{q}_2 = [2, 0]$, the scores would be $2/1.414 = 1.414$ and $0$, giving

$$\alpha_{21} = \frac{e^{1.414}}{e^{1.414} + e^{0}} = \frac{4.11}{5.11} \approx 0.80, \qquad \alpha_{22} \approx 0.20$$

and $\mathbf{a}_2 = 0.8\,[2, 0] + 0.2\,[0, 4] = [1.6, 0.8]$.

The query decides **which keys match**, and the output is built from the **values** of the matching positions."""),

("e", "Parameter count of a transformer block", "trf/parameter-count", "31, 39, 54",
 "Roughly how many parameters does one transformer block have with d = 512, 8 heads and d_ff = 2048?",
 r"""Take $d = 512$, $h = 8$, $d_k = d_v = d/h = 64$, $d_{ff} = 2048$.

**Multi-head attention:**
- Each head has $W^Q$, $W^K$, $W^V$ of shape $512 \times 64$: $3 \times 32{,}768 = 98{,}304$ per head.
- 8 heads: $786{,}432$, which is $3d^2$.
- Output projection $W^O$: $(h d_v) \times d = 512 \times 512 = 262{,}144$, i.e. $d^2$.
- Total attention: $4d^2 = 1{,}048{,}576$ (plus small biases, if used).

**Feedforward network:**
- $W_1$: $512 \times 2048 = 1{,}048{,}576$, plus $b_1$: 2,048.
- $W_2$: $2048 \times 512 = 1{,}048{,}576$, plus $b_2$: 512.
- Total FFN: about $2{,}099{,}712$, i.e. $2 d\, d_{ff}$.

**Two layer norms:** $\gamma$ and $\beta$ each of size 512, so $2 \times 2 \times 512 = 2{,}048$.

**Block total: about 3.15 million parameters**, roughly **one third attention and two thirds FFN**.

A model with 12 such blocks has about 38 million parameters in its blocks, plus the embedding matrix ($|V| \times d$; with $|V| = 50{,}000$, another 25.6 million, shared with the output layer if weights are tied)."""),

("e", "Relative position representations", "trf/relative-position", "61",
 "What does it mean to represent relative rather than absolute position in a transformer?",
 r"""**Absolute** position methods give each position its **own** vector ("this is position 17") and add it to the token embedding at the input.

**Relative** position methods instead encode **the distance between two tokens** ("this key is 3 positions before the query") directly in the **attention computation**.

**Why relative position is attractive:**
- Many linguistic relations depend on **relative** distance rather than absolute index. "The word just before me" matters wherever the sentence starts in the context window.
- A pattern learned at one position **transfers** to every other position automatically.
- Behaviour on **longer sequences** than those seen in training is often better, since distances seen in training still occur.
- It avoids the problem of absolute embeddings for **far positions**, which get few training examples.

**How it is done (in general terms):** the attention score between query $i$ and key $j$ is modified by a term that depends only on $i - j$, for example a learned bias per distance, or a **rotation** of the query and key vectors by angles proportional to their positions, so that their dot product depends on the offset (as in RoPE, widely used in current LLMs).

The slides mention these as "more complex positional embedding methods"; the textbook discusses them further."""),
]

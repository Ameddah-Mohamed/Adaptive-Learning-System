"""Chapter 7 (Neural networks and neural language models) concept examples."""

CHAPTER = 7
PREFIX = "CONCEPT-NN"
SOURCE = "Chapter 07_Neural Networks (slides)"

TRAIN = [
("e", "The neural unit", "nn/neural-unit", "5-7",
 "What does a single neural network unit compute?",
 r"""A neural unit does two things.

**1. A weighted sum of its inputs, plus a bias:**

$$z = \left(\sum_{i=1}^{n} w_i x_i\right) + b = \mathbf{w} \cdot \mathbf{x} + b$$

**2. A non-linear activation function** $f$ applied to $z$:

$$y = a = f(z)$$

With the **sigmoid** as activation, the unit computes

$$y = \sigma(\mathbf{w} \cdot \mathbf{x} + b) = \frac{1}{1 + \exp(-(\mathbf{w} \cdot \mathbf{x} + b))}$$

which is **exactly logistic regression**. A single sigmoid unit is a binary logistic regression classifier.

**Vocabulary:**
- $\mathbf{w}$: the weights, one per input.
- $b$: the bias.
- $z$: the pre-activation (weighted sum).
- $a$ or $y$: the **activation**, i.e. the unit's output, which can be the input to other units.

The unit is only loosely inspired by biological neurons ("this is not in your brain"). Its power comes from connecting many of them in layers, with **non-linear** activations so that the network can represent functions a single linear model cannot."""),

("e", "Computing a unit's output: example", "nn/unit-example", "9-11",
 "A unit has w = [0.2, 0.3, 0.9] and b = 0.5. What does it output for x = [0.5, 0.6, 0.1] with a sigmoid?",
 r"""**Step 1: weighted sum plus bias.**

$$\mathbf{w} \cdot \mathbf{x} = 0.2 \times 0.5 + 0.3 \times 0.6 + 0.9 \times 0.1 = 0.10 + 0.18 + 0.09 = 0.37$$

$$z = \mathbf{w} \cdot \mathbf{x} + b = 0.37 + 0.5 = 0.87$$

**Step 2: sigmoid activation.**

$$y = \sigma(0.87) = \frac{1}{1 + e^{-0.87}} = \frac{1}{1 + 0.419} \approx 0.70$$

So the unit outputs **0.70**.

**Interpretation:** if this unit were a classifier, it would give 70% probability to class 1. Inside a larger network, 0.70 is simply this unit's activation, which is passed on as an input to the next layer.

**Notice:** the input $x_3 = 0.1$ has the largest weight (0.9) but contributes little (0.09) because its value is small. A unit's response depends on **weights and inputs together**, not on the weights alone."""),

("c", "Sigmoid vs tanh activation", "nn/sigmoid-vs-tanh", "6, 12",
 "What's the difference between the sigmoid and tanh activation functions?",
 r"""Both are smooth, S-shaped, non-linear functions. They differ in their **output range**.

**Sigmoid:**

$$\sigma(z) = \frac{1}{1 + e^{-z}}, \qquad \text{range } (0, 1)$$

- Natural for **probabilities**, so it is used at the **output** of binary classifiers (logistic regression).
- $\sigma(0) = 0.5$, so its outputs are **not centred on zero**.

**Tanh (hyperbolic tangent):**

$$\tanh(z) = \frac{e^{z} - e^{-z}}{e^{z} + e^{-z}}, \qquad \text{range } (-1, 1)$$

- **Zero-centred**: $\tanh(0) = 0$, and outputs can be negative.
- It is a rescaled sigmoid: $\tanh(z) = 2\sigma(2z) - 1$.
- Usually works **better than the sigmoid in hidden layers**: zero-centred activations make the next layer's gradient updates better balanced.

**Shared weakness: saturation.** For large $|z|$, both curves become flat, so their derivatives are close to 0. Gradients passing through saturated units **vanish**, which slows learning in deep networks. This is one reason **ReLU** became the most common choice for hidden layers."""),

("c", "Perceptron vs sigmoid unit", "nn/perceptron-vs-unit", "15",
 "What's the difference between a perceptron and a neural unit with a sigmoid activation?",
 r"""**Perceptron:** a very simple neural unit with a **binary output** and **no non-linear activation function**: it just thresholds the weighted sum.

$$y = \begin{cases} 0 & \text{if } \mathbf{w} \cdot \mathbf{x} + b \le 0 \\ 1 & \text{if } \mathbf{w} \cdot \mathbf{x} + b > 0 \end{cases}$$

**Sigmoid unit:** outputs a **real value** between 0 and 1:

$$y = \sigma(\mathbf{w} \cdot \mathbf{x} + b)$$

| | Perceptron | Sigmoid unit |
|---|---|---|
| Output | 0 or 1 | continuous, in $(0, 1)$ |
| Interpretable as probability | no | yes |
| Differentiable | no (a step function) | yes, everywhere |
| Trainable by gradient descent | no | yes |
| Decision boundary | a line (hyperplane) | the same line, at $\sigma = 0.5$ |

**What they share:** both are **linear classifiers**. The boundary $\mathbf{w} \cdot \mathbf{x} + b = 0$ is a line in 2D, so neither can compute a non-linearly-separable function like XOR on its own.

**Why the difference matters:** the step function's derivative is 0 almost everywhere, so there is no gradient to learn from. Smooth activations allow multi-layer networks to be trained with backpropagation."""),

("e", "Building AND and OR with perceptrons", "nn/and-or", "14, 16",
 "How can a perceptron compute AND and OR? Can you give the weights?",
 r"""Recall the perceptron: output 1 if $w_1 x_1 + w_2 x_2 + b > 0$, else 0.

**AND** (1 only when both inputs are 1): $w_1 = 1$, $w_2 = 1$, $b = -1$.

| $x_1$ | $x_2$ | $x_1 + x_2 - 1$ | $y$ |
|---|---|---|---|
| 0 | 0 | −1 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | **1** |

**OR** (1 when at least one input is 1): $w_1 = 1$, $w_2 = 1$, $b = 0$.

| $x_1$ | $x_2$ | $x_1 + x_2$ | $y$ |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | **1** |
| 1 | 0 | 1 | **1** |
| 1 | 1 | 2 | **1** |

(Remember $\le 0$ gives 0, so $z = 0$ outputs 0.)

**Why these work:** in both cases, a **single straight line** separates the inputs labelled 1 from those labelled 0. The bias shifts the line: $b = -1$ requires both inputs to be on, $b = 0$ needs only one.

The question Minsky and Papert (1969) raised: can such simple units compute *every* simple logical function? XOR shows they cannot."""),

("e", "The XOR problem", "nn/xor-problem", "17-19",
 "Why can't a single perceptron compute XOR?",
 r"""**XOR** outputs 1 when exactly one input is 1:

| $x_1$ | $x_2$ | XOR |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

**A perceptron is a linear classifier.** For two inputs, its decision boundary

$$w_1 x_1 + w_2 x_2 + b = 0, \quad \text{i.e.} \quad x_2 = \left(-\frac{w_1}{w_2}\right) x_1 + \left(-\frac{b}{w_2}\right)$$

is a **straight line**: inputs on one side get 0, inputs on the other side get 1.

**XOR is not linearly separable.** Plot the four points: the 1s are at $(0,1)$ and $(1,0)$, on one diagonal, and the 0s at $(0,0)$ and $(1,1)$, on the other. No single straight line puts both 1s on one side and both 0s on the other. Any line that separates $(0,1)$ from $(0,0)$ also puts $(1,1)$ on the wrong side, or $(1,0)$.

**Historical importance:** Minsky and Papert (1969) pointed this out, and it contributed to reduced interest in neural networks for years.

**The solution:** a **layered network**, which XOR can be computed by."""),

("e", "Solving XOR with a hidden layer", "nn/xor-solution", "20-21",
 "How does a two-layer network compute XOR?",
 r"""A **hidden layer** transforms the input into a new representation in which the problem becomes linearly separable.

A classic solution with ReLU hidden units:

$$h_1 = \text{ReLU}(x_1 + x_2), \qquad h_2 = \text{ReLU}(x_1 + x_2 - 1), \qquad y = h_1 - 2h_2$$

| $x_1$ | $x_2$ | $h_1$ | $h_2$ | $y$ |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | **1** |
| 1 | 0 | 1 | 0 | **1** |
| 1 | 1 | 2 | 1 | 0 |

**What happened:** in the original $x$ space, $(0,1)$ and $(1,0)$ are on one diagonal and can't be separated from the others by a line. In the **hidden $h$ space**, both map to the **same point** $(1, 0)$, while $(0,0)$ maps to $(0,0)$ and $(1,1)$ to $(2,1)$. Now one line separates the 1s from the 0s.

**The general lesson:** hidden layers **learn new representations** of the input. Here the weights were chosen by hand, but in practice they are **learned** by backpropagation. This idea, learning useful intermediate representations, is the real power of deep learning."""),

("e", "Feedforward neural networks", "nn/feedforward", "23-25, 27-30",
 "What is a feedforward neural network, and what are its layers?",
 r"""A **feedforward network** is a multi-layer network in which units are connected **without cycles**: the outputs of each layer feed only into the next layer. For historical reasons it is also called a **multi-layer perceptron (MLP)**, although its units are not perceptrons.

**Typical structure (a 2-layer network):**
- **input layer** $\mathbf{x}$ (not counted as a layer),
- **hidden layer** $\mathbf{h}$: units with a non-linear activation (sigmoid, tanh, ReLU),
- **output layer**: a single sigmoid node for binary output, or a **softmax** over several nodes for multi-class output.

Layers are usually **fully connected**: every unit in one layer is connected to every unit in the next.

**Counting layers:** the input layer is not counted, so a network with one hidden layer and one output layer is a **2-layer network**.

**Computation:** each layer multiplies its input by a weight matrix, adds a bias and applies an activation: $\mathbf{h} = g(W\mathbf{x} + \mathbf{b})$, then $\mathbf{z} = U\mathbf{h}$ and $\hat{\mathbf{y}} = \text{softmax}(\mathbf{z})$ (or a sigmoid for one output).

**Why hidden layers:** the hidden units let the model combine the inputs **non-linearly** before the final classification, which is what lets it solve problems like XOR."""),

("e", "Multi-layer notation", "nn/layer-notation", "31-32",
 "What does the notation z[1] = W[1] a[0] + b[1] mean in multi-layer networks?",
 r"""Superscripts in square brackets give the **layer number**.

For a 2-layer network with input $\mathbf{x} = a^{[0]}$:

$$z^{[1]} = W^{[1]} a^{[0]} + b^{[1]}, \qquad a^{[1]} = g^{[1]}(z^{[1]})$$

$$z^{[2]} = W^{[2]} a^{[1]} + b^{[2]}, \qquad a^{[2]} = g^{[2]}(z^{[2]}), \qquad \hat{y} = a^{[2]}$$

- $W^{[i]}$: the weight matrix of layer $i$. Row $j$ holds the weights of unit $j$.
- $b^{[i]}$: the bias vector of layer $i$.
- $z^{[i]}$: the vector of weighted sums (pre-activations).
- $g^{[i]}$: the activation function of layer $i$, e.g. ReLU for hidden layers, sigmoid or softmax at the output.
- $a^{[i]}$: the activations (outputs) of layer $i$, which are the inputs of layer $i+1$.

**General $n$-layer network:**

```
for i in 1..n:
    z[i] = W[i] a[i-1] + b[i]
    a[i] = g[i](z[i])
y_hat = a[n]
```

Each layer is just "multiply by a matrix, add a bias, apply a function". This uniform structure makes networks easy to stack and to compute efficiently with matrix operations."""),

("e", "Replacing the bias with a dummy input", "nn/bias-trick", "33-35",
 "What does it mean to replace the bias unit with a dummy node a0 = 1?",
 r"""It is **just a notational change** that removes the separate bias term.

**Before:**

$$\mathbf{h} = \sigma(W\mathbf{x} + \mathbf{b}), \qquad h_j = \sigma\left(\sum_{i=1}^{n_0} W_{ji} x_i + b_j\right)$$

**The trick:**
1. Add a dummy node $a_0 = 1$ to each layer: the input becomes $\mathbf{x} = [x_0, x_1, \dots, x_{n_0}]$ with $x_0 = 1$.
2. The weight on that dummy input, $W_{j0}$, plays the role of the bias $b_j$.
3. Do the same for every layer: $a_0^{[1]} = 1$, $a_0^{[2]} = 1$, ...

**After:**

$$\mathbf{h} = \sigma(W\mathbf{x}), \qquad h_j = \sigma\left(\sum_{i=0}^{n_0} W_{ji} x_i\right)$$

The sum now starts at $i = 0$, and $W_{j0} \cdot 1 = b_j$.

**Why do it:** equations and code become shorter, since every layer is a single matrix multiplication followed by an activation. The bias is still there and is still learned like any other weight. Nothing about the model changes."""),

("c", "Hand-built features vs learned representations", "nn/handbuilt-vs-learned", "38-42",
 "For sentiment analysis with a neural network, what's the difference between using hand-built features and using learned embeddings?",
 r"""**Hand-built features**
- Use exactly the logistic-regression features: positive and negative lexicon counts, "contains *no*", pronoun count, "contains !", log of word count.
- Feed them into a feedforward network with a hidden layer, then a sigmoid or softmax output.
- The hidden layer allows **non-linear interactions** between features, which may improve on logistic regression (or not).
- The quality of the model is limited by **the features a human thought of**.

**Learned representations (representation learning)**
- Feed the network **word embeddings** (word2vec, GloVe) instead of engineered features.
- The network learns from data which aspects of the words matter.
- The slides call this **the real power of deep learning**: features are **learned from the data**, not human-engineered.

| | Hand-built | Learned embeddings |
|---|---|---|
| Who designs the features | a human | the training process |
| Generalises to unseen words | only through lexicons | yes, via similar embeddings |
| Needs | domain expertise | data and compute |

**Pretraining:** using embeddings learned by another algorithm on a large corpus (word2vec, GloVe, or contextual embeddings later) is one of the central ideas of deep learning."""),

("c", "Padding vs pooling for variable-length input", "nn/padding-vs-pooling", "43",
 "Texts have different lengths but a feedforward network needs a fixed-size input. What are the options?",
 r"""**Option 1: fix the length (padding and truncation).**
- Set the input length to that of the **longest** document in training.
- **Pad** shorter documents with zero embeddings.
- **Truncate** longer documents met at test time.
- **Pros:** keeps each word in its own position, so some order information survives.
- **Cons:** the input is very large ($n_{max} \times d$), most of it padding for short texts. Long texts lose their end. The same word at different positions uses different weights.

**Option 2: pooling.** Combine the $n$ word embeddings $e(w_1), \dots, e(w_n)$, each of dimension $d$, into **one** $d$-dimensional vector:
- **sum** the embeddings,
- take the **mean**: $\mathbf{x}_{mean} = \frac{1}{n} \sum_{i=1}^{n} e(w_i)$,
- take the **element-wise max**.

- **Pros:** fixed size $d$ regardless of length; simple; works for any length.
- **Cons:** **word order is lost**, like a bag of words.

| | Padding | Pooling |
|---|---|---|
| Input size | $n_{max} \times d$ | $d$ |
| Word order | partially kept | lost |
| Arbitrary lengths | truncated | yes |

These are simple solutions. More sophisticated ones are RNNs (Chapter 8) and transformers (Chapter 9), which process sequences of any length directly."""),

("c", "Mean pooling vs max pooling", "nn/mean-vs-max-pooling", "43",
 "What's the difference between mean pooling and max pooling of word embeddings?",
 r"""Both turn $n$ embeddings of dimension $d$ into one $d$-dimensional vector.

**Mean pooling:** average each dimension over the words:

$$\mathbf{x}_{mean} = \frac{1}{n} \sum_{i=1}^{n} e(w_i)$$

- Every word contributes **equally**.
- Represents the **overall content** of the text.
- A strong word can be **diluted** in a long text full of neutral words.

**Max pooling:** take, in each dimension, the **largest value** among the words:

$$\mathbf{x}_{max}[j] = \max_{i} \; e(w_i)[j]$$

- Each dimension keeps its **strongest signal**, possibly from a different word for each dimension.
- Good at detecting whether **some** word with a given property is present, whatever the text length.
- Ignores how many words share that property.

**Sum pooling** is like mean pooling without dividing by $n$, so longer texts get larger vectors.

**Example:** for sentiment in a long review with a single *brilliant*, max pooling preserves the strong positive dimensions of *brilliant*, while mean pooling averages them with dozens of neutral words. Mean pooling is the variant used in the slides' classifier. All three ignore word order."""),

("e", "Feedforward classifier with pooled embeddings", "nn/pooled-classifier", "44-45",
 "What are the equations of a feedforward sentiment classifier that uses mean-pooled embeddings?",
 r"""For one input text $w_1, \dots, w_n$, with 3 output classes (positive, negative, neutral):

```
x = mean(e(w_1), ..., e(w_n))     # pooling: one d-dim vector
h = sigma(W x + b)                # hidden layer
z = U h                           # output scores, one per class
y_hat = softmax(z)                # probability distribution over classes
```

**Shapes**, with $d$ the embedding size, $d_h$ the hidden size and $d_o = 3$ classes:
- $\mathbf{x}$: $d \times 1$
- $W$: $d_h \times d$, so $\mathbf{h}$ is $d_h \times 1$
- $U$: $d_o \times d_h$, so $\mathbf{z}$ and $\hat{\mathbf{y}}$ are $d_o \times 1$

**What each part does:**
- The **embeddings** $e(w_i)$ carry word meaning, and can be pretrained (word2vec, GloVe).
- **Mean pooling** turns a text of any length into a fixed-size vector.
- The **hidden layer** combines embedding dimensions non-linearly.
- **Softmax** turns the scores into class probabilities; the prediction is the argmax.

Training uses cross-entropy loss and backpropagation. It updates $W$, $b$ and $U$, and optionally the embeddings themselves."""),

("e", "Processing a whole batch with matrices", "nn/batched-computation", "46-47",
 "How do we classify a whole test set at once with a feedforward network? What are the matrix shapes?",
 r"""Instead of looping over examples, **pack them into a matrix** and use matrix multiplication.

**Input:** $X$ of shape $[m \times d]$: **row $i$** is the pooled embedding of example $x^{(i)}$.

**Equations:**

$$H = \sigma(X W^{\top} + \mathbf{b}), \qquad Z = H U^{\top}, \qquad \hat{Y} = \text{softmax}(Z)$$

(The slides write $Z = UH$; with examples stored as rows, $U$ must likewise be transposed so the shapes match.)

**Shapes:**
- $W$ is $[d_h \times d]$, so it is **transposed**: $X W^{\top}$ is $[m \times d]\,[d \times d_h] = [m \times d_h]$.
- The bias $\mathbf{b}$ is $[1 \times d_h]$ and is **replicated** (broadcast) to $[m \times d_h]$.
- $U$ is $[d_o \times d_h]$, so $H U^{\top}$ is $[m \times d_o]$.
- $\hat{Y}$ is $[m \times d_o]$: one probability distribution per row, e.g. $[m \times 3]$ for three sentiment classes. Softmax is applied **row by row**.

**Why:** one big matrix product is far faster than $m$ small ones, especially on GPUs. The same shape reasoning is needed when debugging PyTorch code: most errors are mismatched dimensions or a missing transpose."""),

("c", "N-gram language models vs neural language models", "nn/ngram-vs-neural-lm", "49-50",
 "How do neural language models compare with N-gram language models?",
 r"""**Neural language models can:**
- **handle much longer histories**,
- **generalise better over contexts of similar words**, through embeddings,
- **predict words more accurately**.

**But neural LMs are:**
- **much more complex**,
- **slower and need more energy** to train,
- **less interpretable**: an N-gram probability is a ratio of counts you can inspect; a neural prediction comes from millions of weights.

| | N-gram LM | Neural LM |
|---|---|---|
| Word representation | identity (a count-table entry) | embedding vector |
| Unseen word combinations | zero count, so smoothing or backoff is needed | similar contexts give similar predictions |
| History length | fixed, short ($N-1$ words) | longer (fixed window for a FF LM; much more for RNNs and transformers) |
| Training | counting | gradient descent |
| Interpretability | high | low |

Neural LMs far outperform N-gram LMs. State-of-the-art ones are transformers, but even **simple feedforward neural LMs** do almost as well. Still, **for some smaller tasks N-gram LMs remain the right tool**: when data or compute is limited, or transparency matters."""),

("e", "Feedforward neural language model", "nn/ff-lm", "51-53",
 "How does a feedforward neural language model deal with histories of arbitrary length?",
 r"""**Task:** at each time step $t$, predict the probability of the next word $w_t$ given the previous words $w_{t-1}, w_{t-2}, w_{t-3}, \dots$

**Problem:** the history has **arbitrary length**, but a feedforward network needs a **fixed-size input**.

**Solution: a sliding window of fixed length**, i.e. the same Markov approximation as N-grams:

$$P(w_t \mid w_{1:t-1}) \approx P(w_t \mid w_{t-N+1:t-1})$$

The network looks only at the $N-1$ previous words. For a 4-gram-style model, it estimates

$$P(w_t = i \mid w_{t-3}, w_{t-2}, w_{t-1})$$

**Input:** a representation of those previous words. **Output:** a **probability distribution over the whole vocabulary** (a softmax with $|V|$ outputs).

**The key difference from an N-gram LM:** the context words are represented by their **embeddings**, not by their identities. So although the window is the same size, the model can **generalise to unseen contexts** that resemble seen ones. That is the main reason it outperforms an N-gram model with the same $N$."""),

("e", "Why neural LMs generalise better", "nn/cat-dog-generalisation", "54",
 "Why can a neural language model predict 'fed' after 'the dog gets' when it only saw 'the cat gets fed' in training?",
 r"""**Training data:** "I have to make sure that the **cat** gets fed." The model has **never seen** "dog gets fed".

**Test:** "I forgot to make sure that the **dog** gets \_\_\_"

**N-gram LM:** it predicts from **counts of exact word sequences**. The trigram "dog gets fed" has count 0, so it has no evidence for *fed* in this context. Smoothing or backoff can only give *fed* a small generic probability.

**Neural LM:** it represents the context words by **embeddings**. *Cat* and *dog* occur in similar contexts in large corpora (pets, feeding, owners), so their embeddings are **close**. The network computes a function of the embedding values:
- the context "the cat gets" taught it to give *fed* a high probability,
- the context "the dog gets" produces a **similar input vector**,
- so the output is similar, and *fed* again gets a high probability.

**In general:** knowledge learned about one word **transfers to similar words**. N-gram models treat every word as an unrelated symbol and cannot share evidence. This is the same advantage embeddings give in classification: generalising to similar but unseen inputs."""),

("e", "Embedding lookup in a neural LM", "nn/embedding-matrix", "55-56, 59",
 "In a feedforward neural LM, how is a context word turned into its embedding with the matrix E?",
 r"""**1. One-hot vectors.** Each of the $N-1$ previous words is represented as a **one-hot vector** $\mathbf{x}_i$ of length $|V|$: all zeros except a 1 at the word's index.

**2. The embedding matrix $E$.** $E$ has **one column per vocabulary word**, each a $d$-dimensional embedding, so $E$ has shape $d \times |V|$.

**3. Multiplying selects a column.** Because $\mathbf{x}_i$ has a single 1 at position $i$:

$$E\mathbf{x}_i = \mathbf{e}_i$$

which is exactly **column $i$ of $E$**: the embedding of word $i$. In practice, implementations do a direct **lookup** by index instead of the multiplication.

**4. Concatenate.** With 3 context words, the three embeddings are concatenated into the **embedding layer**:

$$\mathbf{e} = [E\mathbf{x}_{t-3};\; E\mathbf{x}_{t-2};\; E\mathbf{x}_{t-1}]$$

of size $3d \times 1$.

**Example from the slides:** for "...**for** all the..." the word *for* has index 35. Its one-hot vector times $E$ gives column 35, the first $d$ entries of the embedding layer.

**The same $E$ is shared** by all positions in the window. It can be pretrained or learned along with the rest of the network."""),

("e", "Forward pass of a feedforward neural LM", "nn/ff-lm-forward", "57-61",
 "What are the full forward equations of a feedforward neural language model with a window of 3 words?",
 r"""**Forward inference:** given the input, run the network to produce a probability distribution over the possible next words.

Given one-hot vectors $\mathbf{x}_{t-3}, \mathbf{x}_{t-2}, \mathbf{x}_{t-1}$:

$$\mathbf{e} = [E\mathbf{x}_{t-3};\; E\mathbf{x}_{t-2};\; E\mathbf{x}_{t-1}] \qquad \text{(embedding layer)}$$

$$\mathbf{h} = \sigma(W\mathbf{e} + \mathbf{b}) \qquad \text{(hidden layer; ReLU or another activation is also used)}$$

$$\mathbf{z} = U\mathbf{h} \qquad \text{(one score per vocabulary word)}$$

$$\hat{\mathbf{y}} = \text{softmax}(\mathbf{z}) \qquad \text{(probability distribution over } V\text{)}$$

**Shapes:** $E$ is $d \times |V|$, $\mathbf{e}$ is $3d \times 1$, $W$ is $d_h \times 3d$, $\mathbf{h}$ is $d_h \times 1$, $U$ is $|V| \times d_h$, and $\hat{\mathbf{y}}$ is $|V| \times 1$.

**Reading the output:** node $i$ of $\hat{\mathbf{y}}$ estimates

$$P(w_t = V_i \mid w_{t-3}, w_{t-2}, w_{t-1})$$

In the slides' example, output node 42 gives the probability that the next word is *fish*, word 42 of the vocabulary.

The **output layer is large**: one unit per vocabulary word, so computing the softmax is often the most expensive part."""),

("c", "Forward pass vs backward pass", "nn/forward-vs-backward", "63-64",
 "When training a neural network, what happens in the forward pass and what happens in the backward pass?",
 r"""For every training example $(x, y)$, training alternates two passes.

**Forward pass:** compute the prediction.
- Feed $x$ through the network layer by layer: weighted sums, activations, output.
- Get the estimate $\hat{y}$ and compute the **loss** $L(\hat{y}, y)$ against the true label.
- Intermediate values ($z$ and $a$ of each layer) are **stored**, because the backward pass needs them.

**Backward pass:** compute how to change each weight.
- For every **output node**: compute the loss, and for each weight from the hidden layer to the output, compute its gradient and update it.
- For every **hidden node**: assess **how much blame it deserves** for the current answer, i.e. how much it contributed to the error. Then update each weight from the input layer to that hidden node.
- Gradients flow **from the loss back towards the input**, using the chain rule.

| | Forward | Backward |
|---|---|---|
| Direction | input → output | output → input |
| Computes | activations, $\hat{y}$, loss | gradients $\partial L / \partial w$ |
| Used at test time | yes | no |

The hard part is the backward pass for **hidden** weights: the loss is computed only at the output. **Backpropagation** solves this."""),

("e", "The chain rule for neural network gradients", "nn/chain-rule", "67, 76",
 "How does the chain rule let us compute the derivative of the loss with respect to a weight?",
 r"""**The chain rule** gives the derivative of a composition of functions.

If $f(x) = u(v(x))$:

$$\frac{df}{dx} = \frac{du}{dv} \cdot \frac{dv}{dx}$$

And for longer chains, $f(x) = u(v(w(x)))$:

$$\frac{df}{dx} = \frac{du}{dv} \cdot \frac{dv}{dw} \cdot \frac{dw}{dx}$$

**For a single unit**, the loss depends on a weight $w_i$ through a chain: $w_i \to z = \mathbf{w} \cdot \mathbf{x} + b \to y = \sigma(z) \to L(y)$. So

$$\frac{\partial L}{\partial w_i} = \underbrace{\frac{\partial L}{\partial y}}_{\text{derivative of the loss}} \cdot \underbrace{\frac{\partial y}{\partial z}}_{\text{derivative of the activation}} \cdot \underbrace{\frac{\partial z}{\partial w_i}}_{\text{derivative of the weighted sum}}$$

Each factor is simple:
- $\frac{\partial z}{\partial w_i} = x_i$,
- $\frac{\partial y}{\partial z} = \sigma(z)(1 - \sigma(z))$ for a sigmoid,
- $\frac{\partial L}{\partial y}$ depends on the loss.

For cross-entropy with a sigmoid, the product simplifies to $(\hat{y} - y)\, x_i$, the logistic regression gradient. **Deeper networks** simply have longer chains, which **computation graphs** organise systematically."""),

("e", "Computation graphs", "nn/computation-graph", "70-73",
 "What is a computation graph, and why do we need one to train neural networks?",
 r"""**The problem:** training needs the derivative of the loss with respect to **every weight in every layer**, but the loss is computed **only at the very end** of the network.

**The solution:** **error backpropagation** (Rumelhart, Hinton and Williams, 1986), a special case of **backward differentiation**, which relies on **computation graphs**.

**A computation graph** represents the process of computing an expression as a graph:
- **nodes** are operations (or input variables),
- **edges** carry the intermediate values.

**Example:** $L(a, b, c) = c(a + 2b)$ is broken into steps:

$$d = 2 \cdot b, \qquad e = a + d, \qquad L = c \cdot e$$

**Forward pass:** compute the nodes from left to right. With $a = 3$, $b = 1$, $c = -2$: $d = 2$, $e = 5$, $L = -10$.

**Why it helps:** every node is a **simple operation whose local derivative is known** (for a product, the derivative with respect to one factor is the other factor). The graph tells us how to chain these local derivatives together to get $\partial L / \partial a$, $\partial L / \partial b$, $\partial L / \partial c$. A neural network is just a very large computation graph."""),

("e", "Backward differentiation: worked example", "nn/backward-example", "75-78",
 "For L = c(a + 2b), how do we compute the derivatives of L with respect to a, b and c by backward differentiation?",
 r"""**Graph:** $d = 2b$, $e = a + d$, $L = c \cdot e$. Take $a = 3$, $b = 1$, $c = -2$, so $d = 2$, $e = 5$, $L = -10$.

**Local derivatives** of each node:
- $L = c \cdot e$: $\frac{\partial L}{\partial e} = c$, $\frac{\partial L}{\partial c} = e$
- $e = a + d$: $\frac{\partial e}{\partial a} = 1$, $\frac{\partial e}{\partial d} = 1$
- $d = 2b$: $\frac{\partial d}{\partial b} = 2$

**Backward pass:** start at $L$ and multiply local derivatives along the path back to each input (chain rule):

$$\frac{\partial L}{\partial c} = e = 5$$

$$\frac{\partial L}{\partial a} = \frac{\partial L}{\partial e} \cdot \frac{\partial e}{\partial a} = c \cdot 1 = -2$$

$$\frac{\partial L}{\partial b} = \frac{\partial L}{\partial e} \cdot \frac{\partial e}{\partial d} \cdot \frac{\partial d}{\partial b} = c \cdot 1 \cdot 2 = -4$$

**Check:** $L = ca + 2cb$, so directly $\partial L/\partial a = c = -2$ and $\partial L/\partial b = 2c = -4$. ✓

**Key point:** $\frac{\partial L}{\partial e}$ is computed **once** and reused for both $a$ and $b$. In a network, gradients for a layer reuse the gradients already computed for the layer above, so all derivatives cost about as much as one forward pass."""),

("c", "Derivative of sigmoid vs derivative of ReLU", "nn/activation-derivatives", "82",
 "What are the derivatives of the sigmoid and ReLU activations, and why does the difference matter for training?",
 r"""**Sigmoid:**

$$\frac{d\sigma(z)}{dz} = \sigma(z)\,(1 - \sigma(z))$$

- Maximum value **0.25**, at $z = 0$.
- Close to **0** when $z$ is large positive or negative (the unit is **saturated**).

**ReLU:** $\text{ReLU}(z) = \max(0, z)$.

$$\frac{d\,\text{ReLU}(z)}{dz} = \begin{cases} 0 & z < 0 \\ 1 & z \ge 0 \end{cases}$$

(At exactly $z = 0$ the derivative is undefined; by convention it is set to 1, as on the slide, or to 0.)

| | Sigmoid | ReLU |
|---|---|---|
| Derivative range | $(0, 0.25]$ | 0 or 1 |
| Active region | shrinks the gradient | passes it **unchanged** |
| Inactive region | small but non-zero | exactly 0 |
| Cost | needs an exponential | a comparison |

**Why it matters:** backpropagation **multiplies** one activation derivative per layer. With sigmoids, each factor is at most 0.25, so gradients for early layers **shrink exponentially** with depth (vanishing gradients). With ReLU, active units multiply by 1, so gradients pass through intact. The cost is that units stuck at $z < 0$ get no gradient at all."""),

("e", "Gradient of cross-entropy with a sigmoid output", "nn/dl-dz", "84",
 "In backpropagation for a sigmoid output with cross-entropy loss, how do we get dL/dz = a − y?",
 r"""Write $a = a^{[2]} = \sigma(z)$ for the output and $z = z^{[2]}$ for its weighted sum. The loss is

$$L(a, y) = -\big(y \log a + (1 - y)\log(1 - a)\big)$$

**Chain rule:**

$$\frac{\partial L}{\partial z} = \frac{\partial L}{\partial a} \cdot \frac{\partial a}{\partial z}$$

**Derivative of the loss with respect to $a$:**

$$\frac{\partial L}{\partial a} = -\left(y \cdot \frac{1}{a} + (1 - y) \cdot \frac{1}{1 - a} \cdot (-1)\right) = -\left(\frac{y}{a} + \frac{y - 1}{1 - a}\right)$$

**Derivative of the sigmoid:**

$$\frac{\partial a}{\partial z} = a(1 - a)$$

**Multiply:**

$$\frac{\partial L}{\partial z} = -\left(\frac{y}{a} + \frac{y - 1}{1 - a}\right) a(1 - a) = -\big(y(1 - a) + (y - 1)a\big) = -(y - a) = a - y$$

**Result:** the error signal at the output is just **prediction minus truth**. Everything else in the backward pass starts from this value: $\frac{\partial L}{\partial W^{[2]}} = (a - y)\, a^{[1]}$, and then the gradient continues back through $W^{[2]}$ and the hidden ReLU into the first layer."""),

("e", "Why backpropagation is needed", "nn/why-backprop", "68, 85",
 "The logistic regression gradient only updates the last layer. How do we get gradients for earlier layers in a deep network?",
 r"""**The issue:** the logistic regression derivative $\frac{\partial L}{\partial w_j} = (\hat{y} - y)\, x_j$ only gives updates for **one weight layer, the last one**, whose inputs we know directly. Deeper networks raise new questions:
- The loss is computed **only at the very end**. How much does a weight in the first layer affect it?
- There are **many layers** and possibly **different activation functions** in each.

**The solution: backward differentiation (backpropagation).**
1. Represent the network as a **computation graph**.
2. Know the local derivative of every function in it: weighted sums, ReLU, sigmoid, softmax, loss.
3. Starting from the loss, apply the **chain rule** backwards, node by node, reusing each computed gradient for everything below it.

Given the graph and the local derivatives, the derivative of the loss with respect to **any** early weight can be computed **automatically**.

**In practice:** frameworks like PyTorch build the computation graph during the forward pass and run backpropagation with one call (`loss.backward()`). You define the forward computation; the gradients come for free.

This is what makes training networks with many layers feasible."""),
]

EVAL = [
("e", "Why non-linear activations are necessary", "nn/why-nonlinearity", "5, 18-21",
 "Why do neural networks need non-linear activation functions? Couldn't we just stack linear layers?",
 r"""**Stacking linear layers gives nothing new.** Suppose two layers with no activation:

$$\mathbf{h} = W^{[1]}\mathbf{x} + \mathbf{b}^{[1]}, \qquad \mathbf{y} = W^{[2]}\mathbf{h} + \mathbf{b}^{[2]}$$

Substituting:

$$\mathbf{y} = W^{[2]}W^{[1]}\mathbf{x} + (W^{[2]}\mathbf{b}^{[1]} + \mathbf{b}^{[2]}) = W'\mathbf{x} + \mathbf{b}'$$

with $W' = W^{[2]}W^{[1]}$. That is **a single linear layer**. However many linear layers you stack, the network computes a linear function, so it can only draw a linear decision boundary.

**Consequence:** such a network **cannot solve XOR**, which is not linearly separable. It is no more powerful than logistic regression.

**With a non-linearity** $g$ (ReLU, tanh, sigmoid) between layers:

$$\mathbf{y} = W^{[2]}\, g(W^{[1]}\mathbf{x} + \mathbf{b}^{[1]}) + \mathbf{b}^{[2]}$$

the layers no longer collapse. The hidden layer can transform the input into a new space in which the problem *is* linearly separable, as in the XOR example. With enough hidden units, such networks can approximate a very wide range of functions.

That is why every unit applies $a = f(z)$ instead of just outputting $z$."""),

("c", "ReLU vs sigmoid in hidden layers", "nn/relu-vs-sigmoid-hidden", "12, 82",
 "Why is ReLU usually preferred over the sigmoid for hidden layers?",
 r"""**ReLU** (rectified linear unit): $\text{ReLU}(z) = \max(0, z)$. **Sigmoid**: $\sigma(z) = \frac{1}{1+e^{-z}}$.

**Reasons ReLU usually wins in hidden layers:**

1. **No saturation for positive inputs.** The sigmoid flattens for large $|z|$, so its derivative approaches 0 and learning stalls. ReLU's derivative is exactly **1** for all positive $z$.
2. **Gradients survive depth.** Backpropagation multiplies one activation derivative per layer. The sigmoid's derivative is at most 0.25, so gradients shrink quickly through many layers (**vanishing gradients**). ReLU passes them unchanged through active units.
3. **Cheap to compute:** a comparison instead of an exponential.
4. **Sparse activations:** many units output exactly 0, which can make representations more efficient.

**Where the sigmoid is still used:** at the **output** of binary classifiers, where we need a probability in $(0,1)$, and inside gates (as in LSTMs).

**ReLU's weakness:** units whose input is always negative output 0 and receive **zero gradient**, so they can "die" and stop learning. Variants such as leaky ReLU keep a small slope for $z < 0$.

| | Sigmoid | ReLU |
|---|---|---|
| Output range | (0, 1) | [0, ∞) |
| Derivative | ≤ 0.25, vanishes at extremes | 0 or 1 |
| Typical use | output layer, gates | hidden layers |"""),

("c", "Concatenating vs pooling embeddings", "nn/concat-vs-pool", "43-44, 56, 61",
 "The feedforward language model concatenates its context embeddings, but the sentiment classifier averages them. Why the difference?",
 r"""**Concatenation (feedforward LM):** $\mathbf{e} = [E\mathbf{x}_{t-3}; E\mathbf{x}_{t-2}; E\mathbf{x}_{t-1}]$, size $3d$.
- **Keeps position**: the first $d$ entries are always the word 3 positions back, the last $d$ the previous word. The weights in $W$ can treat each position differently.
- This matters for language modelling: the **previous word** is usually far more predictive of the next word than the word three positions back, and order matters ("dog bites" vs "bites dog").
- It requires a **fixed number** of words, which the sliding window guarantees.

**Pooling (sentiment classifier):** $\mathbf{x} = \text{mean}(e(w_1), \dots, e(w_n))$, size $d$.
- **Discards position**, giving a bag-of-embeddings.
- Works for texts of **any length**, which classification requires: reviews have very different lengths.
- For sentiment, **which** words occur matters more than where they occur, so losing order is an acceptable trade.

| | Concatenation | Pooling |
|---|---|---|
| Input size | $(N-1) \times d$ | $d$ |
| Word order | kept | lost |
| Variable length | no: needs a fixed window | yes |
| Suited to | next-word prediction | text classification |

RNNs and transformers remove this trade-off: they handle any length *and* keep order."""),

("e", "Parameters of a feedforward neural LM", "nn/ff-lm-parameters", "55-61",
 "In a feedforward neural language model, which parameters are learned during training, and how many are there?",
 r"""Take a window of 3 context words, embedding size $d$, hidden size $d_h$ and vocabulary $V$.

**Learned parameters:**

| Parameter | Shape | Role |
|---|---|---|
| $E$ | $d \times |V|$ | embedding of every vocabulary word |
| $W$ | $d_h \times 3d$ | hidden layer weights |
| $\mathbf{b}$ | $d_h$ | hidden layer bias |
| $U$ | $|V| \times d_h$ | output layer: one score per vocabulary word |

**Example:** $|V| = 50{,}000$, $d = 300$, $d_h = 500$:
- $E$: $300 \times 50{,}000 = 15$ million
- $W$: $500 \times 900 = 450{,}000$
- $U$: $50{,}000 \times 500 = 25$ million

So almost all the parameters are in the **embedding matrix and the output layer**, both proportional to $|V|$.

**Training:** self-supervised, like word2vec. Every position in a corpus gives an example (the 3 previous words, the actual next word). The loss is the cross-entropy $-\log \hat{y}_{w_t}$, and **backpropagation updates all four**, including $E$. So the network **learns embeddings as a by-product** of language modelling.

**Alternative:** initialise $E$ with **pretrained** embeddings (word2vec, GloVe) and either freeze them or fine-tune them. Freezing helps when training data is small."""),

("e", "Logistic regression as a one-layer network", "nn/lr-as-network", "24-26",
 "The slides draw binary and multinomial logistic regression as one-layer networks. What does that look like?",
 r"""**Binary logistic regression = a 1-layer network with one output unit.**
- Inputs $x_1, \dots, x_n$ (the input layer, which is **not counted** as a layer).
- One output unit computing $\hat{y} = \sigma(\mathbf{w} \cdot \mathbf{x} + b)$.
- Each input connects to the output with one weight $w_i$.

**Multinomial logistic regression = a 1-layer, fully connected network with $K$ output units.**
- Every input connects to **every** output unit, so the weights form a matrix $W$ of shape $K \times n$.
- Output scores $\mathbf{z} = W\mathbf{x} + \mathbf{b}$, then $\hat{\mathbf{y}} = \text{softmax}(\mathbf{z})$.
- The softmax generalises the sigmoid: for $\mathbf{z} = [0.6, 1.1, -1.5, 1.2, 3.2, -1.1]$ it gives $[0.055, 0.090, 0.0067, 0.10, 0.74, 0.010]$.

**Why the view is useful:** it shows that a neural network is logistic regression **plus hidden layers**. Insert a hidden layer $\mathbf{h} = g(W\mathbf{x} + \mathbf{b})$ before the output and you get a 2-layer feedforward network: the output layer is the same logistic regression, but it now operates on **learned features** $\mathbf{h}$ instead of the raw inputs.

Training is unchanged: cross-entropy loss and gradient descent, with backpropagation to reach the hidden weights."""),
]

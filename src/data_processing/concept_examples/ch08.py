"""Chapter 8 (RNNs and LSTMs) concept examples."""

CHAPTER = 8
PREFIX = "CONCEPT-RNN"
SOURCE = "Chapter 08_RNNs-LSTMs (slides)"

TRAIN = [
("c", "Fixed windows vs recurrence for time", "rnn/window-vs-recurrence", "3-4",
 "How is the way an RNN handles time different from a feedforward network with a sliding window?",
 r"""Language is **inherently temporal**: a sequence of events over time.

**Feedforward network with a sliding window**
- Assumes **simultaneous access** to its whole input.
- Models time only crudely: take a **fixed-size window** of words (e.g. the previous 3) and slide it over the input.
- Anything **outside the window is invisible**. The window size is an arbitrary limit.

**Recurrent neural network (RNN)**
- Processes the input **one element at a time**, in order.
- Represents the prior context in its **recurrent connections**: the hidden state from the previous step is an input to the current step.
- **No fixed-size window**: the decision at time $t$ can depend on information from hundreds of words earlier.

| | FF with window | RNN |
|---|---|---|
| Context | last $N-1$ words only | in principle, everything so far |
| Input size | fixed | any sequence length |
| Order inside the context | by position in the window | by processing order |

**Definition:** an RNN is any network that contains a **cycle** in its connections, so that the value of some unit depends, directly or indirectly, on its own earlier outputs."""),

("e", "The simple recurrent network", "rnn/simple-rnn", "5-7",
 "What are the equations of a simple RNN, and what does the hidden state represent?",
 r"""In a simple RNN (an Elman network), the hidden layer has a **recurrent connection**: its input includes its own value from the previous time step.

$$\mathbf{h}_t = g(U\mathbf{h}_{t-1} + W\mathbf{x}_t)$$

$$\mathbf{y}_t = f(V\mathbf{h}_t)$$

- $\mathbf{x}_t$: the input at time $t$.
- $\mathbf{h}_{t-1}$: the hidden state from the previous step.
- $W$: weights from input to hidden; $U$: weights from the previous hidden state to the current one; $V$: weights from hidden to output.
- $g$: an activation such as tanh or ReLU; $f$: usually a softmax.

**The hidden state as memory.** $\mathbf{h}_{t-1}$ encodes everything processed so far, so it acts as a **memory or context**. Decisions at time $t$ can use information from earlier. There is **no fixed-length limit**: the context in $\mathbf{h}_{t-1}$ can in principle extend back to the start of the sequence.

**Weights are shared across time.** The same $U$, $V$, $W$ are used at every step; only the values of $\mathbf{h}$ and $\mathbf{y}$ change. So the number of parameters does not grow with the sequence length.

Once $\mathbf{h}_t$ is computed, the output is computed exactly as in a feedforward network."""),

("e", "Forward inference in an RNN", "rnn/forward-inference", "6-8",
 "How does forward inference work in an RNN over a whole sequence?",
 r"""**Forward inference** maps a sequence of inputs to a sequence of outputs. It is nearly identical to a feedforward network, applied **one time step at a time**:

```
function FORWARD_RNN(x, network):
    h_0 = 0
    for t in 1..length(x):
        h_t = g(U h_{t-1} + W x_t)
        y_t = f(V h_t)
    return y
```

- Start from an initial hidden state $\mathbf{h}_0$, usually a zero vector.
- At each step, combine the **current input** $\mathbf{x}_t$ with the **previous hidden state** $\mathbf{h}_{t-1}$.
- Produce an output $\mathbf{y}_t$ from the new hidden state.

**Key properties:**
- The **same matrices** $U$, $V$, $W$ are used at every step.
- The computation is **sequential**: $\mathbf{h}_t$ cannot be computed before $\mathbf{h}_{t-1}$. This makes RNNs slow to run on long sequences and hard to parallelise across time, a limitation transformers later remove.
- The output at step $t$ depends on **all inputs up to $t$**, through the chain of hidden states."""),

("e", "Training RNNs by unrolling", "rnn/unrolling", "9",
 "How do we train an RNN if the network has a cycle? Doesn't backpropagation need an acyclic graph?",
 r"""**The trick: unroll the network in time.**

For a specific input sequence of length $n$, draw a **copy of the network for each time step**, and connect the hidden layer of step $t-1$ to the hidden layer of step $t$:

$$\mathbf{x}_1 \to \mathbf{h}_1 \to \mathbf{h}_2 \to \dots \to \mathbf{h}_n$$

with each $\mathbf{h}_t$ also receiving $\mathbf{x}_t$ and producing $\mathbf{y}_t$.

**Result:** an ordinary **feedforward computation graph** with no explicit recurrence. The copies **share** the same weights $U$, $V$, $W$.

**Training:** run forward inference over the unrolled graph, compute the loss (summed over the time steps that have outputs), and run **ordinary backpropagation**. Because the weights are shared, the gradient for $U$ (for example) is the **sum** of its gradients from all time steps. This is called **backpropagation through time**.

With modern frameworks and enough computing resources, **no specialised training algorithm is needed**: the framework builds the unrolled graph for each input and differentiates it automatically.

For very long sequences, the unrolled graph is often cut into shorter segments to save memory."""),

("c", "Context in N-gram, feedforward and RNN language models", "rnn/lm-context", "11-12",
 "How much context does an RNN language model use compared with N-gram and feedforward language models?",
 r"""All three estimate $P(w_t \mid \text{history})$ and combine these with the chain rule:

$$P(w_{1:n}) = \prod_{i=1}^{n} P(w_i \mid w_{<i})$$

They differ in **how much history** they can use.

| Model | Context used | Why |
|---|---|---|
| N-gram LM | the $n-1$ previous words | counts of exact $n$-word sequences |
| Feedforward neural LM | the window size (e.g. 3 words) | fixed-size input layer |
| RNN LM | **all** preceding words, in principle | the hidden state summarises the whole prefix |

**RNN LMs don't have the limited-context problem.** They process the text one word at a time and predict the next word from the **current word** and the **previous hidden state**, which can represent information about everything before.

**"In principle"** matters: in practice the information in a simple RNN's hidden state tends to be fairly **local**, dominated by the most recent words, because of vanishing gradients. LSTMs, and later transformers, use long-range context much better.

The neural models also represent words by **embeddings**, so they generalise to unseen contexts, unlike N-grams."""),

("e", "RNN language model equations", "rnn/rnn-lm-equations", "13-15",
 "What are the equations of an RNN language model, and how do we get the probability of a sentence?",
 r"""**Input:** words as one-hot vectors $\mathbf{x}_t$ of size $|V| \times 1$.

**At each time step $t$:**

$$\mathbf{e}_t = E\mathbf{x}_t \qquad \text{(embedding lookup)}$$

$$\mathbf{h}_t = g(U\mathbf{h}_{t-1} + W\mathbf{e}_t) \qquad \text{(new hidden state)}$$

$$\mathbf{y}_t = \text{softmax}(V\mathbf{h}_t) \qquad \text{(distribution over the vocabulary)}$$

**Shapes:** $E$ is $d \times |V|$, $\mathbf{e}_t$ is $d \times 1$, $W$ is $d_h \times d$, $U$ is $d_h \times d_h$, $\mathbf{h}_t$ is $d_h \times 1$, $V$ is $|V| \times d_h$.

$V\mathbf{h}_t$ is a set of **scores over the vocabulary** given the evidence in $\mathbf{h}_t$; the softmax turns them into probabilities.

**Next-word probability:** component $k$ of $\mathbf{y}_t$:

$$P(w_{t+1} = k \mid w_1, \dots, w_t) = \mathbf{y}_t[k]$$

**Sentence probability:** the product of the probabilities of each true word:

$$P(w_{1:n}) = \prod_{i=1}^{n} P(w_i \mid w_{1:i-1}) = \prod_{i=1}^{n} \mathbf{y}_i[w_i]$$

where $\mathbf{y}_i[w_i]$ is the probability the model gave to the actual word at step $i$ (computed from the output of the previous step)."""),

("e", "Training an RNN language model", "rnn/lm-training", "16",
 "How is an RNN language model trained? What is the loss at each time step?",
 r"""**Self-supervision:** take a corpus of text. At each time step $t$, ask the model to **predict the next word**. The true next word is in the text, so no human labels are needed.

**Loss: cross-entropy.** It measures the difference between the predicted distribution $\hat{\mathbf{y}}_t$ and the correct distribution $\mathbf{y}_t$, which is one-hot on the actual next word. All terms except the correct word vanish, so the loss at time $t$ is just the **negative log probability** the model assigned to the true next word:

$$L_{CE}(\hat{\mathbf{y}}_t, \mathbf{y}_t) = -\log \hat{\mathbf{y}}_t[w_{t+1}]$$

**Over a sequence:** average the per-token losses over all positions, then backpropagate through the unrolled network to update $E$, $W$, $U$ and $V$.

**Example:** if at some step the true next word is *fed* and the model gave it probability 0.4, the loss there is $-\log 0.4 \approx 0.92$. If it had given 0.9, the loss would be $\approx 0.11$.

Minimising this loss is equivalent to maximising the probability of the training text, which also minimises its **perplexity**."""),

("e", "Teacher forcing", "rnn/teacher-forcing", "17, 49",
 "What is teacher forcing when training an RNN language model?",
 r"""**During training**, at each position $t$:
1. The model receives the **correct** sequence of tokens $w_{1:t}$.
2. It computes a distribution over the next word and its loss for the true token $w_{t+1}$.
3. For the next step, we **ignore what the model predicted** and feed it the **correct** token $w_{t+1}$, so that it estimates $w_{t+2}$ from the correct history $w_{1:t+1}$.

Using the **correct history** rather than the model's own best guess from the previous step is called **teacher forcing**.

**Why:**
- Early in training the model's predictions are mostly wrong. Feeding them back would mean learning from garbage histories, and errors would compound along the sequence.
- With the gold history, every position gives a clean training signal, and all positions can be trained efficiently.

**At inference time** there is no gold history, so the model feeds in its own generated words instead.

Teacher forcing is used the same way in the decoder of **encoder-decoder** models for machine translation."""),

("c", "Sequence labelling vs sequence classification with RNNs", "rnn/labelling-vs-classification", "19-21, 40",
 "How is an RNN used differently for sequence labelling, like POS tagging, and for sequence classification, like sentiment?",
 r"""**Sequence labelling:** assign a label from a small fixed set to **each element** of the sequence.
- Example: part-of-speech tagging.
- Input: (pretrained) word embeddings, one per step.
- Output: a **softmax at every time step** gives a distribution over tags, $\mathbf{y}_t = \text{softmax}(V\mathbf{h}_t)$.
- **Loss at every position**, summed or averaged over the sequence.

**Sequence classification:** assign **one label to the entire sequence**.
- Example: sentiment of a review, spam detection.
- Pass the text through the RNN one word at a time.
- Use the **final hidden state** $\mathbf{h}_n$ as a compressed representation of the whole sequence, and feed it to a feedforward classifier with a softmax.
- **No intermediate outputs**, so no loss terms for earlier words. The loss comes **only from the final classification**, and its error signal is backpropagated through the classifier and then through all three RNN weight matrices.

| | Labelling | Classification |
|---|---|---|
| Outputs | one per token | one per sequence |
| Loss | at every step | only at the end |
| Uses | every $\mathbf{h}_t$ | $\mathbf{h}_n$ (or a pooling of all $\mathbf{h}_t$) |

**Alternative for classification:** instead of only $\mathbf{h}_n$, **pool** all hidden states, e.g. $\mathbf{h}_{mean} = \frac{1}{n}\sum_{i=1}^{n} \mathbf{h}_i$."""),

("c", "Last hidden state vs mean pooling for classification", "rnn/last-vs-pooled", "20-21",
 "For RNN text classification, should I use the last hidden state or the mean of all hidden states?",
 r"""**Last hidden state $\mathbf{h}_n$**
- In principle it summarises the **whole** sequence, since it was computed from all previous states.
- In practice, a simple RNN's state is dominated by the **most recent** words. In a long review, early words can be largely forgotten.
- Natural for a **unidirectional** RNN: it is the only state that has seen every word.

**Mean pooling** $\mathbf{h}_{mean} = \frac{1}{n}\sum_{i=1}^{n} \mathbf{h}_i$
- Every position contributes **equally**, so early words aren't lost.
- Each $\mathbf{h}_i$ is already a **contextualised** representation (it has seen the left context), so this is richer than averaging raw word embeddings.
- Gradients reach every time step directly through the average, not only through the long chain from $\mathbf{h}_n$, which helps training.

| | $\mathbf{h}_n$ | Mean pooling |
|---|---|---|
| Bias | towards the end of the text | none by position |
| Long texts | early content may fade | all content represented |
| Gradient paths | one long chain | short path to every step |

Element-wise **max pooling** is another option. With a **bidirectional** RNN, the final states of the forward and backward passes are combined, so both ends of the text are well represented."""),

("e", "Autoregressive generation with an RNN", "rnn/autoregressive-generation", "22-23",
 "How is an RNN language model used to generate text?",
 r"""**Autoregressive generation:** generate text by **repeatedly sampling the next word conditioned on the previous choices**.

1. Feed the beginning-of-sentence marker `<s>` as the first input.
2. **Sample** a word from the softmax distribution the model outputs.
3. Use the **embedding of that sampled word** as the input at the next time step.
4. Sample the next word in the same way.
5. Continue until the end-of-sentence marker `</s>` is sampled, or a fixed length limit is reached.

"Autoregressive" means that each output becomes part of the input for the next step.

**Why it matters:** text generation underlies any task where a system must produce text: question answering, machine translation, summarisation, dialogue. This area is now often called **generative AI**.

**Priming with context:** instead of starting from `<s>` alone, give the model a **task-appropriate context** first:
- for translation, the source-language sentence,
- for summarisation, the long text to summarise.

The model then generates a continuation conditioned on that context. This is the idea behind encoder-decoder models, and also behind prompting modern LLMs."""),

("e", "Stacked RNNs", "rnn/stacked", "25",
 "What is a stacked RNN and why would we use one?",
 r"""**Stacked RNNs** use the **entire sequence of outputs of one RNN as the input sequence of another**:

- layer 1 reads the word embeddings $\mathbf{x}_1, \dots, \mathbf{x}_n$ and produces hidden states $\mathbf{h}^{(1)}_1, \dots, \mathbf{h}^{(1)}_n$,
- layer 2 reads $\mathbf{h}^{(1)}_1, \dots, \mathbf{h}^{(1)}_n$ and produces $\mathbf{h}^{(2)}_1, \dots, \mathbf{h}^{(2)}_n$,
- and so on. The output of the last layer is the final output.

**Why stack:**
- Stacked RNNs **generally outperform single-layer networks**.
- The initial layers can **induce representations that serve as useful abstractions** for later layers: for example lower layers capturing local, word-level properties and higher layers more abstract, sentence-level ones. Such representations might be hard to learn in a single RNN.

**The cost:** as the number of stacked layers grows, **training costs rise quickly**: more parameters, more computation at every time step, and longer gradient paths.

In practice, two to four layers are common, and stacked bidirectional LSTMs (biLSTMs) were for years the standard encoder for many NLP tasks."""),

("e", "Bidirectional RNNs", "rnn/bidirectional", "26-27",
 "What is a bidirectional RNN and when do we need it?",
 r"""A standard RNN uses only the **left context** to make its prediction at time $t$. But many tasks benefit from the **right context** too. To tag *duck* in "I made her duck **quickly**", the words after it help.

A **bidirectional RNN** combines **two independent RNNs**:
- a **forward** RNN that reads from the start to the end,
- a **backward** RNN that reads from the end to the start.

$$\mathbf{h}^f_t = RNN_{forward}(\mathbf{x}_1, \dots, \mathbf{x}_t)$$

$$\mathbf{h}^b_t = RNN_{backward}(\mathbf{x}_t, \dots, \mathbf{x}_n)$$

$$\mathbf{h}_t = [\mathbf{h}^f_t;\ \mathbf{h}^b_t]$$

The two states are **concatenated** (element-wise addition or multiplication are other options), so $\mathbf{h}_t$ captures **both the left and right context** at each position.

**For sequence classification:** combine the **final** hidden states of the forward and backward passes to represent the whole sequence, and feed that to the classifier.

**When not to use it:** **language modelling and generation**. Predicting the next word must not see the future; a backward pass would read the very word being predicted. Bidirectional RNNs are for tasks where the **whole input is available**: tagging, classification, encoding a source sentence."""),

("e", "Distant information and the limits of simple RNNs", "rnn/distant-information", "29",
 "Why do simple RNNs struggle with sentences like 'The flights the airline was canceling were full'?",
 r"""**Distant information** is critical in many language applications, but simple RNNs find it hard to use information **far from the current point** of processing. Although they have access to the entire preceding sequence, the information in their hidden states tends to be fairly **local**, dominated by the most recent input.

**The example:** *The **flights** the **airline** was canceling **were** full.*

- Predicting **was** after *airline* is easy: the singular *airline* is right there, a strong **local** cue for singular agreement.
- Predicting **were** is hard. The verb must agree with the plural *flights*, which is **distant**, while the singular *airline* is **closer**. The local evidence points the wrong way.

**What we want:** a network that **retains** the distant information (*the subject is plural*) until it is needed, while still processing the intervening words (*the airline was canceling*) correctly.

**The solution:** architectures that **explicitly manage context**, learning to forget information that is no longer needed and to keep information needed later. **LSTMs** are the main example. They are effective for tasks with long-term dependencies such as language modelling, speech recognition and time-series forecasting."""),

("e", "Why RNNs fail to carry information forward", "rnn/vanishing-gradients", "30",
 "What are the two reasons simple RNNs can't carry critical information forward? What is the vanishing gradient problem?",
 r"""**1. The hidden layer has two jobs at once.** The same weights must
- provide information useful for the **current decision**, and
- **update and carry forward** information required for **future** decisions.

These goals conflict: what matters now may push out what will matter later.

**2. Vanishing gradients.** Training must backpropagate the error **back through time**. The hidden layer at time $t$ contributes to the loss at later steps, so its gradient passes through every later step.

In the backward pass, the gradient is **multiplied repeatedly**, once per time step, by the recurrent weights and the activation derivatives. Over long sequences, these repeated multiplications usually drive the gradient **towards zero**. This is the **vanishing gradient problem**. (If the factors are large, gradients can instead **explode**.)

**Consequence:** the error signal from a word that needs distant information barely reaches the early time steps, so the network **never learns** to keep that information.

**The fix:** architectures that **explicitly manage the context over time**, learning to **forget** what is no longer needed and to **remember** what will be needed: the **LSTM**, with a separate context (cell) state and gates."""),

("e", "LSTMs and context management", "rnn/lstm-idea", "31",
 "How do LSTMs solve the problem of managing context over long sequences?",
 r"""**Long short-term memory (LSTM)** networks are extensions of RNNs designed to solve the **context management problem**.

**They split the problem into two subproblems:**
1. **Removing** information that is no longer needed from the context.
2. **Adding** information likely to be needed for later decisions.

**How:**
- An **explicit context layer** (the **cell state** $\mathbf{c}_t$) is added alongside the hidden layer $\mathbf{h}_t$. The cell state is the long-term memory. It is updated mostly by **element-wise** operations rather than full matrix multiplications, so information and gradients can flow along it over many steps without vanishing.
- **Gates** control the flow of information into and out of the units. Each gate has its own weights, applied to the current input and the previous hidden state.

**The three gates:**
- **forget gate:** what to erase from the cell state,
- **input (add) gate:** what new information to write to it,
- **output gate:** what part of the cell state to expose as the hidden state $\mathbf{h}_t$.

This removes the conflict of the simple RNN: the **cell state** carries long-term information, while the **hidden state** serves the current decision."""),

("e", "The design pattern of LSTM gates", "rnn/gate-pattern", "32",
 "What do all the gates in an LSTM have in common, and why do they use a sigmoid?",
 r"""Every LSTM gate follows the **same design pattern**:

1. a **feedforward layer** over the previous hidden state and the current input,
2. followed by a **sigmoid** activation,
3. followed by a **pointwise (element-wise) multiplication** with the layer being gated.

$$\text{gate} = \sigma(W_g\,[\mathbf{h}_{t-1}; \mathbf{x}_t] + \mathbf{b}_g), \qquad \text{gated output} = \text{gate} \odot \text{layer}$$

**Why the sigmoid:** it pushes its outputs towards **0 or 1**. Multiplying a layer element-wise by the sigmoid output therefore acts like a **binary mask**:
- values aligned with mask entries near **1** pass through **nearly unchanged**,
- values aligned with entries near **0** are **essentially erased**,
- intermediate values let through a fraction.

**Why it matters:**
- The mask is computed from the current input and state, so the network **learns when to keep and when to discard** each dimension of its memory.
- Because the sigmoid is smooth, the gates are **differentiable** and are trained with ordinary backpropagation, like every other weight.

The same mechanism, with different weights, implements the forget, input and output gates."""),

("e", "LSTM forget gate: worked example", "rnn/forget-gate-example", "34-36",
 "Can you work through the LSTM forget gate example with c = [1,1,1], h = [1,1] and x = [4]?",
 r"""**Forget gate:**

$$\mathbf{f}_t = \sigma(W^{(f)} \cdot \mathbf{hx}_t), \qquad \mathbf{c}^{\ddagger}_t = \mathbf{c}_{t-1} \odot \mathbf{f}_t$$

where $\mathbf{hx}_t$ is the previous hidden state and the current input concatenated, augmented with a **bias input 1**.

**Inputs:** $\mathbf{c}_{t-1} = [1, 1, 1]$, $\mathbf{h}_{t-1} = [1, 1]$, $\mathbf{x}_t = [4]$, so $\mathbf{hx}_t = [1, 1, 1, 4]$ (bias first).

$$W^{(f)} = \begin{bmatrix} 0 & 1 & 1 & 1 \\ 0 & -1 & -1 & -1 \\ 0 & 0 & 0 & 0 \end{bmatrix}$$

(the first column holds the biases, all 0).

**1. Linear layer:** $W^{(f)} \cdot \mathbf{hx}_t = [1 + 1 + 4,\; -1 - 1 - 4,\; 0] = [6, -6, 0]$

**2. Sigmoid:** $\mathbf{f}_t = [\sigma(6), \sigma(-6), \sigma(0)] = [0.9975, 0.0025, 0.5]$

**3. Mask the cell state:** $\mathbf{c}^{\ddagger}_t = [1, 1, 1] \odot [0.9975, 0.0025, 0.5] = [0.9975, 0.0025, 0.5]$

**Interpretation:** the first memory cell is **kept** almost entirely, the second is **erased** almost entirely, and the third is **halved**. Different cells of memory are forgotten to different degrees, as decided by the learned weights."""),

("e", "LSTM forward pass equations", "rnn/lstm-equations", "37",
 "What is the full sequence of LSTM forward-pass equations?",
 r"""Using the slides' notation, with $\mathbf{hx}_t$ the concatenation of the previous hidden state and the current input (plus bias):

**1. Forget gate:** decide what to erase from the cell state.

$$\mathbf{f}_t = \sigma(W^{(f)}\mathbf{hx}_t), \qquad \mathbf{c}^{\ddagger}_t = \mathbf{c}_{t-1} \odot \mathbf{f}_t$$

**2. Input gate:** decide what to add.

$$\mathbf{i}^{\dagger}_t = \sigma(W^{(i\dagger)}\mathbf{hx}_t) \quad \text{(how much to write)}$$

$$\mathbf{i}^{\ddagger}_t = \tanh(W^{(i\ddagger)}\mathbf{hx}_t) \quad \text{(candidate values, in } [-1, 1])$$

$$\mathbf{i}_t = \mathbf{i}^{\dagger}_t \odot \mathbf{i}^{\ddagger}_t$$

**3. Update the cell state:**

$$\mathbf{c}_t = \mathbf{c}^{\ddagger}_t + \mathbf{i}_t$$

**4. Output gate:** decide what to expose.

$$\mathbf{o}^{\dagger}_t = \sigma(W^{(o\dagger)}\mathbf{hx}_t), \qquad \mathbf{o}^{\ddagger}_t = \tanh(\mathbf{c}_t), \qquad \mathbf{o}_t = \mathbf{o}^{\dagger}_t \odot \mathbf{o}^{\ddagger}_t$$

**5. New hidden state:** $\mathbf{o}_t$ becomes the hidden state passed to the next step (written $\mathbf{h}_{t+1}$ in the slides' notation).

The cell update in step 3 is **additive**, which is what lets information and gradients survive over many time steps."""),

("c", "LSTM cell state vs hidden state", "rnn/cell-vs-hidden", "31, 37",
 "In an LSTM, what's the difference between the cell state c and the hidden state h?",
 r"""**Cell state $\mathbf{c}_t$: the long-term memory (the "explicit context layer").**
- Updated by **forgetting** (element-wise multiplication by the forget gate) and **adding** (element-wise addition of new gated information): $\mathbf{c}_t = \mathbf{c}_{t-1} \odot \mathbf{f}_t + \mathbf{i}_t$.
- No full matrix multiplication or squashing on the path from $\mathbf{c}_{t-1}$ to $\mathbf{c}_t$, so information can be carried **unchanged** for many steps if the forget gate stays near 1. This also lets gradients flow back without vanishing.
- **Internal**: not passed directly to the output layer.

**Hidden state $\mathbf{h}_t$: the working output.**
- Computed from the cell state through the output gate: $\mathbf{h} = \sigma(\cdot) \odot \tanh(\mathbf{c}_t)$.
- **Used for the current decision**: it feeds the output layer (prediction, tag, next word) and the gates at the next step.
- Exposes only the parts of memory relevant **now**.

| | Cell state | Hidden state |
|---|---|---|
| Role | carry information forward | serve the current prediction |
| Update | additive, gated | output gate × tanh(cell) |
| Visible to the next layer | no | yes |

This separation solves the simple RNN's problem of one hidden layer doing **both** jobs at once."""),

("c", "Four RNN architectures for NLP tasks", "rnn/four-architectures", "40",
 "What are the four ways RNNs are arranged for different NLP tasks?",
 r"""| Architecture | Input → output | Example task |
|---|---|---|
| **Sequence labelling** | each input token $x_i$ → an output token $y_i$ | part-of-speech tagging |
| **Sequence classification** | the whole input sequence → one class | sentiment analysis |
| **Language modelling** | previous tokens → the next token | text generation |
| **Encoder-decoder** | input sequence → output sequence of a **different length** | machine translation |

**Details:**
- **Labelling:** one output per time step, same length as the input; loss at every step.
- **Classification:** one output at the end, from the final hidden state or a pooling of all states.
- **Language modelling:** one output per step, but each output predicts the **next** input; trained with teacher forcing and used autoregressively to generate.
- **Encoder-decoder:** **two separate RNNs**. The first maps the input sequence to an intermediate representation called the **context**; the second maps from the context to the output sequence.

The first three use a single network and differ only in **where outputs and losses are attached**. The encoder-decoder is needed when input and output lengths differ and the correspondence between their tokens is indirect."""),

("e", "The encoder-decoder architecture", "rnn/encoder-decoder", "41-42",
 "What is the encoder-decoder (sequence-to-sequence) architecture and what are its components?",
 r"""An **encoder-decoder** (or **sequence-to-sequence**) model takes an input sequence and produces an output sequence **of a different length**. It is used for summarisation, question answering and dialogue, and is particularly popular for **machine translation**, where
- input and output lengths differ, and
- the mapping between input and output tokens can be very **indirect** (word order changes, one word becomes three...).

**Three conceptual components:**

1. **Encoder:** accepts the input $x_{1:n}$ and generates a sequence of **contextualised representations** $h_{1:n}$. LSTMs and transformers can be used.
2. **Context vector** $\mathbf{c}$: a function of $h_{1:n}$ that conveys the **essence of the input** to the decoder.
3. **Decoder:** accepts $\mathbf{c}$ and generates a sequence of hidden states $h_{1:m}$ of **arbitrary length**, from which the output tokens $y_{1:m}$ are produced. It can also be any sequence architecture (RNN, LSTM, transformer).

**Key idea:** separate **understanding** the input (encoder) from **producing** the output (decoder), and connect them through the context. In the basic RNN version, the context is simply the encoder's **final hidden state**."""),

("e", "Basic RNN encoder-decoder for translation", "rnn/basic-seq2seq", "43-47",
 "How does the basic RNN encoder-decoder translate a sentence?",
 r"""**Setup:** the source and target sentences are **concatenated with a separator token** between them.

**Encoder:** an RNN (often a stacked biLSTM) reads the source sentence. Its **final hidden state** $\mathbf{h}^e_n$ is the **context** $\mathbf{c}$, the representation of the whole input.

**Decoder:**
- Uses $\mathbf{c}$ to **initialise its first hidden state**: $\mathbf{h}^d_0 = \mathbf{c}$.
- In the improved version, the context is also **made available at every decoder step**, so it is not forgotten:

$$\mathbf{h}^d_t = g(\hat{y}_{t-1}, \mathbf{h}^d_{t-1}, \mathbf{c})$$

- Each hidden state is conditioned on the **previous hidden state** and the **output generated at the previous step**.
- At each step, a softmax over the vocabulary gives the output distribution, and the most likely word is chosen:

$$\hat{y}_t = \operatorname{argmax}_{w \in V} P(w \mid y_1, \dots, y_{t-1}, x)$$

- Generation continues until an **end-of-sequence** marker is produced.

**Limitation:** everything the decoder knows about the source must pass through the single vector $\mathbf{c}$. For long sentences this is a **bottleneck**, which attention addresses."""),

("e", "Training an encoder-decoder", "rnn/seq2seq-training", "48-49",
 "How is an encoder-decoder model trained for machine translation?",
 r"""**End to end:** the encoder and decoder are trained **together**, as one network, with a single loss.

**Training data:** tuples of **paired strings**, a source and a target. For MT these are sentence pairs and their translations from standard aligned corpora. Each pair is **concatenated with a separator token**.

**Procedure:**
1. The network is given the **source text**.
2. Starting with the separator token, it is trained **autoregressively** to predict the next word of the target.
3. At each target position, the softmax distribution over the vocabulary is used to compute the **cross-entropy loss** for the correct target token.
4. The per-token losses are **averaged** to get the loss for the sentence, and gradients flow back through the decoder **and the encoder**.

**Teacher forcing:** during training, the decoder's input at each step is the **correct gold token**, not its own softmax prediction $\hat{y}_t$. This gives a clean signal at every position.

**At inference time** there is no gold target, so the decoder feeds in **its own** previous output. The difference between training and inference conditions is one reason decoding strategies (such as beam search) matter."""),

("e", "Attention in encoder-decoder models", "rnn/attention", "51-52",
 "What problem does attention solve in RNN encoder-decoders, and how?",
 r"""**The bottleneck problem:** if the context $\mathbf{c}$ is only the encoder's **final hidden state**, all information about the source sentence must pass through that **single fixed vector**. For long sentences, information about early words is weakened or lost.

**Attention** lets the decoder get information from **all the encoder's hidden states**, not just the last one.

**How:**
- The context is still a single **fixed-length** vector, but it is a **weighted sum** of all encoder hidden states: $\mathbf{c} = f(\mathbf{h}^e_1, \dots, \mathbf{h}^e_n)$.
- The weights **focus on ("attend to")** the part of the source that is **relevant to the token the decoder is currently producing**.
- So the context is **no longer static**: each decoding step $i$ gets its own dynamic context $\mathbf{c}_i$:

$$\mathbf{h}^d_i = g(\hat{y}_{i-1}, \mathbf{h}^d_{i-1}, \mathbf{c}_i)$$

**Example:** when translating "the black cat" into French, while producing *chat* the weights concentrate on the encoder state for *cat*; while producing *noir*, on *black*.

Attention made neural MT work well on long sentences. It became the central mechanism of the **transformer** (Chapter 9), which keeps attention and drops the recurrence."""),

("e", "Computing attention weights", "rnn/attention-computation", "53-54",
 "How are the attention weights and the context vector c_i computed in an RNN encoder-decoder?",
 r"""**Step 1: score relevance.** Compare the previous decoder state $\mathbf{h}^d_{i-1}$ with each encoder state $\mathbf{h}^e_j$. The simplest scoring function is **dot-product attention**, which treats relevance as similarity:

$$\text{score}(\mathbf{h}^d_{i-1}, \mathbf{h}^e_j) = \mathbf{h}^d_{i-1} \cdot \mathbf{h}^e_j$$

**Step 2: normalise with a softmax** to get weights $\alpha_{ij}$, the proportional relevance of each encoder state $j$ for decoder step $i$:

$$\alpha_{ij} = \text{softmax}_j\big(\text{score}(\mathbf{h}^d_{i-1}, \mathbf{h}^e_j)\big) = \frac{\exp(\text{score}(\mathbf{h}^d_{i-1}, \mathbf{h}^e_j))}{\sum_k \exp(\text{score}(\mathbf{h}^d_{i-1}, \mathbf{h}^e_k))}$$

The weights are positive and sum to 1.

**Step 3: weighted average** of the encoder states gives a fixed-length context for the current decoder step:

$$\mathbf{c}_i = \sum_j \alpha_{ij}\, \mathbf{h}^e_j$$

**Step 4:** use $\mathbf{c}_i$ as one of the inputs to the next decoder state, $\mathbf{h}^d_i = g(\hat{y}_{i-1}, \mathbf{h}^d_{i-1}, \mathbf{c}_i)$.

The process repeats at every decoding step with new weights. More complex scoring functions add learned parameters, e.g. $\mathbf{h}^d_{i-1} W_s \mathbf{h}^e_j$."""),
]

EVAL = [
("c", "Simple RNN vs LSTM", "rnn/rnn-vs-lstm", "29-32, 37",
 "Summarise the main differences between a simple RNN and an LSTM.",
 r"""**Simple RNN**
- One state, the hidden state: $\mathbf{h}_t = g(U\mathbf{h}_{t-1} + W\mathbf{x}_t)$.
- The same hidden layer must both serve the **current decision** and **carry information forward**.
- The state is **completely rewritten** at every step by a matrix multiplication and a squashing function.
- Backpropagation through time multiplies gradients repeatedly, so they **vanish**. Information is in practice fairly local.

**LSTM**
- Two states: the **cell state** $\mathbf{c}_t$ (long-term memory) and the **hidden state** $\mathbf{h}_t$ (output).
- **Gates** (forget, input, output), each a sigmoid layer used as a soft mask, decide what to erase, what to add and what to expose.
- The cell is updated **additively**: $\mathbf{c}_t = \mathbf{c}_{t-1} \odot \mathbf{f}_t + \mathbf{i}_t$. With the forget gate near 1, information and gradients pass through many steps nearly unchanged.
- Handles long-distance dependencies such as *flights ... were*.

| | Simple RNN | LSTM |
|---|---|---|
| States | $\mathbf{h}$ | $\mathbf{c}$ and $\mathbf{h}$ |
| Weight matrices per layer | 1 set ($U$, $W$) | about 4 sets (3 gates + candidate) |
| Long-range memory | weak | strong |
| Cost | lower | about 4× the computation |

Both are trained by unrolling and backpropagation, and both process sequences one step at a time."""),

("e", "Why RNNs are slow to train on long sequences", "rnn/sequential-bottleneck", "6-9",
 "Why are RNNs hard to parallelise, and why does that matter?",
 r"""**The recurrence is sequential.** To compute $\mathbf{h}_t = g(U\mathbf{h}_{t-1} + W\mathbf{x}_t)$, you need $\mathbf{h}_{t-1}$, which needs $\mathbf{h}_{t-2}$, and so on. The steps of one sequence **must be computed one after another**.

**Consequences:**
- **Forward pass:** for a sequence of length $n$, there are $n$ dependent steps. GPUs are fast at doing many independent operations at once, but here each step must wait for the previous one. The only easy parallelism is across different sequences in a mini-batch.
- **Backward pass:** backpropagation through time also goes step by step, in reverse, and the unrolled graph must keep all $n$ hidden states in memory.
- **Long documents** are therefore slow to process, and are often split into shorter chunks, which cuts long-range context.

**Why it matters historically:** this, together with the difficulty of using distant information, motivated the **transformer** (Chapter 9). Transformers remove the recurrence and use **attention** to relate all positions **at once**. Every position in a sequence can be computed **in parallel** during training, which is what made training on huge corpora, and therefore LLMs, practical."""),

("e", "Gradient flow through the LSTM cell state", "rnn/lstm-gradient-flow", "30-31, 37",
 "Why does the LSTM's cell state help gradients flow back over many time steps?",
 r"""**In a simple RNN**, the gradient flowing from $\mathbf{h}_t$ back to $\mathbf{h}_{t-1}$ passes through the recurrent weight matrix $U$ and the derivative of the activation (e.g. tanh). Over $k$ steps it is multiplied by roughly $k$ such factors. If they are mostly smaller than 1, it **vanishes** exponentially; if larger, it **explodes**.

**In an LSTM**, the cell state is updated by

$$\mathbf{c}_t = \mathbf{c}_{t-1} \odot \mathbf{f}_t + \mathbf{i}_t$$

So the derivative of $\mathbf{c}_t$ with respect to $\mathbf{c}_{t-1}$ along this direct path is just the **forget gate** $\mathbf{f}_t$, applied element-wise:
- **no multiplication by a weight matrix**,
- **no squashing derivative**.

If the network learns to keep the forget gate **close to 1** for a memory cell, the gradient passes back through many steps **almost unchanged**. That is why this path is sometimes called a "highway" for the gradient.

**Effect:** an error at time $t$ (e.g. predicting *were* wrongly) can send a useful signal back to the time step where *flights* was read. The network can therefore **learn** to store that information. The gates themselves decide, from data, how long each piece of memory is kept."""),

("e", "Dot-product attention example", "rnn/attention-example", "53",
 "Compute the attention weights and context vector for decoder state h = [1, 0] and encoder states [1, 0], [0, 1] and [1, 1].",
 r"""**Step 1: dot-product scores** between the decoder state $\mathbf{h}^d = [1, 0]$ and each encoder state:

- $\mathbf{h}^e_1 = [1, 0]$: score $= 1 \cdot 1 + 0 \cdot 0 = 1$
- $\mathbf{h}^e_2 = [0, 1]$: score $= 0$
- $\mathbf{h}^e_3 = [1, 1]$: score $= 1$

**Step 2: softmax** over the scores $[1, 0, 1]$:

$$e^1 = 2.718, \quad e^0 = 1, \quad e^1 = 2.718, \qquad \text{sum} = 6.437$$

$$\alpha = [0.422,\; 0.155,\; 0.422]$$

**Step 3: context vector** as the weighted sum of the encoder states:

$$\mathbf{c} = 0.422\,[1, 0] + 0.155\,[0, 1] + 0.422\,[1, 1] = [0.845,\; 0.578]$$

**Interpretation:** encoder states 1 and 3, which point in a direction similar to the decoder state, receive most of the weight. State 2, which is orthogonal to it, receives the least, but still some, because the softmax never gives exactly 0.

The resulting context is a **blend** dominated by the relevant states, and it changes at every decoding step as the decoder state changes."""),

("e", "Exposure bias", "rnn/exposure-bias", "17, 49",
 "What problem arises because RNN language models are trained with teacher forcing but generate text using their own predictions?",
 r"""**During training (teacher forcing):** at every step, the model is given the **correct** previous tokens from the training data, whatever it predicted.

**During generation:** there is no gold text. The model must feed in **its own** previously generated tokens.

**The mismatch is called exposure bias:**
- the model was **never exposed** during training to histories containing its own mistakes,
- at generation time, one unlikely or wrong word puts it in a context **unlike anything it was trained on**,
- it may then make further errors, which **compound** along the sequence: repetitions, drifting off topic, ungrammatical continuations.

**Why teacher forcing is still used:** without it, early in training the model would be conditioning on nonsense, so learning would be slow and unstable. Teacher forcing also allows every position of a sequence to be trained at once.

**Mitigations:**
- **Scheduled sampling:** gradually replace some gold inputs with the model's own predictions during training.
- **Better decoding:** beam search, or sampling strategies that avoid very unlikely tokens.
- **Larger, better models**, which make fewer early mistakes in the first place.

The same issue applies to the decoder of encoder-decoder models."""),
]

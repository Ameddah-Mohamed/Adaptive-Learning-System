---
Chapter: 08
Topic: Chapter 08 RNNs-LSTMs
Source_Type: Lecture_Slides
Linked_File: Chapter 08_RNNs-LSTMs.pdf
Pages: 55
Extraction: marker-1.10.1 force_ocr + llm(gemini)
---

<!-- Page 1 -->

# **Natural Language Processing**

# Prof. Ahmed Guessoum The National Higher School of AI

**Chapter 8**

Recurrent Neural Networks (RNNs) and Long Short Term Memory Networks (LSTMs)

<!-- Page 2 -->

# Recurrent Neural Networks (RNNs)

<!-- Page 3 -->

### **Recurrent Neural Networks**

- Language is an inherently temporal phenomenon.
  - **C**Language is a **sequence of events over time**.
- This temporal nature is reflected in some language processing algorithms.
  - CSHMM part-of-speech tagging proceeds through the input a word at a time.
  - Text classification tasks don't have this temporal nature. They assume simultaneous access to all aspects of their input.
- The FF networks also assumed simultaneous access, although they also had a simple model for time.
  - words, and then sliding this window over the input.
- RNNs and their variants like LSTMs are deep learning architectures that are an alternative way of representing time.

<!-- Page 4 -->

# **RNNs**

- RNNs have a mechanism that deals directly with the sequential nature of language
- They can handle the temporal nature of language without the use of arbitrary fixed-sized windows.
- The **recurrent network** represents the prior context, in its **recurrent connections**, allowing the model's decision to depend on hundreds of words in the past.
- A recurrent neural network (RNN) is any network that contains a cycle within its network connections,
  - An input value of some unit depends on its own earlier outputs as an input.

<!-- Page 5 -->

# **Recurrent Neural Networks**

- Simple recurrent neural network
- The hidden layer includes a recurrent connection as part of its input.
  - the activation value of the hidden layer depends on the current input as well as the activation value of the hidden layer from the previous time step.

- The *hidden layer from the previous time step* provides a form of **memory**, or **context**, that encodes earlier processing, and decisions can be made at later points in time.
  - This approach does not impose a fixed-length limit on this prior context.
  - The context embodied in the previous hidden layer can include information extending back to the beginning of the sequence.

<!-- Page 6 -->

## **Inference in RNNs**

#### Simple RNN

illustrated as a FF network

• Forward inference (mapping a sequence of inputs to a sequence of outputs) in an RNN is nearly identical to what we've already seen with feedforward networks.

• Once we have the values for the hidden layer, we proceed with the usual computation to generate the output vector.

$$\mathbf{h}_t = g(\mathbf{U}\mathbf{h}_{t-1} + \mathbf{W}\mathbf{x}_t)$$

 $\mathbf{y}_t = f(\mathbf{V}\mathbf{h}_t)$

<!-- Page 7 -->

# **Inference in RNNs**

• The matrices U, V and W are shared across time, while new values for h and y are calculated with each time step.

<!-- Page 8 -->

## **Inference in RNNs**

#### function FORWARDRNN(x, network)

<!-- Page 9 -->

# **Training RNNs**

• Fortunately, with modern computational frameworks and adequate computing resources, there is no need for a specialized approach to training RNNs.

 Unrolling a recurrent network into a feedforward computational graph eliminates any explicit recurrences, allowing the network weights to be trained directly.

• When presented with a specific input sequence, we can generate an unrolled FF network specific to that input, and use that graph to perform forward inference or training via ordinary backpropagation.

time

<!-- Page 10 -->

# **RNNs** as Language Models

<!-- Page 11 -->

# RNNs as Language Models

- Language models predict the next word in a sequence given some preceding context.
- Language models can assign a conditional probability to every possible next word.
- They can also assign *probabilities to entire sequences* by combining these conditional probabilities with the chain rule:

$$P(w_{1:n}) = \prod_{i=1}^{n} P(w_i|w_{< i})$$

<!-- Page 12 -->

# **RNNs as Language Models**

- The **n-gram language models** compute the probability of a word given counts of its occurrence with the n-1 prior words. (Context size is n-1.)
- For the **FF LMs**, the *context size is the window size*.
- RNNs thus *don't have the limited context problem*, since the hidden state can represent information about all of the preceding words.
  - RNN LMs process the input sequence one word at a time, attempting to predict the next word from the current word and the previous hidden state.

<!-- Page 13 -->

# **Forward Inference**

- **Forward inference** is the task, given an input, of running a forward pass on the network to produce a probability distribution over possible outputs (next words).
- The **input sequence**  $X=[x_1,...,x_N]$  consists of a series of words each represented as a *one-hot vector* of size  $|V| \times 1$ ,
- The **output prediction**, y, is a vector representing a probability distribution over the vocabulary.
- At each step, the model uses the word embedding matrix E to retrieve the embedding for the current word, and then combines it with the hidden layer from the previous step to compute a new hidden layer.
- This hidden layer is then used to generate an output layer which is passed through a *softmax* layer to generate a probability distribution over the entire vocabulary.

<!-- Page 14 -->

# **Forward Inference**

• At time t:

$$\mathbf{e}_t = \mathbf{E}\mathbf{x}_t$$
 $\mathbf{h}_t = g(\mathbf{U}\mathbf{h}_{t-1} + \mathbf{W}\mathbf{e}_t)$
 $\mathbf{y}_t = \operatorname{softmax}(\mathbf{V}\mathbf{h}_t)$

- E is embeddings (size:  $d \times |V|$ ),  $x_t$  is one-hot vector (size:  $|V| \times 1$ ) for the word  $w_t$  in the input sequence,  $e_t$  is the embedding (size:  $d \times 1$ ) of the word  $w_t$ .
- $h_t$  is the hidden layer output at time t (size:  $d_h \times 1$ ), W is the weight matrix for the input word (size:  $d_h \times d$ ), U is the weight matrix for the context (size:  $d_h \times d_h$ ).
- V is the weight matrix for the output layer (size:  $|V| \times d_h$ ).
- Vh<sub>t</sub> can be thought of as a set of scores over the vocabulary given the evidence provided in h<sub>t</sub>.
- y<sub>t</sub>: Passing these scores through the softmax normalizes the scores into a probability distribution over the vocabulary.

<!-- Page 15 -->

# **Forward Inference**

• At time t:
$$\mathbf{e}_{t} = \mathbf{E}\mathbf{x}_{t}$$
•  $\mathbf{h}_{t} = g(\mathbf{U}\mathbf{h}_{t-1} + \mathbf{W}\mathbf{e}_{t})$

$$\mathbf{y}_{t} = \operatorname{softmax}(\mathbf{V}\mathbf{h}_{t})$$

• The probability that a particular word k in the vocabulary is the next word at time t is represented by  $y_t[k]$ , the  $k^{th}$  component of  $y_t$ :

$$P(w_{t+1} = k | w_1, ..., w_t) = \mathbf{y}_t[k]$$

• The probability of an entire sequence is just the product of the probabilities of each item in the sequence, where  $y_i[w_i]$  is the probability of the true word  $w_i$  at time step i.

$$P(w_{1:n}) = \prod_{i=1}^{n} P(w_i|w_{1:i-1}) = \prod_{i=1}^{n} \mathbf{y}_i[w_i]$$

<!-- Page 16 -->

# **Training an RNN LM**

- **self-supervision**: To train an RNN as a language model, we take a corpus of text as training material and at each time step t ask the model to predict the next word.
- We train the model to minimize the error in predicting the true next word in the training sequence, using cross-entropy as the loss function.
  - Recall that the cross-entropy loss measures the difference between a predicted probability distribution and the correct distribution.
  - The correct distribution  $y_t$  comes from knowing the next word.
  - At time t the CE loss is the negative log probability the model assigns to the next word in the training sequence.

$$L_{CE}(\hat{\mathbf{y}}_t, \mathbf{y}_t) = -\log \hat{\mathbf{y}}_t[w_{t+1}]$$

<!-- Page 17 -->

# Training an RNN language model

- At each word position t, the model takes the correct sequence of tokens  $w_{1:t}$ , and computes a probability distribution over possible next words to compute the model's loss for next token  $w_{t+1}$ .
  - Then we ignore what the model predicted for the next word and instead use the correct sequence of tokens  $w_{1:t+1}$  to estimate the probability of token  $w_{t+2}$ .
  - The idea that the model use the correct history sequence to predict the next word (rather than feeding the model its best case from the previous time step) is called teacher forcing.

<!-- Page 18 -->

# RNNs for other NLP tasks

<!-- Page 19 -->

# Sequence Labeling

- In **sequence labeling**, the network's task is to assign a label chosen from a small fixed set of labels to each element of a sequence, like *part-of-speech* tagging.
- Part-of-speech tagging as sequence labeling with a simple RNN.
  - Pre-trained word embeddings serve as inputs and a softmax layer provides a probability distribution over the part-of-speech tags as output at each time step.

This RNN represents an unrolled simple recurrent network consisting of an input layer, hidden layer, and output layer at each time step, as well as the shared U, V and W weight matrices that comprise the network.

<!-- Page 20 -->

# RNNs for Sequence Classification Text Classification

- RNNs can **classify entire sequences** rather than the tokens within them.
  - The text to be classified is passed through the RNN a word at a time generating a new hidden layer at each time step.
  - The hidden layer  $h_n$  for the last token of the text constitutes a compressed representation of the entire sequence.

<!-- Page 21 -->

# **RNNs for Text Classification**

- No need intermediate outputs for the words in the sequence preceding the last element.
  - Therefore, there are no loss terms associated with those elements.
  - Instead, the loss function used to train the weights in the network is based entirely on the final text classification task.
  - The output from the softmax output from the feedforward classifier together with a cross- entropy loss drives the training.
  - The error signal from the classification is backpropagated all the way through the weights in the feedforward classifier through, and then through to the three sets of weights in the RNN
- Instead of using just last token h<sub>n</sub> to represent the whole pooling sequence, we can use a *pooling* function of all hidden states h<sub>i</sub>.
- A representation that pools all the n hidden states by taking their element-wise mean:

$$\mathbf{h}_{mean} = \frac{1}{n} \sum_{i=1}^{n} \mathbf{h}_{i}$$

Softmax

FFN

<!-- Page 22 -->

# RNNs for Other NLP Tasks Generation with RNN-Based LMs

- RNN-based language models can also be used to generate text.
  - Text generation is of enormous practical importance any task where a system needs to produce text such as question answering, machine translation, text summarization.
  - Text generation constitutes a new area of AI that is often called **generative AI**.
  - Using a LM to incrementally generate words by repeatedly sampling the next word conditioned on our previous choices is called **autoregressive generation**.
- Sample a word in the output from the softmax distribution that results from using the beginning of sentence marker, <s>, as the first input.
- Use the word embedding for that first word as the input to the network at the next time step, and then sample the next word in the same fashion.
- Continue generating until the end of sentence marker, </s>, is sampled or a fixed length limit is reached.

<!-- Page 23 -->

# **Generation with RNN-Based LMs**

- **Autoregressive generation** architecture is applicable to many NLP applications such as machine translation, summarization, and question answering.
  - The key is to prime the generation component with an appropriate context.
  - Instead of simply using <s> to get things started, we can provide a richer task-appropriate context. For translation, the context is the sentence in the source language; for summarization, it's the long text we want to summarize.

<!-- Page 24 -->

# Stacked and Bidirectional RNN architectures

<!-- Page 25 -->

## **Stacked RNNs**

- Recurrent networks are quite flexible.
  - The entire sequence of outputs from one RNN as an input sequence to another one.

• Stacked RNNs consist of multiple networks where the output of one layer serves

as the input to a subsequent layer.

#### Stacked recurrent networks.

- The output of a lower level serves as the input to higher levels with the output of the last network serving as the final output.
- Stacked RNNs generally outperform single-layer networks.
- As the number of stacks is increased the training costs rise quickly.

The initial layers of stacked networks can induce representations that serve as useful abstractions for further layers—representations that might prove difficult to induce in a single RNN.

<!-- Page 26 -->

#### **Bidirectional RNNs**

- The RNN uses information from the **left context** to make its predictions at time t.
- But many NLP applications may require **right context** in addition to left context.
- A bidirectional RNN combines two independent RNNs, one where the input is processed from the start to the end, and the other from the end to the start.
  - We then concatenate the two representations computed by the networks into a single vector that captures both the left and right contexts of an input at each point in time.

#### A bidirectional RNN

 Separate models are trained in the forward and backward directions, with the output of each model at each time point concatenated to represent the bidirectional state at that time point.

$$h_t^f = RNN_{forward}(x_1, ..., x_t)$$

$$h_t^b = RNN_{backward}(x_t, ..., x_n)$$

 $h_t = [h_t^f; h_t^b]$  # concatenates the outputs of the forward and backward pass;

# Other simple ways to combine them include element-wise addition or multiplication<sub>26</sub>

<!-- Page 27 -->

## **Bidirectional RNNs**

#### A bidirectional RNN for sequence classification:

• The final hidden units from the forward and backward passes are combined to represent the entire sequence.

• This combined representation serves as input to the subsequent

classifier.

<!-- Page 28 -->

<!-- Page 29 -->

- Shortcomings of RNNs: distant information
- *Distant information* is critical to many language applications.
- To train RNNs, it is difficult to make *use of information distant from the current point of processing*.
  - Alhough RNNs access to the entire preceding sequence, the information encoded in hidden states tends to be fairly local, more relevant to the most recent parts of the input.

#### Example: The flights the airline was canceling were full.

- Assigning a high probability to **was** following airline is straightforward since airline provides a strong **local context** for the singular agreement.
- Assigning an appropriate probability to were is quite difficult because
  - the plural flights is quite **distant**,
  - the singular noun airline is closer in the intervening context.
- Ideally, a network should be able to retain the distant information about plural flights until it is needed, while still processing the intermediate parts of the sequence correctly.
- LSTMs are capable of learning and remembering long-term dependencies between time steps in a sequence → they are particularly effective for tasks like speech recognition, language modeling, and time-series forecasting

<!-- Page 30 -->

#### Reasons for the inability of RNNs to carry forward critical information

- 1. The weights in the hidden layer are being asked to perform two tasks simultaneously:
  - provide information useful for the current decision, and
  - updating and carrying forward information required for future decisions.
- 2. Training RNNs needs to backpropagate the error signal back through time.
  - The hidden layer at time t contributes to the loss at the next time step since\nit takes part in that calculation.
  - During the *backward pass of training*, the hidden layers are subject to repeated multiplications, as determined by the length of the sequence.
  - A frequent result of this process: the gradients are eventually driven to zero,
     a situation called the vanishing gradients problem.
- More complex network architectures are designed to *explicitly manage the task of maintaining relevant context over time*,
  - by enabling the network to learn to forget information that is no longer needed and
  - to remember information required for decisions still to come.

<!-- Page 31 -->

- The **long short-term memory (LSTM)** networks, *extensions of RNNs*, are designed *to solve context management problem*.
- LSTMs divide the *context management problem* into two subproblems:
  - removing information no longer needed from the context, and
  - adding information likely to be needed for later decision making.
- LSTMs accomplish the context management problem
  - Adding an **explicit context layer** to the architecture (in addition to the hidden layer), and
  - Using specialized neural units that make use of **gates to control the flow of information** into and out of the units that comprise the network layers.
  - These gates are implemented through the use of additional weights that operate sequentially on the input, and previous hidden layer, and previous context layers.

<!-- Page 32 -->

#### The gates in an LSTM share a common design pattern:

- Each consists of
  - a feedforward layer,
  - followed by a sigmoid activation function,
  - followed by a pointwise multiplication with the layer being gated.
- The sigmoid activation function is preferred because it pushes its outputs to 0 or 1.
- A pointwise multiplication of the sigmoid function output and the layer being gated has an effect similar to that of a *binary mask of the layer*.
- Values in the layer being gated that align with values near 1 in the mask are passed through nearly unchanged; values corresponding to lower values are essentially erased.

<!-- Page 33 -->

# LSTM Architecture (see ML course material)

Slide from "Fundamentals of Machine Learning for Predictive Data Analytics", 2nd Edition John D. Kelleher, Brian Mac Namee, and Aoife D'Arcy, The MIT Press

<!-- Page 34 -->

The following two equations respectively define the calculation of the forget mask for time-step t and the filtering of the cell state by the forget mask.

$$\mathbf{f}_t = \varphi_{sigmoid}(\mathbf{W}^{(f)} \cdot \mathbf{h} \mathbf{x}_t) \tag{112}$$

$$\mathbf{c}^{\ddagger} = \mathbf{c}_{t-1} \odot \mathbf{f}_t \tag{113}$$

<!-- Page 35 -->

**Example**: Consider the following LSTM unit with the inputs and  $W^{(f)}$  matrix (the zeros being the bias terms):

$$\mathbf{c}_{t-1} = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} \mathbf{h}_{t-1} = \begin{bmatrix} 1 \\ 1 \end{bmatrix} \mathbf{x}_t = \begin{bmatrix} 4 \end{bmatrix}$$

$$\mathbf{W}^{(f)} = \begin{bmatrix} 0 & 1 & 1 & 1 \\ 0 & -1 & -1 & -1 \\ 0 & 0 & 0 & 0 \end{bmatrix}$$

<!-- Page 36 -->

Given this context, the processing of the forget gate would be as follows (note that in this calculation  $hx_t$  is augmented with a bias input 1):

$$\underbrace{ \begin{bmatrix} 0 & 1 & 1 & 1 \\ 0 & -1 & -1 & -1 \\ 0 & 0 & 0 & 0 \end{bmatrix}}_{\mathbf{W}^{(f)}} \times \underbrace{ \begin{bmatrix} 1 \\ 1 \\ 1 \\ 4 \end{bmatrix}}_{\mathbf{hx}_t} = \underbrace{ \begin{bmatrix} 6 \\ -6 \\ 0 \end{bmatrix}}_{\mathbf{Z}_t^{(f)}} \rightarrow \varphi_{sigmoid} \rightarrow \underbrace{ \begin{bmatrix} 0.997527377 \\ 0.002472623 \\ 0.5000000000 \end{bmatrix}}_{\mathbf{f}_t}$$

$$\underbrace{ \begin{bmatrix} 0.997527377 \\ 0.002472623 \\ 0.5000000000 \end{bmatrix}}_{\mathbf{f}_t} \circ \underbrace{ \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}}_{\mathbf{C}_{t-1}} = \underbrace{ \begin{bmatrix} 0.997527377 \\ 0.002472623 \\ 0.5000000000 \end{bmatrix}}_{\mathbf{C}_t}$$

<!-- Page 37 -->

Bringing all the LSTM equations together specifies the sequence of calculations that occur in the forward pass of an LSTM.

$$f_{t} = \varphi_{sigmoid}(\mathbf{W}^{(f)} \cdot \mathbf{h} \mathbf{x}_{t})$$

$$\mathbf{c}^{\ddagger}_{t} = \mathbf{c}_{t-1} \odot \mathbf{f}_{t}$$

$$\mathbf{i}^{\dagger}_{t} = \varphi_{sigmoid}(\mathbf{W}^{(i\dagger)} \cdot \mathbf{h} \mathbf{x}_{t})$$

$$\mathbf{i}^{\ddagger}_{t} = \varphi_{tanh}(\mathbf{W}^{(i\ddagger)} \cdot \mathbf{h} \mathbf{x}_{t})$$

$$\mathbf{i}_{t} = \mathbf{i}^{\dagger}_{t} \odot \mathbf{i}^{\ddagger}_{t}$$

$$\mathbf{c}_{t} = \mathbf{c}^{\ddagger}_{t} + \mathbf{i}_{t}$$

$$\mathbf{o}^{\dagger}_{t} = \varphi_{sigmoid}(\mathbf{W}^{(o\dagger)} \cdot \mathbf{h} \mathbf{x}_{t})$$

$$\mathbf{o}^{\ddagger}_{t} = \varphi_{tanh}(\mathbf{c}_{t})$$

$$\mathbf{o}_{t} = \varphi_{tanh}(\mathbf{c}_{t})$$

$$\mathbf{o}_{t} = \mathbf{o}^{\dagger}_{t} \odot \mathbf{o}^{\ddagger}_{t}$$

$$\mathbf{h}_{t+1} = \mathbf{o}_{t}$$

<!-- Page 38 -->

Figure 42: The flow of activations through a long short-term memory unit during forward propagation when  $c_{t-1} = [0.3, 0.6]$ ,  $h_t = [0.1, 0.8]$ , and  $\mathbf{x}_t = [0.9]$ .

<!-- Page 39 -->

<!-- Page 40 -->

#### Four architectures for NLP tasks

In sequence labeling (POS tagging) we map each input token  $x_i$  to an output token  $y_i$ .

In **sequence classification** we map the entire input sequence to a single class.

In **language modeling** we output next token conditioned on previous tokens.

In **encoder-decoder** model we have two separate RNN models,

- First one maps input sequence to intermediate representation, called a context; and
- Second one maps from context to output sequence.

<!-- Page 41 -->

- The **encoder-decoder model** (sometimes called sequence-to-sequence model) takes an input sequence and translates it to an output sequence that is of a different length than the input.
- Encoder-decoder models: have been applied to a wide range of applications including summarization, question answering, and dialogue, but are particularly popular for machine translation
  - input and output sequences can have different lengths and
  - mapping between a token in the input and a token in the output can be very indirect.
- <u>Key idea</u>: use of an encoder network that takes an input sequence and creates a contextualized representation of it, often called the **context**.
  - This context representation is then passed to a decoder which generates a task-specific output sequence.

<!-- Page 42 -->

#### The encoder-decoder architecture

Encoder-decoder networks consist of *three conceptual components*:

- 1. An **encoder** that accepts an input sequence,  $x_{1:n}$ , and generates a corresponding sequence of contextualized representations,  $h_{1:n}$ .
  - LSTMs and transformers can all be employed as encoders.
- 2. A **context vector** c, which is a function of  $h_{1:n}$ , and conveys the essence of the input to the decoder.
- 3. A **decoder**, which accepts c as input and generates an arbitrary length sequence of hidden states  $h_{1:m}$ , from which a corresponding sequence of output states  $y_{1:m}$ , can be obtained.
  - Just as with encoders, decoders can be realized by any kind of sequence architecture (RNNs, LSTMs, transformers).

    Decoder

    Decoder

Encoder

Context

<!-- Page 43 -->

- Translating a single sentence in the basic RNN version of encoder-decoder approach to machine translation.
  - Source and target sentences are concatenated with a separator token in between, and
  - The decoder uses context information from the encoder's last hidden state.

<!-- Page 44 -->

- A formal version of translating a sentence in the basic RNN-based encoder-decoder architecture:
  - The **final hidden state** of the encoder RNN  $\mathbf{h}_{\mathbf{n}}^{\mathbf{e}}$ , serves as the **context c** for the decoder in its role as  $\mathbf{h}_{\mathbf{0}}^{\mathbf{d}}$  in the decoder RNN, and
  - The **context** is also made available to each decoder hidden state.

<!-- Page 45 -->

#### basic RNN-based encoder-decoder architecture

- The purpose of the **encoder** is to generate a contextualized representation of the input.
- This representation is embodied in the *final hidden state of the encoder* **h**<sup>e</sup>, also called c for **context**, and it is then passed to the decoder.
- The encoder can be a single network layer,
  - Stacked architectures (such as stacked biLSTMs) are widely used to represent encoders.

<!-- Page 46 -->

#### basic RNN-based encoder-decoder architecture

- The **decoder** network takes the context and uses it just to initialize the *first hidden state* of the decoder;
  - The first decoder RNN cell would use c as its prior hidden state  $h_0^d$
- The decoder generates a sequence of outputs, an element at a time, until an end-of-sequence marker is generated.
- Each hidden state is conditioned on the previous hidden state and the output generated in the previous state.

<!-- Page 47 -->

Equations for the decoder, with context available at each decoding

- The output vector y at each time step consists of a softmax computation over the set of possible outputs (the vocabulary).
- The most likely output is computed at each time step by taking the argmax over the softmax output:

$$\hat{y_t} = \operatorname{argmax}_{w \in V} P(w|y_1...y_{t-1}, x)$$

<!-- Page 48 -->

# Training the Encoder-Decoder Model

- Encoder-decoder architectures are trained end-to-end.
- Each training example is a tuple of paired strings, a source and a target.
- Concatenated with a separator token, these source-target pairs can now serve as training data.
- For MT, the training data typically consists of sets of sentences and their translations drawn from standard datasets of aligned sentence pairs.
- The network is given the source text and then starting with the separator token is trained autoregressively to predict the next word.

<!-- Page 49 -->

#### basic RNN-based encoder-decoder architecture - Training

#### • Training the basic RNN encoder-decoder approach to machine translation.

Note that in the decoder we usually don't propagate the model's softmax outputs  $\hat{y}_t$ , but use **teacher forcing** to force each input to the correct gold value for training. (During inference, the decoder uses its own estimated output  $\hat{y}_t$  as the input for the next time step  $x_{t+1}$ ).

- The softmax output distribution is computed over  $\hat{y}$  in the decoder in order to compute the loss at each token, which can then be averaged to compute a loss for the sentence.

<!-- Page 50 -->

# **Encoder-Decoder Model with RNNs – Attention**

<!-- Page 51 -->

# **Encoder-Decoder Model with RNNs - Attention**

• Requiring the context c to be only the encoder's final hidden state forces all the information from the entire source sentence to pass through this representational bottleneck.

- The attention mechanism is a solution to the bottleneck problem,
- The **attention mechanism** allows the decoder to get information from all the hidden states of the encoder, not just the last hidden state.
- The context vector c is a single vector that is a function of the hidden states of the encoder, i.e.  $c = f(h_1^e \dots h_n^e)$

<!-- Page 52 -->

# **Encoder-Decoder Model with RNNs - Attention**

- The idea of attention is to create the single <u>fixed-length</u> vector c by taking a weighted sum of all the encoder hidden states.
- The weights focus on ('attend to') a particular part of the source text that is relevant for the token the decoder is currently producing.
- **Attention** thus replaces the static context vector with one that is dynamically derived from the encoder hidden states, different for each token in decoding.

The attention mechanism allows each hidden state of the decoder to see a different, dynamic,

context c<sub>i</sub>, which is a function of all the encoder hidden states.

Thus
$$h_i^d = g(\hat{y}_{i-1}, h_{i-1}^d, c_i)$$

<!-- Page 53 -->

### **Encoder-Decoder Model with RNNs - Attention**

First step in computing ci: compute how much to focus on each encoder state, i.e. how relevant each encoder state is to the decoder state. (Similarity is used.)

- Similarity of j<sup>th</sup> encoder hidden state  $h_j^e$  with (i-1)<sup>th</sup> decoder hidden state  $h_{i-1}^d$  score  $(h_{i-1}^d, h_j^e)$
  - Simple score function is **dot-product attention** implements relevance as similarity:  $score(\mathbf{h}_{i-1}^d, \mathbf{h}_i^e) = \mathbf{h}_{i-1}^d \cdot \mathbf{h}_i^e$
  - To use othese scores, we create a vector of weights  $\alpha_{ij}$ , that tells us the proportional relevance of each encoder hidden state j to the prior hidden decoder state,  $h_i^d$ .

relevance of each encoder hidden state j to the prior hidden decoder state,
$$h_{i-1}^d = \operatorname{softmax}(\operatorname{score}(\mathbf{h}_{i-1}^d, \mathbf{h}_j^e)) = \frac{\exp(\operatorname{score}(\mathbf{h}_{i-1}^d, \mathbf{h}_j^e))}{\sum_k \exp(\operatorname{score}(\mathbf{h}_{i-1}^d, \mathbf{h}_k^e))}$$
.

• We can compute a **fixed-length context vector for the current decoder state** by taking a weighted average over all the encoder hidden states.

$$\mathbf{c}_i = \sum_j \alpha_{ij} \, \mathbf{h}_j^e$$

<!-- Page 54 -->

# **Encoder-Decoder Model with RNNs - Attention**

The encoder-decoder network with attention, focusing on the computation of ci:

- The context value  $c_i$  is one of the inputs to the computation of  $\mathbf{h}_i^d$
- It is computed by taking the weighted sum of all the encoder hidden states, each weighted by their dot product with the prior decoder hidden state  $_{Ld}$

<!-- Page 55 -->

### **Textbook**

Jurafsky, D. and Martin, J.H. (2024) Speech and Language Processing: An Introduction to Natural Language Processing, Computational Linguistics, and Speech Recognition with Language Models (3rd ed. draft), Prentice Hall.

https://web.stanford.edu/~jurafsky/slp3/ed3bookaug20 2024.pdf

The draft version of the 3<sup>rd</sup> edition will be used; it has been updated to include more recent topics such as Vector Semantics and Embeddings, ANNs and Deep Learning for NLP, Transformers, etc.

This course **slides** are largely based on this textbook and its authors' slides with light customisations whenever seen fit.

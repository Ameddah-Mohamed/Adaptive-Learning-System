---
Chapter: 09
Topic: Chapter 09 The Transformer
Source_Type: Lecture_Slides
Linked_File: Chapter 09_The Transformer.pdf
Pages: 69
Extraction: marker-1.10.1 force_ocr + llm(gemini)
---

<!-- Page 1 -->

# **Natural Language Processing**

# Prof. Ahmed Guessoum The National Higher School of AI

**Chapter 9**

The Transformer

<!-- Page 2 -->

# A very approximate timeline

- 1990 Static Word Embeddings
- 2003 Neural Language Model
- 2008 Multi-Task Learning
- 2015 Attention
- 2017 Transformer
- 2018 Contextual Word Embeddings and Pretraining
- 2019 Prompting

<!-- Page 3 -->

#### The Transformer

- It is the standard architecture for building large language models.
- Transformer-based large language models have completely changed the field of speech and language processing.
- We will focus for now on left-to-right (sometimes called *causal* or *autoregressive*) *language modeling*.
- The **transformer** is a neural network with a specific structure that includes a mechanism called **self-attention** or multi-head attention.
- **Attention**: a way to build contextual representations of a token's meaning by *attending to* and integrating information from surrounding tokens, helping the model learn how tokens relate to each other over large spans.

<!-- Page 4 -->

# **Attention**

<!-- Page 5 -->

## Landmark paper!

#### Attention Is All You Need

Niki Parmar\*

Google Research

nikip@google.com

Ashish Vaswani\* Google Brain avaswani@google.com

Llion Jones\* Google Research llion@google.com

Noam Shazeer\* Google Brain noam@google.com

Aidan N. Gomez\* † University of Toronto

aidan@cs.toronto.edu

Illia Polosukhin\* ‡ illia.polosukhin@gmail.com

**Attention**: a way to build contextual representations of a token's meaning by attending to and integrating information from surrounding tokens, helping the model <u>learn how tokens relate to each other over large spans</u>.

Jakob Uszkoreit\*

Google Research

usz@google.com

Łukasz Kaiser\*

Google Brain

lukaszkaiser@google.com

<!-- Page 6 -->

# Landmark paper...

- **Groundbreaking**: The introduction of the Transformer was a breakthrough, as it moved away from earlier approaches like RNNs and LSTMs, offering superior scalability and performance.
- **Pioneering**: The Transformer paper pioneered the use of selfattention and showed how it could replace recurrent structures, which had been dominant for sequential data tasks.
- **Foundational**: The Transformer model is the cornerstone of many of the most powerful language models today, making the paper foundational to modern NLP research.
- **Transformative**: It transformed the landscape of NLP and deep learning, inspiring many subsequent innovations and applications.
- **Seminal**: "Attention is All You Need" is often considered a seminal work, meaning it has had a lasting and profound influence on the field.

<!-- Page 7 -->

# Instead of starting with the big picture

Let's consider the embeddings for an individual word from a particular layer

<!-- Page 8 -->

#### The Transformer

- A transformer has 3 major components:
  - At the center are columns of transformer blocks.
  - Each block is a multilayer network
    - a multi-head attention layer,
    - feedforward network and
    - layer normalization

that maps an input vector  $x_i$  in column i (corresponding to input token i) to an output vector  $h_i$ .

- ◆ The set of n blocks maps an entire context window of input vectors (x<sub>1</sub>, ..., x<sub>n</sub>) to a window of output vectors (h<sub>1</sub>, ..., h<sub>n</sub>) of the same length.
- A column might contain from 12 to 96 or more stacked blocks.

<!-- Page 9 -->

#### The Transformer

- The column of blocks is preceded by the input encoding component, which processes an input token into a contextual vector representation, using
  - an embedding matrix E and
  - a mechanism for encoding token position.
- Each column is followed by a language modeling head, which
  - takes the embedding output by the final transformer block,
  - passes it through an unembedding matrix U and
  - a softmax over the vocabulary to generate a single token for that column.

<!-- Page 10 -->

# Problem with static embeddings (word2vec)

• They are static! I.e. the embedding for a word doesn't reflect how its meaning changes in context.

The chicken didn't cross the road because **it** was too tired

- E.g. word *chicken*: always represented by the same fixed vector.
- A static vector for the word *it* might somehow encode that this is a pronoun used for animals and inanimate entities.

<!-- Page 11 -->

# **Contextual Embedding**

- In context *it* has a much richer meaning. E.g.:
  - 1. The chicken didn't cross the road because it was too tired.
  - 2. The chicken didn't cross the road because it was too wide.

<!-- Page 12 -->

# **Contextual Embedding**

- In context *it* has a much richer meaning. E.g.:
  - 1. The **chicken** didn't cross the road because it was too tired.
  - 2. The chicken didn't cross the **road** because it was too wide.
- So if we are to compute the meaning of this sentence:
  - it the meaning of it should be associated with *chicken* in the first sentence and
  - associated with the *road* in the second one,
  - → sensitive to the context.

<!-- Page 13 -->

# **Contextual Embeddings**

- Intuition: a representation of meaning of a word should be different in different contexts!
- Contextual Embedding: each word has a different vector that expresses different meanings depending on the surrounding words
- How to compute contextual embeddings?
  - Attention

<!-- Page 14 -->

## **Contextual Embeddings**

- Given the possible sentences:
- 1. The chicken didn't cross the road because it was too **tired**
- 2. The chicken didn't cross the road because it was too **wide**
- and the input:

The chicken didn't cross the road because it

- At this point we don't yet know which thing it is going to end up referring to! *chicken* or *road*?
- Other examples:
- 3. **keys** to the cabinet **are** on the table. (syntactic agreement)
- 4. I walked along the **pond**, and noticed one of the trees along the **bank**. (word sense disambiguation)

<!-- Page 15 -->

#### **Intuition of Attention**

- These examples showcase that the contextual words that help us compute the meaning of words in context can be quite far away in the sentence or paragraph.
- **Transformers** can build contextual representations of word meaning, *contextual embeddings*, by integrating the meaning of these helpful contextual words.
- In a transformer, layer by layer, we build up richer and richer contextualized representations of the meanings of input tokens.
- At each layer, we compute the representation of a token *i* by <u>combining</u> <u>information about *i* from the previous layer with information about the neighboring tokens to produce a contextualized representation for each word at each position.</u>
- **Intuition of Attention:** Build up the contextual embedding from a word by selectively integrating information from all the neighboring words.
- We say that a word "attends to" some neighboring words more than others.

<!-- Page 16 -->

#### **Intuition of attention**

#### columns corresponding to input tokens

road

S

Layer k

<!-- Page 17 -->

#### **Attention definition**

- A mechanism for helping compute the embedding for a token by selectively **attending to** and **integrating** information from surrounding tokens (at the previous layer).
- More formally: a method for doing a weighted sum of vectors.

<!-- Page 18 -->

# **Attention is left-to-right**

<!-- Page 19 -->

# Simplified version of attention

Given a sequence of token embeddings:

$$\mathbf{X}_1$$
  $\mathbf{X}_2$   $\mathbf{X}_3$   $\mathbf{X}_4$   $\mathbf{X}_5$   $\mathbf{X}_6$   $\mathbf{X}_7$   $\mathbf{X}_i$

Produce:  $\mathbf{a}_i$  a weighted sum of  $\mathbf{x}_1$  through  $\mathbf{x}_7$  (and  $\mathbf{x}_i$ ) weighted by their similarity to  $\mathbf{x}_i$

$$score(x_i, x_j) = x_i.x_j$$

 $\alpha_{ij} = softmax(score(x_i, x_i))$   $\forall j \leq i$

$$a_i = \sum_{j \le i} \alpha_{ij} x_j$$

<!-- Page 20 -->

# An Actual Attention Head: slightly more complicated

- High-level idea: instead of using vectors (like x<sub>i</sub> and x<sub>4</sub>) directly, we'll represent 3 separate roles each vector x<sub>i</sub> plays:
  - **query**: as *the current element* being compared to the preceding inputs;
  - **key**: as *a preceding input* that is being compared to the current element to determine a similarity;
  - value: a value of a preceding element that gets weighted and summed.

<!-- Page 21 -->

#### **Intuition of attention**

<!-- Page 22 -->

# Attention Head: slightly more complicated

• We'll use matrices to project each vector  $\mathbf{x}_{\underline{i}}$  into a representation of its role as query, key, or value:

query: WQ

key: WK

value: WV

$$\mathbf{q}_i = \mathbf{x}_i \mathbf{W}^{\mathbf{Q}}; \quad \mathbf{k}_i = \mathbf{x}_i \mathbf{W}^{\mathbf{K}}; \quad \mathbf{v}_i = \mathbf{x}_i \mathbf{W}^{\mathbf{V}}$$

<!-- Page 23 -->

## Attention Head: slightly more complicated

• Given these 3 representation of  $\mathbf{x}_i$

$$\mathbf{q}_i = \mathbf{x}_i \mathbf{W}^{\mathbf{Q}}; \quad \mathbf{k}_i = \mathbf{x}_i \mathbf{W}^{\mathbf{K}}; \quad \mathbf{v}_i = \mathbf{x}_i \mathbf{W}^{\mathbf{V}}$$

- To compute the similarity of current element  $\mathbf{x}_i$  with some prior element  $\mathbf{x}_j$ , we'll use dot product between  $\mathbf{q}_i$  and  $\mathbf{k}_i$ .
- And instead of summing up  $\mathbf{x}_j$ , we'll sum up  $\mathbf{v}_j$

<!-- Page 24 -->

# Final equations for one attention head

$$\mathbf{q}_{i} = \mathbf{x}_{i} \mathbf{W}^{\mathbf{Q}}; \quad \mathbf{k}_{j} = \mathbf{x}_{j} \mathbf{W}^{\mathbf{K}}; \quad \mathbf{v}_{j} = \mathbf{x}_{j} \mathbf{W}^{\mathbf{V}}$$

$$\operatorname{score}(\mathbf{x}_{i}, \mathbf{x}_{j}) = \frac{\mathbf{q}_{i} \cdot \mathbf{k}_{j}}{\sqrt{d_{k}}}$$

$$\alpha_{ij} = \operatorname{softmax}(\operatorname{score}(\mathbf{x}_{i}, \mathbf{x}_{j})) \quad \forall j \leq i$$

$$\mathbf{a}_{i} = \sum_{j \leq i} \alpha_{ij} \mathbf{v}_{j}$$

<!-- Page 25 -->

# Calculating the value of a3

Figure 9.4 Calculating the value of a<sub>3</sub>, the third element of a sequence using causal (left-to-right) self-attention.

<!-- Page 26 -->

• W<sup>Q</sup>, W<sup>K</sup>, and W<sup>V</sup> are learned **during the training process** via backpropagation, just like any other learnable parameter in a neural network.

#### Preliminary key points:

- Transformers (and their attention mechanisms) are trained using supervised learning
- A loss function (such as cross-entropy loss) is optimised by adjusting the parameters of the network (including W<sup>Q</sup>, W<sup>K</sup>, and W<sup>V</sup>).
- The goal of the attention mechanism is to compute a *weighted sum* of the values, where the weights are determined by the attention scores (computed from the *queries* and *keys*).
- ◆ **Backpropagation** is used to adjust the weights of W<sup>Q</sup>, W<sup>K</sup>, and W<sup>V</sup>, based on the gradients computed from the loss function.

<!-- Page 27 -->

#### 1. The Setup:

- At each position in a sequence, we have an embedding vector for each token (e.g., **e**<sub>i</sub> for token i).
- The attention mechanism transforms these embeddings into **Query**, **Key**, and **Value** vectors for each token, using the weight matrices W<sup>Q</sup>, W<sup>K</sup>, and W<sup>V</sup>.
- 2. How the Attention Mechanism Works: The input embeddings for a sequence (say,  $e_1,e_2,...,e_n$ ) are transformed into Query, Key, and Value vectors as follows:
  - Query (Q):  $Q_i=W^Q \cdot e_i$  where  $Q_i$  is the query vector for token i, and  $W^Q$  is a learnable weight matrix that transforms the embedding  $e_i$  into the *Query* vector.

<!-- Page 28 -->

- **Key** (**K**):  $K_i = W^K \cdot e_i$  where  $K_i$  is the key vector for token i, and  $W^K$  is a learnable weight matrix that transforms the embedding  $e_i$  into the Key vector.
- ◆ Value (V): V<sub>i</sub>=W<sup>V</sup>·e<sub>i</sub> where Vi is the value vector for token i, and W<sup>V</sup> is a learnable weight matrix that transforms the embedding ei into the Value vector.

<!-- Page 29 -->

- 3. Attention Calculation: For each Query  $Q_i$ , we compute the attention scores by measuring the similarity between  $Q_i$  and the Keys of all tokens (including its own).
  - This is usually done using the dot product (often scaled by the square root of the dimension of the key vectors):

Attention Score(i, j) =
$$\frac{Q_i \cdot K_j}{\sqrt{d_k}}$$

where  $d_k$  is the dimension of the *Key* vector.

• These scores are then passed through a **softmax function** giving:

Attention Weights(i, j) =
$$softmax(\frac{Q_i \cdot K_j}{\sqrt{d_k}})$$

• Finally, the *Value vectors* are weighted by these attention scores to compute the output for the Query Q<sub>i</sub>:

Attention Weights(i) =
$$\sum_{j}^{n} Attention Weights(i, j) \cdot V_{j}$$

<!-- Page 30 -->

#### 4. Training and Backpropagation:

- The goal during training is to minimize a **loss function** (such as cross-entropy loss in the case of language modeling or classification).
- Backpropagation is used to compute the **gradients** of the loss with respect to the model parameters (including W<sup>Q</sup>, W<sup>K</sup>, and W<sup>V</sup>).
- **Gradients**: The gradients indicate how to adjust W<sup>Q</sup>, W<sup>K</sup>, and W<sup>V</sup> to reduce the loss.
- For example, consider the loss with respect to the Query weight matrix  $W^Q$ :  $\frac{\partial L}{\partial W^Q}$
- This gradient tells the model how to adjust W<sup>Q</sup> based on the error between the predicted output and the target.
  - The gradients are then used to update the weights using an optimization algorithm (typically **stochastic gradient descent** or one of its variants, such as **Adam**). The updates are as :  $W^Q = W^Q \eta \frac{\partial L}{\partial W^Q}$  ( $\eta$ : learning rate)
- The same process happens for  $W^K$  and  $W^V$ , with their respective gradients being computed and used to update them.

<!-- Page 31 -->

## Actual Attention: slightly more complicated

- Instead of one attention head, we'll have lots of them (h of them)!
- Intuition: each head might be attending to the context for different purposes
  - Different linguistic relationships or patterns in the context

$$\mathbf{q}_{i}^{c} = \mathbf{x}_{i} \mathbf{W}^{\mathbf{Qc}}; \quad \mathbf{k}_{j}^{c} = \mathbf{x}_{j} \mathbf{W}^{\mathbf{Kc}}; \quad \mathbf{v}_{j}^{c} = \mathbf{x}_{j} \mathbf{W}^{\mathbf{Vc}}; \quad \forall c \quad 1 \leq c \leq h$$

$$\operatorname{score}^{c}(\mathbf{x}_{i}, \mathbf{x}_{j}) = \frac{\mathbf{q}_{i}^{c} \cdot \mathbf{k}_{j}^{c}}{\sqrt{d_{k}}}$$

$$\alpha_{ij}^{c} = \operatorname{softmax}(\operatorname{score}^{c}(\mathbf{x}_{i}, \mathbf{x}_{j})) \quad \forall j \leq i$$

$$\operatorname{head}_{i}^{c} = \sum_{j \leq i} \alpha_{ij}^{c} \mathbf{v}_{j}^{c}$$

 $\mathbf{a}_i = (\mathsf{head}^1 \oplus \mathsf{head}^2 ... \oplus \mathsf{head}^h) \mathbf{W}^O$

MultiHeadAttention( $\mathbf{x}_i, [\mathbf{x}_1, \dots, \mathbf{x}_N]$ ) =  $\mathbf{a}_i$

<!-- Page 32 -->

# Why multi-head attention?

**Different purposes**: Each attention head might learn to attend to different types of contextual relationships or dependencies between tokens. E.g.:

- One attention head might focus on **local** dependencies, paying attention to nearby words or tokens.
- Another head might focus on **long-range dependencies**, capturing relationships between tokens that are far apart in the sequence.
- A third head could focus on **syntax** or **semantics**, attending to grammatical or meaning-related patterns in the text.
- Another head might capture **word alignment** across different phrases or languages in tasks like translation.

<!-- Page 33 -->

### **Multi-head attention**

Project down to d

Concatenate Outputs

Each head attends differently to context

··· <sup>X</sup>i-3 <sup>X</sup>i-2 <sup>X</sup>i-1

<!-- Page 34 -->

### **The Transformer Block**

<!-- Page 35 -->

# Reminder: transformer language model

<!-- Page 36 -->

#### **Inside the transformer Block**

- The self-attention calculation lies at the core of the transformer block
- Recall that the transformer block includes:
  - the self-attention layer,
  - a feedforward layer,
  - residual connections (not mentioned earlier), and
  - normalizing layers ("layer norm").

<!-- Page 37 -->

#### The residual stream

- Here, the processing of an individual token *i* through the transformer block is considered as a single stream of d-dimensional representations for token position *i*.
- This residual stream starts with the original input vector, and the various components read their input from the residual stream and add their output back into the stream.

<!-- Page 38 -->

#### The residual stream

- The *initial vector* for token *i* is passed through a *layer* norm and attention layer, and
- The result is added back into the stream, in this case to the original input vector  $x_i$ .
- This <u>summed vector</u> is again passed through another layer norm and a feedforward layer,
- The output of those is added back into the residual,
- This result, referred to as  $h_i$ , is the output of the transformer block for *token* i.
- In earlier descriptions the **residual stream** was often described as <u>residual connections</u>.

<!-- Page 39 -->

# **Feedforward Layer**

• An FFN layer is needed for nonlinearities

$$FFN(\mathbf{x}_i) = ReLU(\mathbf{x}_i\mathbf{W}_1 + b_1)\mathbf{W}_2 + b_2$$

- A fully-connected 2-layer network (1hidden layer).
- Weights: the same for each token position
   i, but different from layer to layer.
- Dimensionality dff of the hidden layer of the FFN commonly made larger than the model dimensionality d.
- (For example, in the original transformer model, d = 512 and  $d_{ff} = 2048$ .)

<!-- Page 40 -->

# **Layer Norm**

- Vector  $\mathbf{x}_i$  is normalized twice in the transformer block.
- Layer norm applies a normalization operation to a single vector in a hidden layer.
- The normalised vector  $\hat{x}$  has a mean of 0 and standard deviation of 1.  $h_{i-1}$   $h_i$   $h_{i+1}$

$$\mu = \frac{1}{d} \sum_{i=1}^{d} x_{i}$$

$$\sigma = \sqrt{\frac{1}{d} \sum_{i=1}^{d} (x_{i} - \mu)^{2}}$$

$$\hat{\mathbf{x}} = \frac{(\mathbf{x} - \mu)}{\sigma}$$
LayerNorm( $\mathbf{x}$ ) =  $\gamma \frac{(\mathbf{x} - \mu)}{\sigma} + \beta$

Where  $\gamma$  and  $\beta$  are 2 learnable parameter vectors

<!-- Page 41 -->

# Putting together a single transformer block

Function computed by a **transformer block**: broken down with one equation for each component computation, using t (of shape [1 x d]) to stand for transformer.

<!-- Page 42 -->

#### A transformer as a stack of blocks

- A **Transformer** is a stack of these blocks;
- All the vectors are of the same dimensionality d.

<!-- Page 43 -->

#### **Residual Streams & Attention**

- Notice that all parts of the transformer block apply to 1 residual stream (1 token),
- Except attention, which takes information from other tokens.
- Elhage et al. (2021) show that we can view attention heads as literally moving information from the residual stream of a neighboring token into the current stream.

<!-- Page 44 -->

# Parallelizing Attention Computation

<!-- Page 45 -->

# Parrallelizing the Computation

- Recall that the attention computation performed for each token to compute **a**<sub>i</sub> is independent of the computation for each other token.
- This is also true for all the computation in the transformer block, computing h<sub>i</sub> from the input X<sub>i</sub>.
- As such we can easily parallelize the entire computation, taking advantage of efficient matrix multiplication routines.

<!-- Page 46 -->

# Parallelizing computation for a single head

- Indeed, for attention/transformer block we've been computing a **single** output at a **single** time step *i* in a **single** residual stream.
- But, for a single head, we can pack the N tokens of the input sequence into a single matrix  $\mathbf{X}$  of size  $[N \times d]$ .

$$Q = XW^Q$$
;  $K = XW^K$ ;  $V = XW^V$

- Each row of **X** is the embedding of one token of the input.
- **X** can have 1K-32K rows, each of the dimensionality of the embedding *d* (the **model dimension**)

<!-- Page 47 -->

# $\mathbf{Q}\mathbf{K}^{\mathrm{T}}$

• Now we can do a single matrix multiply to combine Q and  $K^T$ . (Result of shape  $[N \times N]$

| q1•k1 | q1·k2 | q1·k3 | q1•k4 |
|-------|-------|-------|-------|
| q2•k1 | q2•k2 | q2•k3 | q2•k4 |
| q3•k1 | q3·k2 | q3·k3 | q3•k4 |
| q4•k1 | q4·k2 | q4•k3 | q4•k4 |

Ν

<!-- Page 48 -->

# Parallelizing attention

- Scale the scores, take the softmax, and then multiply the result by V resulting in a matrix of shape N × d
  - An attention vector for each input token

$$\mathbf{A} = \operatorname{softmax} \left( \operatorname{mask} \left( \frac{\mathbf{Q} \mathbf{K}^{\mathsf{T}}}{\sqrt{d_k}} \right) \right) \mathbf{V}$$

• The entire self-attention step for an entire sequence of N tokens for one head has been reduced to the above computation.

<!-- Page 49 -->

# Masking out the future

$$\mathbf{A} = \operatorname{softmax} \left( \operatorname{mask} \left( \frac{\mathbf{Q} \mathbf{K}^{\mathsf{T}}}{\sqrt{d_k}} \right) \right) \mathbf{V}$$

- What is this *mask* function?
- QK<sup>T</sup> has a score for each query dot every key, including those that follow the query.
- Guessing the next word is pretty simple if you already know it!

<!-- Page 50 -->

# Masking out the future

$$\mathbf{A} = \operatorname{softmax} \left( \operatorname{mask} \left( \frac{\mathbf{Q} \mathbf{K}^{\mathsf{T}}}{\sqrt{d_k}} \right) \right) \mathbf{V}$$

- Add –∞ to cells in the upper triangle
- The softmax will turn it to 0

| q1•k1 | -∞    | -8    | -∞    |
|-------|-------|-------|-------|
| q2•k1 | q2•k2 | -8    | -&    |
| q3·k1 | q3·k2 | q3·k3 | -∞    |
| q4•k1 | q4·k2 | q4•k3 | q4•k4 |

Ν

<!-- Page 51 -->

# Attention is quadratic

$$\mathbf{A} = \operatorname{softmax} \left( \operatorname{mask} \left( \frac{\mathbf{Q} \mathbf{K}^{\mathsf{T}}}{\sqrt{d_k}} \right) \right) \mathbf{V}$$

N

- Attention is quadratic in the length of the input.
- → expensive to compute attention over very long documents (like entire novels).
- Nonetheless modern LLMs
   manage to use quite long contexts
   of thousands or tens of thousands
   of tokens.

| q1•k1 | -∞    | -∞    | -∞    |
|-------|-------|-------|-------|
| q2•k1 | q2•k2 | -∞    | -∞    |
| q3·k1 | q3·k2 | q3·k3 | -∞    |
| q4•k1 | q4·k2 | q4•k3 | q4·k4 |

Ν

<!-- Page 52 -->

# Schematic of the attention computation for a single attention head in parallel

<!-- Page 53 -->

# Parallelizing Multi-head Attention

• Thus for each head i

$$\begin{aligned} \mathbf{Q^i} &= \mathbf{X} \mathbf{W^{Qi}} \; ; \; \; \mathbf{K^i} \; = \; \mathbf{X} \mathbf{W^{Ki}} \; ; \; \; \mathbf{V^i} = \mathbf{X} \mathbf{W^{Vi}} \\ \mathbf{head}_i &= \mathbf{SelfAttention}(\mathbf{Q^i}, \mathbf{K^i}, \mathbf{V^i}) \; = \; \mathbf{softmax} \left( \frac{\mathbf{Q^i} \mathbf{K^{i^\intercal}}}{\sqrt{d_k}} \right) \mathbf{V^i} \end{aligned}$$

And for all the heads:

MultiHeadAttention(
$$\mathbf{X}$$
) = (head<sub>1</sub>  $\oplus$  head<sub>2</sub>...  $\oplus$  head<sub>h</sub>) $\mathbf{W}^{\mathbf{O}}$

<!-- Page 54 -->

# Parallelizing Multi-head Attention

- The output of each of the h heads is of shape  $N \times dv$  output of the multi-head layer with h heads consists of h matrices of shape  $N \times dv$ .
- To make use of these matrices in further processing, they are concatenated to produce a single output with dimensionality  $N \times hd_v$ .
- Finally, another linear projection  $W^o \in R^{hd_v \times d}$  is used, that reshapes it to the original output dimension for each token.
- Multiplying the concatenated N x h  $d_v$  matrix output by  $W^o \in R^{hd_v \times d}$  yields the self-attention output **A** of shape [N d].

<!-- Page 55 -->

# Parallelizing Multi-head Attention

```
\mathbf{O} = \text{LayerNorm}(\mathbf{X} + \text{MultiHeadAttention}(\mathbf{X}))
\mathbf{H} = \text{LayerNorm}(\mathbf{O} + \text{FFN}(\mathbf{O}))
 • i.e.
T^1 = MultiHeadAttention(X)
T^2 = X + T^1
T^3 = LayerNorm(T^2)
T^4 = FFN(T^3)
T^5 = T^4 + T^3
 H = LayerNorm(T^5)
```

• The notation FFN(T<sup>3</sup>) means that the same FFN is applied in parallel to each of the N embedding vectors in the window.

<!-- Page 56 -->

# Input and output: Position embeddings and the Language Model Head

<!-- Page 57 -->

# **Token and Position Embeddings**

- Given N input tokens, the input matrix  $\mathbf{X}$  (of shape  $[N \times d]$ ) has an embedding for each word in the context.
- This embedding is created by adding two distinct embeddings for each input
  - token embedding
  - positional embedding

<!-- Page 58 -->

# **Token Embeddings**

- Embedding matrix E has shape  $[|V| \times d]$ .
  - One row for each of the |V| tokens in the vocabulary.
  - Each word is a row vector of d dimensions
- Given: string "Thanks for all the"
  - 1. Tokenize (e.g. with BPE) and convert into vocab indices w = [5,4000,10532,2224]
  - 2. Select the corresponding rows from E, each row an embedding
    - (row 5, row 4000, row 10532, row 2224).
  - Alternatively, use 1-hot encoding, multiplying E by the 1-hot vectors.

<!-- Page 59 -->

# **Position Embeddings**

- There are many methods, but we'll just describe the simplest: absolute position.
- Goal: learn a position embedding matrix Epos of shape  $[1 \times N]$ .
- Start with randomly initialized embeddings, one for each integer up to some maximum length.
- (i.e., just as we have an embedding for token *fish*, we'll have an embedding for position 3 and position 17).
- As with word embeddings, these position embeddings are learned along with other parameters during training.
- To produce an input embedding that captures positional information, add the word embedding for each input to its corresponding positional embedding.

<!-- Page 60 -->

# Composite embeddings

<!-- Page 61 -->

# **Alternatives to Position Embeddings**

- Potential problem with the *simple absolute position embedding approach:*
  - there will be plenty of training examples for the initial positions in our inputs and
  - correspondingly fewer at the outer length limits.
  - ◆ → These latter embeddings may be poorly trained and may not generalize well during testing.
- Alternative approach to absolute positional embeddings:
  - Choose a static function that maps integer inputs to real-valued vectors in a way that captures the inherent relationships among the positions.
  - That is, it captures the fact that position 4 in an input is more closely related to position 5 than it is to position 17.
  - A combination of sine and cosine functions with differing frequencies was used in the original transformer work.
- Even more complex positional embedding methods exist, such as ones that represent relative position instead of absolute position.

<!-- Page 62 -->

# Language modeling head

• Last component of the transformer: Given a <u>context</u> of words, they assign a <u>probability</u> to each possible <u>next word</u>.

• For transformer language models, the context is the size of the transformer's context window, which can be quite large: 2K, 4K, even 32K tokens for very large models.

<!-- Page 63 -->

# Language modeling head

- Job of language modeling head: take output of the final transformer layer from the last token N and use it to predict the upcoming word at position N+1.
- Unembedding layer: linear layer projects from  $h_N^L$  (shape  $[1 \times d]$ ) to logit vector (score vector).

- Unembedding layer: **Tied** to  $E^T$
- Weight tying, we use the same weights for two different matrices
- Unembedding layer maps from an embedding (shape  $[1 \times d]$ ) to a 1x|V| vector over the vocabulary
- In the learning process, E will be optimized to be good at doing both of these mappings.

<!-- Page 64 -->

# Language modeling head

**Logits**, the score vector u

One score for each of the |V|possible words in the vocabulary V. (Shape  $1 \times |V|$ .)

**Softmax** turns the logits into probabilities over vocabulary. Shape  $1 \times |V|$ .

$$u = h_N^L E^T$$

$$y = softmax(u)$$

<!-- Page 65 -->

#### The final transformer model

<!-- Page 66 -->

#### The final transformer model

<!-- Page 67 -->

# Learning of the Multiple Heads

- After all heads compute their attention results, these are concatenated and passed through a linear transformation to produce the final output.
- The concatenation of the different outputs from all the heads allows the model to use the diverse features that each head has learned.
- Deven if each head individually doesn't produce the same result, the final output benefits from the combination of the distinct insights provided by each head.

<!-- Page 68 -->

# Missed point

- How is dk determined?
- In the context of the **scaled dot-product attention** used in Transformers, **d**<sub>k</sub> is a hyperparameter chosen before training and is typically fixed.
- Usually chosen to be a smaller value than d, the input embedding dimension.
  - For example, if the embedding size d is 512, a common choice for **d**<sub>k</sub> might be 64 or 128.
- The value of **d**<sub>k</sub> controls how much attention each token can "focus on" relative to other tokens in the sequence.
- **d**<sub>k</sub> also affects the complexity of the attention mechanism, as larger values of **d**<sub>k</sub> result in larger matrices and more computation during attention.

<!-- Page 69 -->

#### **Textbook**

Jurafsky, D. and Martin, J.H. (2024) Speech and Language Processing: An Introduction to Natural Language Processing, Computational Linguistics, and Speech Recognition with Language Models (3rd ed. draft), Prentice Hall.

https://web.stanford.edu/~jurafsky/slp3/ed3bookaug20\_2024.pdf

The draft version of the 3<sup>rd</sup> edition will be used; it has been updated to include more recent topics such as Vector Semantics and Embeddings, ANNs and Deep Learning for NLP, Transformers, etc.

This course **slides** are largely based on this textbook and its authors' slides with light customisations whenever seen fit.

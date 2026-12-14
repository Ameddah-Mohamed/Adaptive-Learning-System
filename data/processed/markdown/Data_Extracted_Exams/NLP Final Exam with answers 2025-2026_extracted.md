---
Title: NLP Final 2025-2026
Exam_Type: Final
Academic_Year: 2025-2026
Date: 21/01/2026
Duration: 2 hours
Total_Points: 20.0
Marks_Table:
  Exercise 1: 4.0
  Exercise 2: 7.5
  Exercise 3: 8.5
Source_Type: Past_Exam
Linked_File: NLP Final Exam with answers 2025-2026.pdf
Contains_Solutions: True
Visibility: instructor_only
---

# NLP Final 2025-2026 (with solutions and marking scheme)

## Instructions / header

<!-- {"item_id": "preamble", "points": null, "points_source": null} -->

| The National Higher School of Artificial Intel<br>Natural Language Processing<br>Final Exam 21/01/2026<br>Duration: 2 hours                                                                                                                                                                                                                                       | ligence                                                                       | Exercise 1 Exercise 2 Exercise 3 |       | /4<br>/7.5<br>/8.5 |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|----------------------------------|-------|--------------------|
| <ol> <li>ANSWER ON THESE EXERCISE STATEMENT NOT HAVE ENOUGH, SPACE WRITE ON TSAME PAGE.</li> <li>Use a PEN NOT a PENCIL everywhere. (A penalty use a pencil.)</li> <li>DO NOT USE ANY RED OR PINK (OR RELYOUR ANSWERS!</li> <li>FILL IN ALL THE IDENTIFICATION BOXES IN OTHERWISE PAGES MAY GET MIXED UP.</li> <li>WRITE NEATLY SO AS NOT TO BE PENALI</li> </ol> | THE BACK OF THE y will be applied if you ATED) COLOUR IN ncluding your group! | TOTAL                            |       | /20                |
| Last Name:                                                                                                                                                                                                                                                                                                                                                        | First Name:                                                                   |                                  | Group | #                  |



## Exercise 1 — [4 pts]

<!-- {"item_id": "ex1", "points": 4.0, "points_source": "heading"} -->

****Exercise 1:** 4 points**

Answer the following multiple-choice questions by circling the correct answer. A correct answer gets

the allocated mark for the question; half the mark will be deducted for each incorrect answer.

1. The sigmoid function  $\sigma(z) = \frac{1}{z^2}$  maps real numbers to the (0.1) interval. Which of the following

<!-- solution:start -->
**Solution:**

Exercise 1: 4 points
<!-- solution:end -->

**Marking scheme:**
- Ler C be the number of correct answers.
- The mark for the exercise will be (C / 3) + ((C mod 3)*0.35) where “/” refers to the integer division.



#### Exercise 1 › Question 1

<!-- {"item_id": "ex1/q1", "points": null, "points_source": null} -->

1. The sigmoid function  $\sigma(z) = \frac{1}{1+e^{-z}}$  maps real numbers to the (0,1) interval. Which of the following statements regarding its derivative,  $\sigma'(z)$ , is false?

D) The function is symmetric such that  $\sigma(-z) = 1 - \sigma(z)$ .

- A) The derivative can be expressed purely in terms of the function itself:  $\sigma(z)(1-\sigma(z))$ .
- B) The maximum value of the derivative occurs at z = 0 and is equal to 0.25.
- C) As  $|z| \to \infty$ , the gradient approaches 1, leading to the exploding gradient problem.

<!-- solution:start -->
**Solution:**

Answer 1: C. As  $|z| \to \infty$ , the sigmoid function flattens out (saturates), meaning  $\sigma(z)$  approaches either 0 or 1. Consequently, the derivative  $\sigma(z)(1-\sigma(z))$  approaches 0, not 1. This is known as the vanishing

gradient problem, which can slow down learning significantly for very large or small input values.
<!-- solution:end -->



#### Exercise 1 › Question 2

<!-- {"item_id": "ex1/q2", "points": null, "points_source": null} -->

- 2. In a transformer, what is the primary benefit of representing a sequence as a single matrix X? A) Eliminates Softmax. B) Parallelises computation of all time steps.
  - C) Guarantees no vanishing gradients.

  - D) Reduces complexity to O(n).

<!-- solution:start -->
**Solution:**

Answer 2: B. Unlike RNNs, Transformers don't wait for t-1 to compute t, allowing them to saturate

GPU cores with large matrix multiplications.
<!-- solution:end -->



#### Exercise 1 › Question 3

<!-- {"item_id": "ex1/q3", "points": null, "points_source": null} -->

- 3. In the Skip-gram model with Negative Sampling (SGNS), what is the primary objective during a single training step given a target word w and its context word c?
  - A) To predict the exact identity of the context word c using a Softmax over the entire vocabulary.
    - B) To maximize the probability P(positive|w,c) and minimize P(positive|w,k) for several noise
  - words k. C) To predict the target word w given a window of surrounding context words.
    - D) To minimize the Euclidean distance between the vectors of w and c using a linear regression objective.

<!-- solution:start -->
**Solution:**

Skip-gram with Negative Sampling treats the problem as a binary classification task. It tries to distinguish "real" context pairs (w, c) from "fake" noise pairs (w, k) using a logistic regressionlike objective, which is much more efficient than a full Softmax.
<!-- solution:end -->



#### Exercise 1 › Question 4

<!-- {"item_id": "ex1/q4", "points": null, "points_source": null} -->

- The famous "King Man + Woman ≈ Queen" analogy relies on the property of linear substructure. If we use the cosine similarity to find the answer, what is the formal objective? A)  $\operatorname{argmax}_{x \in V} \cos(x, v_{king} - v_{man} + v_{woman})$
- B)  $\operatorname{argmin}_{x \in V} \left| \left| x \left( v_{king} v_{man} + v_{woman} \right) \right| \right|^2$ 

  - C)  $\operatorname{argmax}_{x \in V} \cos(x, v_{king}) + \cos(x, v_{woman})$

D)  $\operatorname{argmin}_{x \in V} \cos(x, v_{king}) + \cos(x, v_{woman})$

<!-- solution:start -->
**Solution:**

Answer 4: A. We perform the vector arithmetic to find a point in space, then search the vocabulary for the word vector x that has the highest cosine similarity (closest angle) to that calculated point.
<!-- solution:end -->



#### Exercise 1 › Question 5

<!-- {"item_id": "ex1/q5", "points": null, "points_source": null} -->

- What is the "bottleneck problem" in Seq2Seq models? A) It forces attention to frequent words.
- B) It prevents training with BPTT.
- C) It struggles to compress long sequences into a single fixed-size vector.

D) It eliminates vanishing gradients.

<!-- solution:start -->
**Solution:**

Answer 5: C. Forcing all information from a long source sentence into one final vector leads to information loss.
<!-- solution:end -->



#### Exercise 1 › Question 6

<!-- {"item_id": "ex1/q6", "points": null, "points_source": null} -->

- 6. In a Bidirectional RNN, how is the output hidden state  $h_t$  usually formed?
  - B)  $[\overrightarrow{h_t} + \overleftarrow{h_t}]$ C)  $[\overrightarrow{h_t} \cdot \overleftarrow{h_t}]$

<!-- solution:start -->
**Solution:**

Answer 6: C. Concatenation is the standard method to preserve the full context from both the past (forward pass) and the future (backward pass).
<!-- solution:end -->



#### Exercise 1 › Question 7

<!-- {"item_id": "ex1/q7", "points": null, "points_source": null} -->

7. Why can RNNs model arbitrary length dependencies? A) Because of the role the Softmax layer plays. B)  $h_t$  is a recursive function of the entire preceding sequence. C) Fewer parameters.

D) Because RNNs handle the vanishing gradient problem reasonably well.

<!-- solution:start -->
**Solution:**

Answer 7: **B.** The recursive nature means that, in theory,  $h_t$  contains information from every input  $x_1 \dots x_t$ .
<!-- solution:end -->



#### Exercise 1 › Question 8

<!-- {"item_id": "ex1/q8", "points": null, "points_source": null} -->

**8.** Q8. If \$q\$ and \$k\$ are orthogonal, what is the dot-product attention score before scaling? A) 1.0 B) 0 C)  $||q|| \cdot ||k||$ 

D)  $-\infty$

<!-- solution:start -->
**Solution:**

**Answer 8: **B.** By definition, the dot product of orthogonal vectors is zero.**
<!-- solution:end -->



#### Exercise 1 › Question 9

<!-- {"item_id": "ex1/q9", "points": null, "points_source": null} -->

- 9. A student is evaluating a new set of word embeddings (Vector Semantics) using the analogy task. He/she finds that the vector relationship king – man + woman yields a vector closest to Queen. However, when they test the relationship walked - walking + swimming, the closest word is a semantically related but syntactically incorrect term like water instead of swam.
  - What is the most accurate conclusion about the nature of these specific word embeddings?
    - A. The embeddings successfully capture only syntactic analogies.
  - B. The embeddings are under-trained and suffer from a high degree of bias.
- C. The embeddings fail to capture any meaningful linguistic relationships. D. The embeddings successfully capture only semantic analogies.

<!-- solution:start -->
**Solution:**

Answer 9: **D.** The King-Man+Woman  $\rightarrow$  Queen analogy is a classic example of a semantic analogy (relationship between meanings). The walked-walking+swimming → swam analogy is a syntactic analogy (relationship between grammatical forms). The successful result for the semantic task and the failure for the syntactic task (yielding a semantically related word like 'water' instead of a syntactically correct one like 'swam') indicates that these specific embeddings are better at capturing semantic properties (word meaning relationships) than syntactic properties (grammatical relationships) in their vector space.
<!-- solution:end -->



#### Exercise 1 › Question 10

<!-- {"item_id": "ex1/q10", "points": null, "points_source": null} -->

Neural Networks (RNNs) in training and inference, especially for long sequences. What is the primary architectural feature of the Transformer that enables the computation of token representations for an entire input sequence to be performed simultaneously?

10. The Transformer architecture achieves significant computational speed-up over traditional Recurrent

- A) The replacement of recurrent layers with Self-Attention and Feedforward layers.

  - The use of a fixed-size embedding for all tokens.
- C) The inclusion of a Language Modeling Head for next token prediction. D) The application of the Softmax function in the Multi-Head Attention block.

<!-- solution:start -->
**Solution:**

Answer 10: A. The defining characteristic of the Transformer is the complete replacement of recurrence (RNNs/LSTMs) with attention. Recurrent models process a sequence one token at a time, preventing full parallelization. By using Self-Attention (which calculates the dependencies between all token pairs in a sequence simultaneously) and fully connected Feedforward layers, the Transformer allows the computation for all tokens in the input sequence (represented by the matrix X) to be done in parallel within each layer.

This massively reduces training time on modern parallel hardware (GPUs/TPUs).
<!-- solution:end -->



#### Exercise 1 › Question 11

<!-- {"item_id": "ex1/q11", "points": null, "points_source": null} -->

- 11. When using TF-IDF vectors to represent documents for an information retrieval system, what primary linguistic purpose does the IDF component serve? A. To emphasize words that appear frequently within a specific document.
- B. To normalize the document length, preventing long documents from having disproportionately large vectors.
- C. To down-weight common, non-discriminative words that occur across many documents.

D. To measure the co-occurrence of words within a fixed-size window.

<!-- solution:start -->
**Solution:**

Answer 11: C. The TF (Term Frequency) component weights words based on how often they appear in a document. The IDF component,  $IDF_i = log(\frac{N}{df_i})$ , down-weights words that appear in a large number of documents (high Document Frequency,  $df_i$ ). These highly frequent words are typically stopwords or common terms that are not useful for distinguishing one document's topic from another. Thus, IDF primary purpose is to filter out the non-discriminative common words. Answer

12: **D.** The Cross-Entropy Loss  $L_{\text{CE}}$  for a single multi-class example with true label \$y\$ and predicted probabilities  $\hat{\mathbf{v}}$  is:

$$L_{\text{CE}} = -\sum_{k=1}^{K} y_k \log(\widehat{y_k})$$

Where  $y_k$  is 1 for the true class and 0 otherwise (one-hot encoding). Since the true class is Positive ( $y_{Positive} = 1$  and all others are 0), the loss simplifies to:

$$L_{\text{CE}} = -\left(1 \cdot \log(\widehat{y_{\text{Positive}}}) + 0 \cdot \log(\widehat{y_{\text{Neutral}}}) + 0 \cdot \log(\widehat{y_{\text{Negative}}})\right)$$

$$L_{\text{CE}} = -\log(\widehat{y_{\text{Positive}}}) = -\log(0.80)$$
The Cross Entropy Loss only penalizes the model based on the probability assignment.

 $L_{\text{CE}} = -\log(\widehat{y_{\text{Positive}}}) = -\log(0.80)$ The Cross-Entropy Loss only penalizes the model based on the probability assigned to the correct class.
<!-- solution:end -->



#### Exercise 1 › Question 12

<!-- {"item_id": "ex1/q12", "points": null, "points_source": null} -->

- 12. In a neural network for sentiment analysis, the final output layer is passed through a Softmax function. The network yields the following probabilities for the three classes: P(Positive) = 0.8, P(Neutral) =
- 0.15, P(Negative) = 0.05. If the true label for the input text is Positive, what is the network's
- contribution to the total Cross-Entropy Loss for this single example?
  - A.  $-\log(0.15)$
- B.  $-(\log(0.80) + \log(0.15) + \log(0.05))$ 

  - C.  $\log(0.80)$

  - D.  $-\log(0.80)$



## Exercise 2 — [7.5 pts]

<!-- {"item_id": "ex2", "points": 7.5, "points_source": "heading"} -->

****Exercise 2:** 7.5 points**

Consider the following toy corpus:

- "cat sat"
- "dog sat"
- "cat ran"

Vocabulary:  $V = \{cat, dog, sat, ran\}$ Embedding dimension: d = 4

****Token Embeddings****

| Token | $d_0$ | $\mathbf{d}_1$ | $d_2$ | d <sub>3</sub> |
|-------|-------|----------------|-------|----------------|
| cat   | 1     | 0              | 0     | 0              |
| dog   | 0     | 1              | 0     | 0              |
| sat   | 0     | 0              | 1     | 0              |
| ran   | 0     | 0              | 0     | 1              |

<!-- solution:start -->
**Solution:**

**Exercise 2: 7.5 points**

Toy Corpus:

- "cat sat"
- "dog sat"
- "cat ran"

Vocabulary: V = {cat, dog, sat, ran} Embedding dimension: d = 4

**Token Embeddings:**

| Token | d0 | d1 | d2 | d3 |
|-------|----|----|----|----|
| cat   | 1  | 0  | 0  | 0  |
| dog   | 0  | 1  | 0  | 0  |
| sat   | 0  | 0  | 1  | 0  |
| ran   | 0  | 0  | 0  | 1  |
<!-- solution:end -->



### Exercise 2 › Part 1 — [5.5 pts]

<!-- {"item_id": "ex2/part1", "points": 5.5, "points_source": "heading"} -->

**Part 1:**

<!-- solution:start -->
**Solution:**

**Part 1 (5.5 points)**
<!-- solution:end -->



#### Exercise 2 › Part 1 › Question 1

<!-- {"item_id": "ex2/part1/q1", "points": null, "points_source": null} -->

1. For a token at position p, the positional encoding vector PE(p) has value 0.1 at index p and 0 at all other indices.

**For the sentence "cat sat":**

<!-- figure:unverified -->
$$\text{PE}(p)_i = \begin{cases} 0.1 & \text{if } i = p \ 0 & \text{otherwise} \end{cases}$$

<!-- solution:start -->
**Solution:**

**1. Positional Encoding and Input Representation (1 point)**

Rule: For a token at position p, the positional encoding vector PE(p) has value 0.1 at index p of the embedding dimension and 0 at all other indices.

Sentence: "cat sat"
<!-- solution:end -->



##### Exercise 2 › Part 1 › Question 1 › (a) — [0.5 pts]

<!-- {"item_id": "ex2/part1/q1/a", "points": 0.5, "points_source": "heading"} -->

**a) Compute the positional embeddings.**

<!-- solution:start -->
**Solution:**

- a) Positional embeddings: (**0.5 point**, 025 for each)
   cat (position 0): PE(0) = [0.1, 0, 0, 0]
  - cat (position 0): PE(0) = [0.1, 0, 0, 0] - sat (position 1): PE(1) = [0, 0.1, 0, 0]
<!-- solution:end -->



##### Exercise 2 › Part 1 › Question 1 › (b) — [0.5 pts]

<!-- {"item_id": "ex2/part1/q1/b", "points": 0.5, "points_source": "heading"} -->

**b) Compute the final input embeddings matrix X and provide its shape.**

<!-- solution:start -->
**Solution:**

b) Final input embeddings: (0.5 point, 025 for each)

- cat: [1,0,0,0] + [0.1,0,0,0] = [1.1,0,0,0] - sat: [0,0,1,0] + [0,0.1,0,0] = [0,0.1,1,0]

- sat: [0,0,1,0] + [0,0.1,0,0] = [0,0.1,1,0]

Input matrix shape: X = [[1.1,0,0,0],[0,0.1,1,0]] shape = 2x4
<!-- solution:end -->



#### Exercise 2 › Part 1 › Question 2

<!-- {"item_id": "ex2/part1/q2", "points": null, "points_source": null} -->

**2.** Assume that we have a single-head self-attention. Using the input matrix X from Question 1 which represents the sentence "cat sat" and the projection matrices  $W^Q$ ,  $W^K$ ,  $W^V$  and  $W^O$  provided below:

where I  $(4\times4)$  is a  $4\times4$  identity matrix.

 $W^{Q} = W^{K} = I \quad (4 \times 4), \quad W^{V} = W^{O} = 0.5 \cdot I \quad (4 \times 4)$

<!-- solution:start -->
**Solution:**

2. Self-Attention Projections (1.5 points)

Projection matrices: W O = W K = I 4x4, W V = W O = 0.5\*I 4x4
<!-- solution:end -->



##### Exercise 2 › Part 1 › Question 2 › (a) — [0.5 pts]

<!-- {"item_id": "ex2/part1/q2/a", "points": 0.5, "points_source": "rubric_sum"} -->

**a) Write the scaled dot-product self-attention formula.**

<!-- solution:start -->
**Solution:**

a) Scaled dot-product self-attention formula:

If student mention: Output of single attention head = softmax(QK^T / sqrt(d)) V \* Wo it is also fine.

Attention(O,K,V) =  $softmax(OK^T / sqrt(d)) V (0.5 point)$
<!-- solution:end -->

**Marking scheme:**
- (0.5 point)



##### Exercise 2 › Part 1 › Question 2 › (b) — [0.25 pts]

<!-- {"item_id": "ex2/part1/q2/b", "points": 0.25, "points_source": "heading"} -->

**b) What are the initial values of Q, K, and V.**

<!-- solution:start -->
**Solution:**

b) Initial values of Q,K,V: (0.25 point)
Q\_init = K\_init = V\_init = X = [[1.1,0,0,0],[0,0.1,1,0]]
<!-- solution:end -->



##### Exercise 2 › Part 1 › Question 2 › (c) — [0.75 pts]

<!-- {"item_id": "ex2/part1/q2/c", "points": 0.75, "points_source": "heading"} -->

c) What are the values of the projected Q, K, and V after the projection phase.

<!-- solution:start -->
**Solution:**

c) Projected Q,K,V: (0.75 point)

 $Q = X*W_Q = X, K = X*W_K = X, V = X*W_V = 0.5*X = [[0.55,0,0,0],[0,0.05,0.5,0]]$
<!-- solution:end -->



#### Exercise 2 › Part 1 › Question 3

<!-- {"item_id": "ex2/part1/q3", "points": null, "points_source": null} -->

**3. For the same input matrix X representing the sentence "cat sat":**

<!-- solution:start -->
**Solution:**

**3. Attention Scores and Weights (3 points)**
<!-- solution:end -->



##### Exercise 2 › Part 1 › Question 3 › (a) — [1 pt]

<!-- {"item_id": "ex2/part1/q3/a", "points": 1.0, "points_source": "heading"} -->

**a) Compute the attention score matrix (the scaled attention matrix before Softmax is applied).**

<!-- solution:start -->
**Solution:**

a) Attention score matrix: (1 point, 0.5 for doing QK^T and 0.5 for dividing by sqrt(d))

 $S = QK^T / sqrt(d) = 1/2 * [[1.21,0],[0,1.01]] = [[0.605,0],[0,0.505]]$
<!-- solution:end -->

**Marking scheme:**
- (1 point, 0.5 for doing QK^T and 0.5 for dividing by sqrt(d))



##### Exercise 2 › Part 1 › Question 3 › (b) — [0.5 pts]

<!-- {"item_id": "ex2/part1/q3/b", "points": 0.5, "points_source": "heading"} -->

**b) Compute the attention weight matrix (the scaled attention matrix after applying Softmax).**

<!-- solution:start -->
**Solution:**

b) Attention weight matrix (row-wise softmax): (**0.5 points**)

A = [[0.647,0.353],[0.376,0.624]]
<!-- solution:end -->



##### Exercise 2 › Part 1 › Question 3 › (c) — [1 pt]

<!-- {"item_id": "ex2/part1/q3/c", "points": 1.0, "points_source": "heading"} -->

c) Compute the output of the self-attention head (the final output matrix of the self-attention head).

<!-- solution:start -->
**Solution:**

c) Self-attention head output: (1 point, 0.5 for doing Z = A\*V and 0.5 for finding the final output)

 $Z = A*V \approx [[0.356, 0.018, 0.177, 0], [0.207, 0.031, 0.312, 0]]$ 

After output projection W O = 0.5\*I: Z out  $\approx [[0.178, 0.009, 0.089, 0], [0.104, 0.016, 0.156, 0]]$
<!-- solution:end -->

**Marking scheme:**
- (1 point, 0.5 for doing Z = A*V and 0.5 for fifinding the fifinal output)



##### Exercise 2 › Part 1 › Question 3 › (d) — [0.5 pts]

<!-- {"item_id": "ex2/part1/q3/d", "points": 0.5, "points_source": "heading"} -->

d) Explain what the first row in the attention weight matrix (obtained in question b) represents.

<!-- solution:start -->
**Solution:**

d) Meaning of the first raw of the attention weights: (0.5 point)

The first row of the attention weight matrix shows how much the contextualized representation of

the word 'cat' takes from itself and how much it takes from 'sat'.
<!-- solution:end -->



### Exercise 2 › Part 2

<!-- {"item_id": "ex2/part2", "points": null, "points_source": null} -->

**Part 2:**

Consider an encoder-only classification model applied to the sentence "cat sat", using the same embeddings and self-attention mechanism as in Part 1.

**Model Architecture:** The model consists of the following components, applied in order:

<!-- solution:start -->
**Solution:**

**Part 2: Model Architecture and Parameter Counting (2) points)**

Model Architecture:
<!-- solution:end -->



#### Exercise 2 › Part 2 › Question 1

<!-- {"item_id": "ex2/part2/q1", "points": null, "points_source": null} -->

**1. **Token embedding layer** (given in Part 1, no bias)**

<!-- solution:start -->
**Solution:**

**1. Token embedding layer (no bias)**
<!-- solution:end -->



#### Exercise 2 › Part 2 › Question 2

<!-- {"item_id": "ex2/part2/q2", "points": null, "points_source": null} -->

**2. **Positional encoding** (fixed, non-trainable)**

<!-- solution:start -->
**Solution:**

**2. Positional encoding (fixed)**
<!-- solution:end -->



#### Exercise 2 › Part 2 › Question 3

<!-- {"item_id": "ex2/part2/q3", "points": null, "points_source": null} -->

3. Single-head self-attention layer with projection matrices  $W^Q$ ,  $W^K$ ,  $W^V$  and  $W^O$

<!-- solution:start -->
**Solution:**

3. Single-head self-attention layer with W\_Q, W\_K, W\_V, W\_O
<!-- solution:end -->



#### Exercise 2 › Part 2 › Question 4

<!-- {"item_id": "ex2/part2/q4", "points": null, "points_source": null} -->

**4. **Flatten layer** over the output of the self-attention layer.**

<!-- solution:start -->
**Solution:**

**4. Flatten layer over self-attention output**
<!-- solution:end -->



#### Exercise 2 › Part 2 › Question 5

<!-- {"item_id": "ex2/part2/q5", "points": null, "points_source": null} -->

**5. **Dense classification layer** (with bias) followed by softmax. Assume 2 output classes.**

**Making your calculations explicit, compute the following:**

<!-- solution:start -->
**Solution:**

Trainable parameters:

5. Dense classification layer (with bias) followed by softmax (2 output classes)
<!-- solution:end -->



##### Exercise 2 › Part 2 › Question 5 › (a) — [0.5 pts]

<!-- {"item_id": "ex2/part2/q5/a", "points": 0.5, "points_source": "heading"} -->

**a) The number of trainable parameters in the token embedding layer**

<!-- solution:start -->
**Solution:**

a) Token embedding layer: |V|\*d = 4\*4 = 16 (0.5 points)
<!-- solution:end -->



##### Exercise 2 › Part 2 › Question 5 › (b) — [0.5 pts]

<!-- {"item_id": "ex2/part2/q5/b", "points": 0.5, "points_source": "heading"} -->

**b) The number of trainable parameters in the single head self-attention layer.**

<!-- solution:start -->
**Solution:**

b) Single-head self-attention: 4 matrices 4x4 = 16\*4 = 64 (0.5 points)
<!-- solution:end -->



##### Exercise 2 › Part 2 › Question 5 › (c) — [0.5 pts]

<!-- {"item_id": "ex2/part2/q5/c", "points": 0.5, "points_source": "heading"} -->

**c) The number of trainable parameters in the dense classification layer (including bias)**

<!-- solution:start -->
**Solution:**

c) Dense classification layer: Flattened input 2\*4=8, weights 8\*2=16, bias= $2 \rightarrow 18$  (0.5 points)
<!-- solution:end -->



##### Exercise 2 › Part 2 › Question 5 › (d) — [0.5 pts]

<!-- {"item_id": "ex2/part2/q5/d", "points": 0.5, "points_source": "heading"} -->

**d) Total number of trainable parameters in the model**

<!-- solution:start -->
**Solution:**

d) Total trainable parameters: 16 + 64 + 18 = 98 (0.5 points)
<!-- solution:end -->



## Exercise 3 — [8.5 pts]

<!-- {"item_id": "ex3", "points": 8.5, "points_source": "heading"} -->

**Exercise 3: 8.5 points**

<s> the law is bill </s> <s> the law bill passed </s>

The members of a parliament IT committee are trying to train a model to handle their documents, law and amendment proposal texts, etc. At some point, they have the following:

```
The Training Corpus:
       <s> the bill is passed </s>
```

<!-- solution:start -->
**Solution:**

**Exercise 3: 8.5 points**
<!-- solution:end -->



#### Exercise 3 › Question 1.1

<!-- {"item_id": "ex3/q1.1", "points": null, "points_source": null} -->

Question 1.1: The committee is comparing two proposed amendments.

Amendment A: <s> the law is passed </s>

<s> the bill passed </s>

Amendment B:

<!-- solution:start -->
**Solution:**

Question 1.1
<!-- solution:end -->



##### Exercise 3 › Question 1.1 › (1) — [1.25 pts]

<!-- {"item_id": "ex3/q1.1/1", "points": 1.25, "points_source": "rubric_sum"} -->

| 1. | Calculate the Bigram probabilities $P(w_i w_{i-1})$ using the corpus (no smoothing). To do so, fill in |
|----|--------------------------------------------------------------------------------------------------------|
|    | the following table and <b>neatly</b> add as many rows as needed.                                      |

| the following table and neatly add as many rows as needed. |              |       |                   |                  |  |  |
|------------------------------------------------------------|--------------|-------|-------------------|------------------|--|--|
| $w_{i-1}$                                                  | $C(w_{i-1})$ | $w_i$ | $C(w_{i-1}, w_i)$ | $P(w_i w_{i-1})$ |  |  |

<!-- solution:start -->
**Solution:**

**1. Bigram Counts from Corpus**

**Counts from the corpus:**

<s> the bill is passed </s> <s> the law is bill </s>

**<s> the law bill passed </s>**

Bigram Counts  $C(w_{i-1}, w_i)$  and Probabilities: 1.25 points for the correct table.

|    | $w_{i-1}$        | $C(w_{i-1})$ | $(w_i)$ | $C(w_{i-1}, w_i)$ | $P(w_i \  w_{i-1})$ |
|----|------------------|--------------|---------|-------------------|---------------------|
| 1  | < <sub>S</sub> > | 3            | the     | 3                 | 3/3 = 1.0           |
| 2  | the              | 3            | bill    | 1                 | 1/3<br>≈ 0.333      |
| 3  |                  | 3            | law     | 2                 | 2/3 ≈ 0.667         |
| 4  | bill             | 3            | is      | 1                 | 1/3 = 0.33          |
| 5  |                  | 3            | passed  | 1                 | 1/3 = 0.33          |
| 6  |                  | 3            |         | 1                 | 1/3 = 0.33          |
| 7  | 1aw              | 2            | is      | 1                 | 1/2 = 0.5           |
| 8  |                  | 2            | bill    | 1                 | 1/2 = 0.5           |
| 9  | is               | 2            | passed  | 1                 | 1/2 = 0.5           |
| 10 |                  | 2            | bill    | 1                 | 1/2 = 0.5           |
| 11 | passed           | 2            |         | 2                 | 2/2 = 1.0           |
<!-- solution:end -->

**Marking scheme:**
- 1.25 points for the correct table.
- 0.25 if any of the following pairs of rows, numbered here just for marking purposes, is correct; if one row
- in a pair is not totally correct, assign 0 to the pair. The pairs of rows are (1,10),(2,3),(4,5),(6,7),(8,9)



##### Exercise 3 › Question 1.1 › (2) — [0.5 pts]

<!-- {"item_id": "ex3/q1.1/2", "points": 0.5, "points_source": "rubric_sum"} -->

2. Compute the *Perplexity (PP)* for the two amendments (where N is the number of tokens including </s> but excluding <s>).

<!-- solution:start -->
**Solution:**

**2. Perplexity Calculations**

$$PP(W) = \sqrt[N]{\prod_{i=1}^{N} \frac{1}{P(w_i|w_{i-1})}}$$

```
• P(\text{lawlthe}) = 2/3
   • P(isllaw) = 1/2
   • P(\text{passedlis}) = 1/2
   • P(</s > | passed) = 1.0
   Total Probability: P(A) = 1.0 \times 2/3 \times 1/2 \times 1/2 \times 1.0 = 2/12 = 0.1667
                  PP(A) = (2/12)^{-1/5} = \sqrt[5]{6} \approx 1.431 0.25 points
   Perplexity:
Amendment B: <s> the bill passed </s>
                                                       (N = 4)
   • P(\text{thel} < s >) = 1.0
   • P(\text{bill|the}) = 1/3
   • P(passed|bill) = 1/3
   • P(</s > | passed) = 1.0
```

 $PP(B) = (1/9)^{-1/4} = \sqrt[4]{9} \approx 1.732$  0.25 points

Total Probability:  $P(B) = 1.0 \times 1/3 \times 1/3 \times 1.0 = 1/9 \approx 0.111$ 

Amendment A:  $\langle s \rangle$  the law is passed  $\langle s \rangle$  (N = 5)

• P(thel < s >) = 1.0

Perplexity:
<!-- solution:end -->

**Marking scheme:**
- 0.25 points
- 0.25 points



##### Exercise 3 › Question 1.1 › (3) — [0.25 pts]

<!-- {"item_id": "ex3/q1.1/3", "points": 0.25, "points_source": "heading"} -->

**3. Which sequence does the model "prefer"? Briefly explain.**

<!-- solution:start -->
**Solution:**

**3. Comparison and Interpretation 0.25 points• $PP(A) \approx 1.431$**

•  $PP(B) \approx 1.732$

**The model <u>prefers Amendment A</u> because it has lower perplexity.**
<!-- solution:end -->



#### Exercise 3 › Question 1.2 — [0.5 pts]

<!-- {"item_id": "ex3/q1.2", "points": 0.5, "points_source": "heading"} -->

Question 1.2: One smoothing approach is known as Kneser-Ney Smoothing. Its goal is to balance the actual observed frequency of a bigram with the likelihood that a word is "versatile" enough to appear in new contexts. It uses the formula

$$P_{KN}(w_i|w_{i-1}) = \frac{\max(C(w_{i-1}, w_i) - d, 0)}{C(w_{i-1})} + \lambda(w_{i-1})P_{continuation}(w_i)$$

where:

- d, the Discount, is a small value subtracted from observed counts to "free up" probability mass for unseen words.
- how much of that freed-up probability is assigned to the backup model  $P_{continuation}(w_i)$ . It is higher if the word  $w_{i-1}$  is followed by many different types of words. •  $P_{continuation}(w_i)$ , the Versatility, measures not how frequent  $w_i$  is, but how many different unique
- words precede it. A word that appears in many contexts (like "bill") has a higher versality than a word that only appears after one specific word (like "York" after "New").

•  $\lambda(w_{i-1})$ , the Weight, is the amount of probability mass "freed up" by the discount d. It Controls

<!-- solution:start -->
**Solution:**

****Answer 1.2 (Kneser-Ney Explanation)** 0.5 points**

 $P_{KN}(bill|amendment) > P_{KN}(York|amendment)$ 

$$P_{KN}(w_i|w_{i-1}) = \frac{\max(C(w_{i-1}, w_i) - d, 0)}{C(w_{i-1})} + \lambda(w_{i-1})P_{continuation}(w_i)$$

In the case of an unseen bigram, the first term of the formula is 0. The model relies on P<sub>continuation</sub>.

- **York:** Appears in only 1 unique context type (*New*). Its versatility is very low.
- Bill: Appears in 50 unique context types. Its versatility is very high. Conclusion: Kneser-Ney assumes that a word seen in many different contexts is more likely to appear in a brand-new, unseen context than a word that is "glued" to a single neighbor. Therefore,
<!-- solution:end -->



##### Exercise 3 › Question 1.2 › (4)

<!-- {"item_id": "ex3/q1.2/4", "points": null, "points_source": null} -->

4. In a large legal dataset, the word "York" occurs 500 times, but only in the bigram (New, York). The word "bill" occurs 500 times, but in 50 different bigrams (e.g., (the, bill), (passed, bill), (new, bill)). If the model encounters an unseen bigram, explain why Kneser-Ney will assign a higher probability

to "bill" than to "York".



#### Exercise 3 › Question 2.1

<!-- {"item_id": "ex3/q2.1", "points": null, "points_source": null} -->

Question 2.1: When classifying a 1,000-word parliamentary speech into "Supportive" or "Opposed":

<!-- solution:start -->
**Solution:**

**Answer 2.1 (Naive Bayes)**
<!-- solution:end -->



##### Exercise 3 › Question 2.1 › (1) — [0.5 pts]

<!-- {"item_id": "ex3/q2.1/1", "points": 0.5, "points_source": "rubric_sum"} -->

1. Why does the standard product  $\prod P(w|c)$  lead to numerical underflow?

<!-- solution:start -->
**Solution:**

**Underflow:** Multiplying 1,000 probabilities (each <=1.0) leads to a product so small that it exceeds the precision of floating-point numbers, resulting in it being rounded to zero. 0.5 points
<!-- solution:end -->

**Marking scheme:**
- 0.5 points



##### Exercise 3 › Question 2.1 › (2) — [0.5 pts]

<!-- {"item_id": "ex3/q2.1/2", "points": 0.5, "points_source": "heading"} -->

**2. Rewrite the Naive Bayes decision rule so as to prevent this.**

<!-- solution:start -->
**Solution:**

- 2. Log-Sum Rule:
  - **Rule:**  $c_{NB} = \operatorname{argmax}_{c \in C} [\log P(c) + \sum_{i=1}^{n} \log P(w_i|c)]$
<!-- solution:end -->



##### Exercise 3 › Question 2.1 › (3) — [0.5 pts]

<!-- {"item_id": "ex3/q2.1/3", "points": 0.5, "points_source": "rubric_sum"} -->

3. Assuming all three sentences given in the training corpus are "Supportive", calculate the prior P(Supportive) and the likelihood P(Iaw|Supportive) using the corpus and smoothing.

<!-- solution:start -->
**Solution:**

- Calculations: P(S) = 1.0 (Since all 3 sentences in the training set are Supportive).
- $P_{smoothed}(\text{law}|S) = \frac{count(\text{law}) + 1}{total\_tokens + |V|} = \frac{3}{15 + 5} = 0.15 \quad \text{(Total\_tokens: } 5 + 5 + 5 = 15\text{)}.$
<!-- solution:end -->

**Marking scheme:**
- 0.5 points



#### Exercise 3 › Question 2.2

<!-- {"item_id": "ex3/q2.2", "points": null, "points_source": null} -->

Question 2.2:

<!-- solution:start -->
**Solution:**

**Answer 2.2 (Word2vec & Negative Sampling)**
<!-- solution:end -->



##### Exercise 3 › Question 2.2 › (1) — [0.75 pts]

<!-- {"item_id": "ex3/q2.2/1", "points": 0.75, "points_source": "rubric_sum"} -->

**1. Very briefly explain the principle of Skip-gram with Negative Sampling (SGNS).**

<!-- solution:start -->
**Solution:**

- Given the set of +ve and -ve training instances, and an initial set of embedding vectors, the goal of learning is to adjust those word vectors such that we:
- **Maximize** the similarity of the target word, context word pairs (w,  $c_{pos}$ ) drawn from the positive data

In SGNS, for each positive example we'll take k negative examples, sampling by frequency.

**Minimize** the similarity of the  $(w, c_{neg})$  pairs drawn from the negative data. .
<!-- solution:end -->

**Marking scheme:**
- 0.5 points for a correct explanation of SGNS
- 0.25 points for the correct formula



##### Exercise 3 › Question 2.2 › (2)

<!-- {"item_id": "ex3/q2.2/2", "points": null, "points_source": null} -->

**2. Precisely state the objective function of SGNS.**



#### Exercise 3 › Question 3.1

<!-- {"item_id": "ex3/q3.1", "points": null, "points_source": null} -->

Question 3.1: Consider the sentence: "The bill, which several lobbyists from the capital and various teachers' unions passed around, is flawed."



##### Exercise 3 › Question 3.1 › (1)

<!-- {"item_id": "ex3/q3.1/1", "points": null, "points_source": null} -->

1. Provide the equation for the Forget Gate  $f_t$ , give a brief explanation of its components, and say what is the range of the values of its output.



##### Exercise 3 › Question 3.1 › (2)

<!-- {"item_id": "ex3/q3.1/2", "points": null, "points_source": null} -->

2. Explain how the LSTM's Cell State  $(c_t)$  allows the model to remember that "bill" is singular by the time it reaches the verb "is," whereas a standard RNN would struggle with this.



#### Exercise 3 › Question 4.1 — [0.75 pts]

<!-- {"item_id": "ex3/q4.1", "points": 0.75, "points_source": "rubric_sum"} -->

Question 4.1: To use the CKY algorithm, convert the following "Legislative Grammar" into Chomsky Normal Form (CNF). Show your steps for any transformations you apply and clearly give the resulting grammar.

grammar.

Rule 1: 
$$S \rightarrow NP VP$$

Rule 2:  $NP \rightarrow \text{the } N$ 

Rule 3:  $VP \rightarrow V NP$ 

Rule 4:

 $VP \rightarrow V$

<!-- solution:start -->
**Solution:**

**Answer 4.1**

All the rules are fine except the following two:

**Mixed Terminals and non-terminals (Rule 2):** 

$$NP \rightarrow the \ N$$
 is replaced by  $NP \rightarrow T \ N$  and  $T \rightarrow the$  **0.25 points**

**Unit Production (Rule 4):** 

$$VP \rightarrow V$$
 is illegal.

Since  $V \rightarrow passed$  is in the lexicon, we replace the illegal rule by  $VP \rightarrow passed$ 

**0.25 points**

**Final Grammar:** 

$$S \rightarrow NP \quad VP$$
 $NP \rightarrow T \quad N$ 
 $VP \rightarrow V \quad NP \mid passed$ 
 $NP \rightarrow Adj \quad NP$ 
 $T \rightarrow the$ 
 $N \rightarrow chair \mid bill$ 
 $V \rightarrow passed$ 
 $Det \rightarrow the$ 
 $Adj \rightarrow passed$
<!-- solution:end -->

**Marking scheme:**
- 0.25 points
- 0.25 points
- 0.25 points for stating the entire grammar correctly (with nothing missed nor added)



#### Exercise 3 › Question 4.2 — [1.5 pts]

<!-- {"item_id": "ex3/q4.2", "points": 1.5, "points_source": "heading"} -->

Question 4.2: The lexicon is expanded to allow "passed" as both a Verb (V) and an Adjective (Adj). Lexicon:

```
Det \rightarrow the
```

$$V \rightarrow passed$$
  
 $Adj \rightarrow passed$ 

 $N \rightarrow chair \mid bill$ 

New Rule:  $NP \rightarrow Adi NP$

<!-- solution:start -->
**Solution:**

**Answer 4.2 1.5 points if all cells are filled in correctly; otherwise, assign a proportional mark based on**

the number of non-terminals correctly filled in the right cells

Input: [0] The [1] chair [2] passed [3] the [4] bill [5]

*[figure — no text layer]*

- The parse tree is shown in Blue. 0.5 points if all arrows are correct; if a reasonable number of correct arrows is found, then 0.25; otherwise 0
- There is no second correct analysis and the students who suggest more than one analysis should be penalized (even if one of them is the correct one.) Note that the S produced after parsing "the chair

passed" is not a correct parse tree since the string has not been completely processed.
<!-- solution:end -->

**Marking scheme:**
- 1.5 points if all cells are filled in correctly; otherwise, assign a proportional mark based on
- the number of non-terminals correctly filled in the right cells
- 0.5 points if all arrows are correct; if a reasonable number of
- correct arrows is found, then 0.25; otherwise 0



##### Exercise 3 › Question 4.2 › (1)

<!-- {"item_id": "ex3/q4.2/1", "points": null, "points_source": null} -->

1. Fill the CKY table for: "The chair passed the bill". Note that if a cell generates the same non-terminal (e.g., NP) from a different split point, label the second instance NP'.



##### Exercise 3 › Question 4.2 › (2)

<!-- {"item_id": "ex3/q4.2/2", "points": null, "points_source": null} -->

2. On the same table, draw backpointer arrows for the two resulting parses. Use Blue arrows for one and Green or black arrows (but not both in the same tree) for the other. (Do not use red).

**Marking scheme:**
- Answers to the exam questions



### Exercise 3 › Part 3

<!-- {"item_id": "ex3/part3", "points": null, "points_source": null} -->

<!-- solution:start -->
**Solution:**

**Part 3: Sequence Modeling**
<!-- solution:end -->



##### Exercise 3 › Part 3 › (1) — [0.25 pts]

<!-- {"item_id": "ex3/part3/1", "points": 0.25, "points_source": "heading"} -->

<!-- solution:start -->
**Solution:**

1. The Sigmoid-based gate formula:

$$V_f \cdot |$$

$$[h_{t-}]$$

$$0.25 \text{ points}$$

$$f_t = \sigma(W_f \cdot [h_{t-1}, x_t] + b_f)$$

Where:  $\sigma$  is the Sigmoid,  $h_{t-1}$  is the hidden state at time step t-11,  $x_t$  is the input at time step t,  $W_t$  the weight matrix for the gate. The output values of the Sigmoid function are between 0 and 1 0.25 points
<!-- solution:end -->

**Marking scheme:**
- 0.25 points



##### Exercise 3 › Part 3 › (2) — [0.5 pts]

<!-- {"item_id": "ex3/part3/2", "points": 0.5, "points_source": "heading"} -->

<!-- solution:start -->
**Solution:**

**2. Explanation: 0.5 points (0.25 points for each of the 2 bullets below)**

- The Problem: In a standard RNN, the hidden state  $h_t$  is updated via repeated matrix multiplications and non-linear activations (tanh). Over many time steps (like the long clause in the example), the gradient of the initial word ("bill") effectively vanishes, meaning the model "forgets" the subject by the time it reaches the verb.
- gradient of the initial word ("bill") effectively <u>vanishes</u>, meaning the model "forgets" the subject by the time it reaches the verb.
  The LSTM Solution: The Cell State (c<sub>t</sub>) acts as an internal memory. Because the update is additive rather than purely multiplicative (c<sub>t</sub> = f<sub>t</sub> ⊕ c<sub>t-1</sub> + i<sub>t</sub> ⊕ c̃<sub>t</sub>), the information about the

additive rather than purely multiplicative  $(c_t = f_t \odot c_{t-1} + i_t \odot \widetilde{c}_t)$ , the information about the singular noun "bill" can be carried forward through many time steps without being suppressed. The Forget Gate's Role: In this specific sentence, the Forget Gate would remain close to 1 for the "singular" feature, allowing that information to pass through the intervening tokens until it is needed to predict the verb "is."
<!-- solution:end -->

**Marking scheme:**
- 0.5 points (0.25 points for each of the 2 bullets below)


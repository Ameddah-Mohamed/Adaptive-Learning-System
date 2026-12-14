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
Contains_Solutions: False
Visibility: student_safe
---

# NLP Final 2025-2026 (questions only)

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



#### Exercise 1 › Question 1

<!-- {"item_id": "ex1/q1", "points": null, "points_source": null} -->

1. The sigmoid function  $\sigma(z) = \frac{1}{1+e^{-z}}$  maps real numbers to the (0,1) interval. Which of the following statements regarding its derivative,  $\sigma'(z)$ , is false?

D) The function is symmetric such that  $\sigma(-z) = 1 - \sigma(z)$ .

- A) The derivative can be expressed purely in terms of the function itself:  $\sigma(z)(1-\sigma(z))$ .
- B) The maximum value of the derivative occurs at z = 0 and is equal to 0.25.
- C) As  $|z| \to \infty$ , the gradient approaches 1, leading to the exploding gradient problem.



#### Exercise 1 › Question 2

<!-- {"item_id": "ex1/q2", "points": null, "points_source": null} -->

- 2. In a transformer, what is the primary benefit of representing a sequence as a single matrix X? A) Eliminates Softmax. B) Parallelises computation of all time steps.
  - C) Guarantees no vanishing gradients.

  - D) Reduces complexity to O(n).



#### Exercise 1 › Question 3

<!-- {"item_id": "ex1/q3", "points": null, "points_source": null} -->

- 3. In the Skip-gram model with Negative Sampling (SGNS), what is the primary objective during a single training step given a target word w and its context word c?
  - A) To predict the exact identity of the context word c using a Softmax over the entire vocabulary.
    - B) To maximize the probability P(positive|w,c) and minimize P(positive|w,k) for several noise
  - words k. C) To predict the target word w given a window of surrounding context words.
    - D) To minimize the Euclidean distance between the vectors of w and c using a linear regression objective.



#### Exercise 1 › Question 4

<!-- {"item_id": "ex1/q4", "points": null, "points_source": null} -->

- The famous "King Man + Woman ≈ Queen" analogy relies on the property of linear substructure. If we use the cosine similarity to find the answer, what is the formal objective? A)  $\operatorname{argmax}_{x \in V} \cos(x, v_{king} - v_{man} + v_{woman})$
- B)  $\operatorname{argmin}_{x \in V} \left| \left| x \left( v_{king} v_{man} + v_{woman} \right) \right| \right|^2$ 

  - C)  $\operatorname{argmax}_{x \in V} \cos(x, v_{king}) + \cos(x, v_{woman})$

D)  $\operatorname{argmin}_{x \in V} \cos(x, v_{king}) + \cos(x, v_{woman})$



#### Exercise 1 › Question 5

<!-- {"item_id": "ex1/q5", "points": null, "points_source": null} -->

- What is the "bottleneck problem" in Seq2Seq models? A) It forces attention to frequent words.
- B) It prevents training with BPTT.
- C) It struggles to compress long sequences into a single fixed-size vector.

D) It eliminates vanishing gradients.



#### Exercise 1 › Question 6

<!-- {"item_id": "ex1/q6", "points": null, "points_source": null} -->

- 6. In a Bidirectional RNN, how is the output hidden state  $h_t$  usually formed?
  - B)  $[\overrightarrow{h_t} + \overleftarrow{h_t}]$ C)  $[\overrightarrow{h_t} \cdot \overleftarrow{h_t}]$



#### Exercise 1 › Question 7

<!-- {"item_id": "ex1/q7", "points": null, "points_source": null} -->

7. Why can RNNs model arbitrary length dependencies? A) Because of the role the Softmax layer plays. B)  $h_t$  is a recursive function of the entire preceding sequence. C) Fewer parameters.

D) Because RNNs handle the vanishing gradient problem reasonably well.



#### Exercise 1 › Question 8

<!-- {"item_id": "ex1/q8", "points": null, "points_source": null} -->

**8.** Q8. If \$q\$ and \$k\$ are orthogonal, what is the dot-product attention score before scaling? A) 1.0 B) 0 C)  $||q|| \cdot ||k||$ 

D)  $-\infty$



#### Exercise 1 › Question 9

<!-- {"item_id": "ex1/q9", "points": null, "points_source": null} -->

- 9. A student is evaluating a new set of word embeddings (Vector Semantics) using the analogy task. He/she finds that the vector relationship king – man + woman yields a vector closest to Queen. However, when they test the relationship walked - walking + swimming, the closest word is a semantically related but syntactically incorrect term like water instead of swam.
  - What is the most accurate conclusion about the nature of these specific word embeddings?
    - A. The embeddings successfully capture only syntactic analogies.
  - B. The embeddings are under-trained and suffer from a high degree of bias.
- C. The embeddings fail to capture any meaningful linguistic relationships. D. The embeddings successfully capture only semantic analogies.



#### Exercise 1 › Question 10

<!-- {"item_id": "ex1/q10", "points": null, "points_source": null} -->

Neural Networks (RNNs) in training and inference, especially for long sequences. What is the primary architectural feature of the Transformer that enables the computation of token representations for an entire input sequence to be performed simultaneously?

10. The Transformer architecture achieves significant computational speed-up over traditional Recurrent

- A) The replacement of recurrent layers with Self-Attention and Feedforward layers.

  - The use of a fixed-size embedding for all tokens.
- C) The inclusion of a Language Modeling Head for next token prediction. D) The application of the Softmax function in the Multi-Head Attention block.



#### Exercise 1 › Question 11

<!-- {"item_id": "ex1/q11", "points": null, "points_source": null} -->

- 11. When using TF-IDF vectors to represent documents for an information retrieval system, what primary linguistic purpose does the IDF component serve? A. To emphasize words that appear frequently within a specific document.
- B. To normalize the document length, preventing long documents from having disproportionately large vectors.
- C. To down-weight common, non-discriminative words that occur across many documents.

D. To measure the co-occurrence of words within a fixed-size window.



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



### Exercise 2 › Part 1 — [5.5 pts]

<!-- {"item_id": "ex2/part1", "points": 5.5, "points_source": "heading"} -->

**Part 1:**



#### Exercise 2 › Part 1 › Question 1

<!-- {"item_id": "ex2/part1/q1", "points": null, "points_source": null} -->

1. For a token at position p, the positional encoding vector PE(p) has value 0.1 at index p and 0 at all other indices.

**For the sentence "cat sat":**



##### Exercise 2 › Part 1 › Question 1 › (a) — [0.5 pts]

<!-- {"item_id": "ex2/part1/q1/a", "points": 0.5, "points_source": "heading"} -->

**a) Compute the positional embeddings.**



##### Exercise 2 › Part 1 › Question 1 › (b) — [0.5 pts]

<!-- {"item_id": "ex2/part1/q1/b", "points": 0.5, "points_source": "heading"} -->

**b) Compute the final input embeddings matrix X and provide its shape.**



#### Exercise 2 › Part 1 › Question 2

<!-- {"item_id": "ex2/part1/q2", "points": null, "points_source": null} -->

**2.** Assume that we have a single-head self-attention. Using the input matrix X from Question 1 which represents the sentence "cat sat" and the projection matrices  $W^Q$ ,  $W^K$ ,  $W^V$  and  $W^O$  provided below:

where I  $(4\times4)$  is a  $4\times4$  identity matrix.

 $W^{Q} = W^{K} = I \quad (4 \times 4), \quad W^{V} = W^{O} = 0.5 \cdot I \quad (4 \times 4)$



##### Exercise 2 › Part 1 › Question 2 › (a) — [0.5 pts]

<!-- {"item_id": "ex2/part1/q2/a", "points": 0.5, "points_source": "rubric_sum"} -->

**a) Write the scaled dot-product self-attention formula.**



##### Exercise 2 › Part 1 › Question 2 › (b) — [0.25 pts]

<!-- {"item_id": "ex2/part1/q2/b", "points": 0.25, "points_source": "heading"} -->

**b) What are the initial values of Q, K, and V.**



##### Exercise 2 › Part 1 › Question 2 › (c) — [0.75 pts]

<!-- {"item_id": "ex2/part1/q2/c", "points": 0.75, "points_source": "heading"} -->

c) What are the values of the projected Q, K, and V after the projection phase.



#### Exercise 2 › Part 1 › Question 3

<!-- {"item_id": "ex2/part1/q3", "points": null, "points_source": null} -->

**3. For the same input matrix X representing the sentence "cat sat":**



##### Exercise 2 › Part 1 › Question 3 › (a) — [1 pt]

<!-- {"item_id": "ex2/part1/q3/a", "points": 1.0, "points_source": "heading"} -->

**a) Compute the attention score matrix (the scaled attention matrix before Softmax is applied).**



##### Exercise 2 › Part 1 › Question 3 › (b) — [0.5 pts]

<!-- {"item_id": "ex2/part1/q3/b", "points": 0.5, "points_source": "heading"} -->

**b) Compute the attention weight matrix (the scaled attention matrix after applying Softmax).**



##### Exercise 2 › Part 1 › Question 3 › (c) — [1 pt]

<!-- {"item_id": "ex2/part1/q3/c", "points": 1.0, "points_source": "heading"} -->

c) Compute the output of the self-attention head (the final output matrix of the self-attention head).



##### Exercise 2 › Part 1 › Question 3 › (d) — [0.5 pts]

<!-- {"item_id": "ex2/part1/q3/d", "points": 0.5, "points_source": "heading"} -->

d) Explain what the first row in the attention weight matrix (obtained in question b) represents.



### Exercise 2 › Part 2

<!-- {"item_id": "ex2/part2", "points": null, "points_source": null} -->

**Part 2:**

Consider an encoder-only classification model applied to the sentence "cat sat", using the same embeddings and self-attention mechanism as in Part 1.

**Model Architecture:** The model consists of the following components, applied in order:



#### Exercise 2 › Part 2 › Question 1

<!-- {"item_id": "ex2/part2/q1", "points": null, "points_source": null} -->

**1. **Token embedding layer** (given in Part 1, no bias)**



#### Exercise 2 › Part 2 › Question 2

<!-- {"item_id": "ex2/part2/q2", "points": null, "points_source": null} -->

**2. **Positional encoding** (fixed, non-trainable)**



#### Exercise 2 › Part 2 › Question 3

<!-- {"item_id": "ex2/part2/q3", "points": null, "points_source": null} -->

3. Single-head self-attention layer with projection matrices  $W^Q$ ,  $W^K$ ,  $W^V$  and  $W^O$



#### Exercise 2 › Part 2 › Question 4

<!-- {"item_id": "ex2/part2/q4", "points": null, "points_source": null} -->

**4. **Flatten layer** over the output of the self-attention layer.**



#### Exercise 2 › Part 2 › Question 5

<!-- {"item_id": "ex2/part2/q5", "points": null, "points_source": null} -->

**5. **Dense classification layer** (with bias) followed by softmax. Assume 2 output classes.**

**Making your calculations explicit, compute the following:**



##### Exercise 2 › Part 2 › Question 5 › (a) — [0.5 pts]

<!-- {"item_id": "ex2/part2/q5/a", "points": 0.5, "points_source": "heading"} -->

**a) The number of trainable parameters in the token embedding layer**



##### Exercise 2 › Part 2 › Question 5 › (b) — [0.5 pts]

<!-- {"item_id": "ex2/part2/q5/b", "points": 0.5, "points_source": "heading"} -->

**b) The number of trainable parameters in the single head self-attention layer.**



##### Exercise 2 › Part 2 › Question 5 › (c) — [0.5 pts]

<!-- {"item_id": "ex2/part2/q5/c", "points": 0.5, "points_source": "heading"} -->

**c) The number of trainable parameters in the dense classification layer (including bias)**



##### Exercise 2 › Part 2 › Question 5 › (d) — [0.5 pts]

<!-- {"item_id": "ex2/part2/q5/d", "points": 0.5, "points_source": "heading"} -->

**d) Total number of trainable parameters in the model**



## Exercise 3 — [8.5 pts]

<!-- {"item_id": "ex3", "points": 8.5, "points_source": "heading"} -->

**Exercise 3: 8.5 points**

<s> the law is bill </s> <s> the law bill passed </s>

The members of a parliament IT committee are trying to train a model to handle their documents, law and amendment proposal texts, etc. At some point, they have the following:

```
The Training Corpus:
       <s> the bill is passed </s>
```



#### Exercise 3 › Question 1.1

<!-- {"item_id": "ex3/q1.1", "points": null, "points_source": null} -->

Question 1.1: The committee is comparing two proposed amendments.

Amendment A: <s> the law is passed </s>

<s> the bill passed </s>

Amendment B:



##### Exercise 3 › Question 1.1 › (1) — [1.25 pts]

<!-- {"item_id": "ex3/q1.1/1", "points": 1.25, "points_source": "rubric_sum"} -->

| 1. | Calculate the Bigram probabilities $P(w_i w_{i-1})$ using the corpus (no smoothing). To do so, fill in |
|----|--------------------------------------------------------------------------------------------------------|
|    | the following table and <b>neatly</b> add as many rows as needed.                                      |

| the following table and neatly add as many rows as needed. |              |       |                   |                  |  |  |
|------------------------------------------------------------|--------------|-------|-------------------|------------------|--|--|
| $w_{i-1}$                                                  | $C(w_{i-1})$ | $w_i$ | $C(w_{i-1}, w_i)$ | $P(w_i w_{i-1})$ |  |  |



##### Exercise 3 › Question 1.1 › (2) — [0.5 pts]

<!-- {"item_id": "ex3/q1.1/2", "points": 0.5, "points_source": "rubric_sum"} -->

2. Compute the *Perplexity (PP)* for the two amendments (where N is the number of tokens including </s> but excluding <s>).



##### Exercise 3 › Question 1.1 › (3) — [0.25 pts]

<!-- {"item_id": "ex3/q1.1/3", "points": 0.25, "points_source": "heading"} -->

**3. Which sequence does the model "prefer"? Briefly explain.**



#### Exercise 3 › Question 1.2 — [0.5 pts]

<!-- {"item_id": "ex3/q1.2", "points": 0.5, "points_source": "heading"} -->

Question 1.2: One smoothing approach is known as Kneser-Ney Smoothing. Its goal is to balance the actual observed frequency of a bigram with the likelihood that a word is "versatile" enough to appear in new contexts. It uses the formula

$$P_{KN}(w_i|w_{i-1}) = \frac{\max(C(w_{i-1}, w_i) - d, 0)}{C(w_{i-1})} + \lambda(w_{i-1})P_{continuation}(w_i)$$

where:

- d, the Discount, is a small value subtracted from observed counts to "free up" probability mass for unseen words.
- how much of that freed-up probability is assigned to the backup model  $P_{continuation}(w_i)$ . It is higher if the word  $w_{i-1}$  is followed by many different types of words. •  $P_{continuation}(w_i)$ , the Versatility, measures not how frequent  $w_i$  is, but how many different unique
- words precede it. A word that appears in many contexts (like "bill") has a higher versality than a word that only appears after one specific word (like "York" after "New").

•  $\lambda(w_{i-1})$ , the Weight, is the amount of probability mass "freed up" by the discount d. It Controls



##### Exercise 3 › Question 1.2 › (4)

<!-- {"item_id": "ex3/q1.2/4", "points": null, "points_source": null} -->

4. In a large legal dataset, the word "York" occurs 500 times, but only in the bigram (New, York). The word "bill" occurs 500 times, but in 50 different bigrams (e.g., (the, bill), (passed, bill), (new, bill)). If the model encounters an unseen bigram, explain why Kneser-Ney will assign a higher probability

to "bill" than to "York".



#### Exercise 3 › Question 2.1

<!-- {"item_id": "ex3/q2.1", "points": null, "points_source": null} -->

Question 2.1: When classifying a 1,000-word parliamentary speech into "Supportive" or "Opposed":



##### Exercise 3 › Question 2.1 › (1) — [0.5 pts]

<!-- {"item_id": "ex3/q2.1/1", "points": 0.5, "points_source": "rubric_sum"} -->

1. Why does the standard product  $\prod P(w|c)$  lead to numerical underflow?



##### Exercise 3 › Question 2.1 › (2) — [0.5 pts]

<!-- {"item_id": "ex3/q2.1/2", "points": 0.5, "points_source": "heading"} -->

**2. Rewrite the Naive Bayes decision rule so as to prevent this.**



##### Exercise 3 › Question 2.1 › (3) — [0.5 pts]

<!-- {"item_id": "ex3/q2.1/3", "points": 0.5, "points_source": "rubric_sum"} -->

3. Assuming all three sentences given in the training corpus are "Supportive", calculate the prior P(Supportive) and the likelihood P(Iaw|Supportive) using the corpus and smoothing.



#### Exercise 3 › Question 2.2

<!-- {"item_id": "ex3/q2.2", "points": null, "points_source": null} -->

Question 2.2:



##### Exercise 3 › Question 2.2 › (1) — [0.75 pts]

<!-- {"item_id": "ex3/q2.2/1", "points": 0.75, "points_source": "rubric_sum"} -->

**1. Very briefly explain the principle of Skip-gram with Negative Sampling (SGNS).**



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



##### Exercise 3 › Question 4.2 › (1)

<!-- {"item_id": "ex3/q4.2/1", "points": null, "points_source": null} -->

1. Fill the CKY table for: "The chair passed the bill". Note that if a cell generates the same non-terminal (e.g., NP) from a different split point, label the second instance NP'.



##### Exercise 3 › Question 4.2 › (2)

<!-- {"item_id": "ex3/q4.2/2", "points": null, "points_source": null} -->

2. On the same table, draw backpointer arrows for the two resulting parses. Use Blue arrows for one and Green or black arrows (but not both in the same tree) for the other. (Do not use red).



### Exercise 3 › Part 3

<!-- {"item_id": "ex3/part3", "points": null, "points_source": null} -->



##### Exercise 3 › Part 3 › (1) — [0.25 pts]

<!-- {"item_id": "ex3/part3/1", "points": 0.25, "points_source": "heading"} -->



##### Exercise 3 › Part 3 › (2) — [0.5 pts]

<!-- {"item_id": "ex3/part3/2", "points": 0.5, "points_source": "heading"} -->


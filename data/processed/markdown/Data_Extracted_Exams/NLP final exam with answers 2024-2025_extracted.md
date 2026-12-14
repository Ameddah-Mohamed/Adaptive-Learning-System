---
Title: NLP Final 2024-2025
Exam_Type: Final
Academic_Year: 2024-2025
Date: 22/1/2025
Duration: 2 hours Exercise 3 / 4.5
Total_Points: 20.0
Marks_Table:
  Exercise 1: 5.5
  Exercise 2: 6.0
  Exercise 3: 4.5
  Exercise 4: 4.0
Source_Type: Past_Exam
Linked_File: NLP final exam with answers 2024-2025.pdf
Contains_Solutions: True
Visibility: instructor_only
---

# NLP Final 2024-2025 (with solutions and marking scheme)

## Instructions / header

<!-- {"item_id": "preamble", "points": null, "points_source": null} -->

| The National Higher School of Artificial Intelligence | Exercise 1 | / 5.5 |
|-------------------------------------------------------|------------|-------|
| Natural Language Processing Final Exam 22/1/2025      | Exercise 2 | / 6   |
| Duration: 2 hours                                     | Exercise 3 | / 4.5 |
|                                                       | Exercise 4 | / 4   |
|                                                       |            |       |
|                                                       | TOTAL      | /20   |
|                                                       |            | . l   |



## Exercise 1 — [5.5 pts]

<!-- {"item_id": "ex1", "points": 5.5, "points_source": "heading"} -->

| <u>Exercise</u> | 1: 5.5 points             | Estimated time 25 minutes                                             |    |
|-----------------|---------------------------|-----------------------------------------------------------------------|----|
| MCQs 5          | 5.5 points (all questions | s out of 0.25 each, except question 5 which is out of 0.5) So potenti | al |
| total is 5.     | .75                       |                                                                       |    |

Answer the following multiple choice questions by circling the correct answer. All questions are out of 0.5

each, except question 5 which is out of 0.5. A correct answer gets the allocated mark for the question; half

the mark will be deducted for each incorrect answer.

**Marking scheme:**
- 5.5 points (all questions out of 0.25 each, except question 5 which is out of 0.5) So potential
- total is 5.75



### Exercise 1 › Part I

<!-- {"item_id": "ex1/partI", "points": null, "points_source": null} -->

Part I. Suppose you have the following training data for Naïve Bayes:

I liked the movie [LABEL=+]

I hated the movie because it was an action movie [LABEL=-]

Really cool movie [LABEL=+]



#### Exercise 1 › Part I › Question 1 — [0.25 pts]

<!-- {"item_id": "ex1/partI/q1", "points": 0.25, "points_source": "rubric_sum"} -->

(1) What is the unsmoothed maximum likelihood estimate of P(+) for this data? A. 1/3B. 1/2C. 2/3D. 1

<!-- solution:start -->
**Solution:**

**Answer: C, 2/3 (two positive / one negative) 0.25 points**
<!-- solution:end -->

**Marking scheme:**
- 0.25 points



#### Exercise 1 › Part I › Question 2 — [0.25 pts]

<!-- {"item_id": "ex1/partI/q2", "points": 0.25, "points_source": "rubric_sum"} -->

(2) What is the unsmoothed maximum likelihood estimate of P("movie"|+) for this data? A. 2/17B. 1/5 C. 2/7

D. 1/2

<!-- solution:start -->
**Solution:**

Answer: C, 2/7 (7 words emitted in positive samples, 2 of them are movie) 0.25 points
<!-- solution:end -->

**Marking scheme:**
- 0.25 points



#### Exercise 1 › Part I › Question 3 — [0.25 pts]

<!-- {"item_id": "ex1/partI/q3", "points": 0.25, "points_source": "rubric_sum"} -->

(3) Suppose we are given an unseen input sentence the movie. What is the joint probability P(-, "the movie")?A. 2/300B. 4/98

C. 1/12 D. 1/3

<!-- solution:start -->
**Solution:**

Answer: A. 0.25 points P(-)"the movie") = P(-) \* P("the"|-) \* P("movie"|-) = 1/3 \* 1/10 \* 2/10 = 2/300 = 1/150
<!-- solution:end -->

**Marking scheme:**
- 0.25 points



#### Exercise 1 › Part I › Question 4 — [0.25 pts]

<!-- {"item_id": "ex1/partI/q4", "points": 0.25, "points_source": "rubric_sum"} -->

- (4) What prediction will the model make on "the movie"? A. Positive

  - B. Negative
- C. Cannot decide

<!-- solution:start -->
**Solution:**

Answer: A, 0.25 points P(+|"the movie") = P(+) \* P("the"|+) \* P("movie"|+) = 2/3 \* 1/7 \* 2/7 = 4/147P(-|"the movie") = P(-) \* P("the"|-) \* P("movie"|-) = 1/3 \* 1/10 \* 2/10 = 2/300 = 1/150

So the sentiment is *Positive* 

$$P(-|"the movie") = P(-) * P("the"|-) * P("movie"|-) = 1/3 * 1/10 * 2/10 = 2/300 = 1/150$$
<!-- solution:end -->

**Marking scheme:**
- 0.25 points



### Exercise 1 › Part II

<!-- {"item_id": "ex1/partII", "points": null, "points_source": null} -->

**Part II: All the remaining questions.**



#### Exercise 1 › Part II › Question 5 — [0.5 pts]

<!-- {"item_id": "ex1/partII/q5", "points": 0.5, "points_source": "rubric_sum"} -->

```
(5) Assume the following simplified word vectors:
girl → vector g = (1,3)
boy → vector b = (2, 1)
princess → vector p = (4, 5)
king → vector k = (6,2)
```

Using cosine similarity, which word is closest to girl?

queen  $\rightarrow$  vector q = (3,6)

A. boy

B. princessC. kingD. queen

<!-- solution:start -->
**Solution:**

**Answer: D. 0.5 points**

```
Then the length of
g is ||g|| = \operatorname{sqrt}(1^{**}2 + 3^{**}2) = \operatorname{sqrt}(10)
b is ||\mathbf{b}|| = \operatorname{sqrt}(5)
p is ||p|| = \operatorname{sqrt}(4^{**}2 + 5^{**}2) = \operatorname{sqrt}(41)
```

k is  $||\mathbf{k}|| = \operatorname{sqrt}(6^{**}2 + 2^{**}2) = \operatorname{sqrt}(40)$ q is  $||q|| = \operatorname{sqrt}(3^{**}2 + 6^{**}2) = \operatorname{sqrt}(45)$ So  $\cos(g, b) = (g \text{ dot } b)/(||g||*||b||) = (1*2 + 3*1) / (\operatorname{sqrt}(10)*\operatorname{sqrt}(5)) = 5 / \operatorname{sqrt}(50) = 1/\operatorname{sqrt}(2) = 0.71$ 

cos(g, k) = (g dot k)/(||g||\*||k||) = (1\*6 + 3\*2)/(sqrt(10)\*sqrt(40)) = 12/sqrt(400) = 0.85 $\cos(g, q) = (g \cot q)/(||g|| * ||q||) = (1*3+3*6)/(\operatorname{sqrt}(10) * \operatorname{sqrt}(45)) = 21 / \operatorname{sqrt}(450) = 0.99$ 

Thus queen is closest to girl.

 $\cos(g, p) = (g \det p)/(||g||^*||p||) = (1^*4 + 3^*5)/(\operatorname{sqrt}(10)^* \operatorname{sqrt}(41)) = 19/\operatorname{sqrt}(410) = 0.93$
<!-- solution:end -->

**Marking scheme:**
- 0.5 points



#### Exercise 1 › Part II › Question 6 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q6", "points": 0.25, "points_source": "rubric_sum"} -->

(6) Which of the following regular expressions does not match a string containing a valid email address? A.  $^{a-zA-Z0-9}([a-zA-Z0-9]+[\cdot, \%+-])+@[a-zA-Z0-9.-]+\cdot.[a-zA-Z]\{2,\}$ B.  $\forall w+\emptyset \forall w+1.\forall w+1$ 

C.  $^[A-Za-z0-9. \%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,6}$ \$

**E. None of the above.**

<!-- solution:start -->
**Solution:**

D.  $[a-zA-Z0-9]+@[a-zA-Z]+\.[com|org|net]$

**Answer: E) 0.25 points Explanation: It is easy to check that none of them does**
<!-- solution:end -->

**Marking scheme:**
- 0.25 points



#### Exercise 1 › Part II › Question 7 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q7", "points": 0.25, "points_source": "rubric_sum"} -->

- (7) Consider the problem of tokenizing a sentence that contains contractions such as "don't". If you want to preserve the contraction as a single token, which regular expression would be most appropriate for tokenizing the sentence? A.  $\langle w+| \rangle w+$

B.  $\langle w+|S+\rangle$ 

C. [a-zA-Z]+(-[a-zA-Z]+)?

D. \w+|\S+|\'\w+

<!-- solution:start -->
**Solution:**

Answer: A)  $\w+\$  0.25 points
<!-- solution:end -->

**Marking scheme:**
- 0.25 points



#### Exercise 1 › Part II › Question 8 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q8", "points": 0.25, "points_source": "rubric_sum"} -->

In the context of minimum edit distance, if you wanted to calculate the edit distance between two strings, but you want to minimize the cost of transposition operations (swap of adjacent characters), which of the following modifications would you make to the standard edit distance algorithm? A. Increase the cost of insertions and deletions

C. Add an additional operation for transpositions with lower cost

D. Increase the cost of matching characters

B. Make the cost of a substitution operation the same as that of insertion and deletion

<!-- solution:start -->
**Solution:**

Answer: C) Add an additional operation for transpositions with lower cost Explanation: The standard edit distance (Levenshtein distance) does not account for transpositions. To minimize the cost of transposition, you would add an operation with lower cost to the algorithm.
<!-- solution:end -->

**Marking scheme:**
- 0.25 points



#### Exercise 1 › Part II › Question 9 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q9", "points": 0.25, "points_source": "default_each"} -->

(9) Which of the following would increase the likelihood of overfitting in an n-gram language model?A. Using more data for training the model

D. Using lower-order n-grams (e.g., bigrams) rather than higher-order n-grams

B. Increasing the size of the n-grams (e.g., using a 5-gram instead of a 3-gram model)
C. Applying smoothing techniques

<!-- solution:start -->
**Solution:**

Answer: B) Increasing the size of the n-grams (e.g., using a 5-gram instead of a 3-gram model) Explanation: Larger n-grams capture more specific contexts, and as a result, they are more likely to overfit the training data by memorizing rare combinations. This can lead to poor generalization to unseen data.
<!-- solution:end -->



#### Exercise 1 › Part II › Question 10 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q10", "points": 0.25, "points_source": "default_each"} -->

(10) In evaluating the performance of an n-gram language model using perplexity, which of the following decreases perplexity?
A. Using a larger n-gram (e.g., from bigrams to 3-grams)
B. Increasing the size of the training corpus without changing the model

D. Applying heavier smoothing methods that assign more probability to unseen n-grams

C. Reducing the size of the training corpus to remove noisy data

<!-- solution:start -->
**Solution:**

Answer: B) Increasing the size of the training corpus without changing the model Explanation: Increasing the size of the training corpus helps the model better capture the distributions of word sequences, leading to a more accurate model and lower perplexity. It improves the model's ability to generalize to unseen data.
<!-- solution:end -->



#### Exercise 1 › Part II › Question 11 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q11", "points": 0.25, "points_source": "default_each"} -->

- (11) In the context of word embeddings such as Word2Vec, which of the following best describes the process of negative sampling?
- A. Replacing the rare words with a zero vector to reduce noise
- Using random word pairs from the corpus to speed up training C. Using the most frequent words in the corpus as negative examples to reduce the impact of rare

D. Using a set of randomly selected words as negative examples to improve training efficiency

words

<!-- solution:start -->
**Solution:**

Answer: D) Using a set of randomly selected words as negative examples to improve training efficiency Explanation: Negative sampling improves the training efficiency by randomly selecting negative examples (words that do not appear in the context of the target word) to update the model's weights.
<!-- solution:end -->



#### Exercise 1 › Part II › Question 12 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q12", "points": 0.25, "points_source": "default_each"} -->

(12) In neural language models, word embeddings serve as input representations for words. Which of the following most likely improves the quality of these embeddings during training?
A. Reducing the size of the hidden layers
B. Using larger training corpora and more diverse contexts

C. Training the model with small batch sizesD. Using low-dimensional embeddings for words

<!-- solution:start -->
**Solution:**

Answer: B) Using larger training corpora and more diverse contexts Explanation: Larger and more diverse corpora provide better context for learning high-quality word embeddings, as they capture a wider range of word co-occurrences and syntactic/semantic relationships.
<!-- solution:end -->



#### Exercise 1 › Part II › Question 13 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q13", "points": 0.25, "points_source": "default_each"} -->

- (13) In a stacked RNN architecture, what is the main advantage of using multiple layers of RNNs? A. The model becomes less prone to overfitting by using more parameters.
- B. Stacking RNNs helps the model capture more complex hierarchical dependencies in the input sequences.
- C. It simplifies training by reducing the number of computational resources required. D. It prevents the model from suffering from the vanishing gradient problem.

<!-- solution:start -->
**Solution:**

Answer: B) Stacking RNNs helps the model capture more complex hierarchical dependencies in the input sequences.

Explanation: Stacked RNNs allow the model to learn representations at different levels of

abstraction, improving its ability to capture complex patterns in sequential data.
<!-- solution:end -->



#### Exercise 1 › Part II › Question 14 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q14", "points": 0.25, "points_source": "default_each"} -->

(14) Bidirectional RNNs are commonly used for tasks where the context from both past and future is important. What is the main disadvantage of using a bidirectional RNN in NLP?

D. It is only effective for classification tasks.

- A. It cannot handle long-term dependencies effectively.

B. It requires more computational resources due to the need for two separate RNNs.

C. It requires larger training sets to avoid overfitting.

<!-- solution:start -->
**Solution:**

Answer: B) It requires more computational resources due to the need for two separate RNNs. Explanation: Bidirectional RNNs have two separate RNNs; one processing the sequence forward and one backward, which doubles the computational load compared to a unidirectional RNN.
<!-- solution:end -->



#### Exercise 1 › Part II › Question 15 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q15", "points": 0.25, "points_source": "default_each"} -->

(15) In the multi-head attention mechanism of the Transformer, what is the main purpose of having multiple attention heads? A. To allow the model to attend to different parts of the input sequence with different attention

D. To create a more uniform attention distribution across all tokens in the sequence.

- weights.
- B. To speed up the computation by processing multiple sequences in parallel. C. To reduce the size of the model by sharing weights across heads.

<!-- solution:start -->
**Solution:**

Answer: A) To allow the model to attend to different parts of the input sequence with different attention weights.

Explanation: Multi-head attention enables the model to focus on different relationships and patterns

representation.

within the input sequence by using multiple attention heads, each learning a different
<!-- solution:end -->



#### Exercise 1 › Part II › Question 16 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q16", "points": 0.25, "points_source": "default_each"} -->

(16) One of the challenges of pretraining large language models like GPT-3 is the massive computational cost. Which of the following approaches can mitigate this cost while maintaining performance? A. Using smaller training corpora for faster convergence during pretraining

B. Training on specialized hardware such as TPUs or GPUs optimized for parallel processing C. Reducing the number of layers in the Transformer architecture D. Reducing the model size by using fewer attention heads during training

<!-- solution:start -->
**Solution:**

Answer: B) Training on specialized hardware such as TPUs or GPUs optimized for parallel processing Explanation: Specialized hardware like TPUs and GPUs allows for the parallelization of matrix operations, significantly speeding up the training process for large-scale models.
<!-- solution:end -->



#### Exercise 1 › Part II › Question 17 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q17", "points": 0.25, "points_source": "default_each"} -->

- (17) In pretraining large language models like BERT, why is it beneficial to use masked language modeling instead of traditional left-to-right training? A. It allows the model to capture more syntactic and semantic information from both directions of
  - the sequence.
    - B. It reduces the computational cost of training by only processing part of the input sequence.
      - C. In this case, the model will be able to predict long-range dependencies across tokens. D. It speeds up training by focusing on individual tokens instead of whole sentences.

<!-- solution:start -->
**Solution:**

Answer: A) It allows the model to capture more syntactic and semantic information from both directions of the sequence. Explanation: Masked Language Modeling (MLM) allows the model to predict missing words using both the left and right context, giving it more complete information about the sequence than a

traditional left-to-right model.
<!-- solution:end -->



#### Exercise 1 › Part II › Question 18 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q18", "points": 0.25, "points_source": "default_each"} -->

(18) Fine-tuning a pre-trained language model on a downstream task is a common approach. Which of the following is a key disadvantage of this fine-tuning method?A. It requires a large labeled dataset for the specific task.

C. Fine-tuning is computationally inexpensive and can be done with small datasets.D. Fine-tuning reduces the flexibility of the model to generalize to new tasks.

B. Fine-tuning often leads to catastrophic forgetting, where the model forgets its prior knowledge.

<!-- solution:start -->
**Solution:**

Answer: B) Fine-tuning often leads to catastrophic forgetting, where the model forgets its prior knowledge.

Explanation: Fine-tuning can lead to overfitting on the specific downstream task, and the model

or not diverse enough.

may forget the knowledge it learned during pretraining, especially if the fine-tuning data is small
<!-- solution:end -->



#### Exercise 1 › Part II › Question 19 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q19", "points": 0.25, "points_source": "default_each"} -->

- (19) In fine-tuning a masked language model like BERT for a named entity recognition (NER) task, what is the primary reason why BERT's contextual embeddings are valuable for NER?
  - A. BERT provides a fixed representation for all tokens, which can be used across different tasks. B. The pretraining task allows BERT to learn syntactic and semantic contexts, which is crucial for

  - understanding entities in text.
  - C. Fine-tuning BERT on NER data significantly reduces the need for annotated data.

D. BERT's encoder structure allows for easy extraction of specific entity types during fine-tuning.

<!-- solution:start -->
**Solution:**

Answer: B) The pretraining task allows BERT to learn syntactic and semantic context, which is crucial for understanding entities in text. Explanation: BERT's pretraining on a large corpus with a masked language modeling objective helps it learn rich, contextual embeddings that are particularly useful for downstream tasks like

named entity recognition.
<!-- solution:end -->



#### Exercise 1 › Part II › Question 20 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q20", "points": 0.25, "points_source": "default_each"} -->

(20) Masked Language Models like BERT have the advantage of capturing both local and global contexts. How does this ability influence their performance in tasks such as question answering?

A. It allows the model to generate better answers by using information only from the immediate context of the question.B. It helps the model use both the question and the surrounding context to understand and extract the relevant answer.

D. It makes the model more efficient by focusing on local word interactions.

the relevant answer.

C. It allows the model to sort irrelevant sentences in the context of the question according to their importance.

<!-- solution:start -->
**Solution:**

Answer: B) It helps the model use both the question and the surrounding context to understand and extract the relevant answer. Explanation: The bidirectional context in models like BERT allows them to leverage both the question and surrounding context to better understand and answer questions, making them

particularly effective for tasks like question answering.
<!-- solution:end -->



#### Exercise 1 › Part II › Question 21 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q21", "points": 0.25, "points_source": "default_each"} -->

- (21) In the CKY algorithm, what is the primary reason why it can only be used with grammars in Chomsky Normal Form (CNF)? A. CNF ensures that all productions have exactly two non-terminal symbols, making it easier to
  - combine results in a dynamic programming table.
  - B. CNF guarantees that all rules produce terminal symbols, reducing ambiguity in parsing.
  - C. The CKY algorithm requires that all rules be deterministic, which CNF ensures.

D. CNF reduces the number of recursive calls needed for parsing.

<!-- solution:start -->
**Solution:**

Answer: A) CNF ensures that all productions have exactly two non-terminal symbols, making it easier to combine results in a dynamic programming table. Explanation: CYK relies on breaking down the sentence into smaller parts, and CNF ensures that every rule has exactly two non-terminals or one terminal, simplifying the parsing process using

dynamic programming.
<!-- solution:end -->



#### Exercise 1 › Part II › Question 22 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q22", "points": 0.25, "points_source": "default_each"} -->

- (22) Constituency parsing aims to assign hierarchical structure to sentences. Which of the following is a primary limitation of context-free grammars (CFGs) for modeling natural language?
  - A. CFGs cannot represent dependencies between non-adjacent words. B. CFGs require a large number of production rules to account for the variety of natural language structures.

  - C. CFGs are not efficient enough for parsing large corpora. D. CFGs cannot generate sentences with multiple possible parses.

<!-- solution:start -->
**Solution:**

Answer: A) CFGs cannot represent dependencies between non-adjacent words. Explanation: CFGs are limited in their ability to capture long-range dependencies between words, which are often crucial for natural language processing tasks.
<!-- solution:end -->



## Exercise 2 — [6 pts]

<!-- {"item_id": "ex2", "points": 6.0, "points_source": "heading"} -->

**Exercise 2: 6 points**

various decoding strategies and their impact on predictions.

Transformers are the backbone of modern natural language processing (NLP) models, powering applications like

machine translation, text generation, and question answering. In this exercise, you will explore the multi-head attention mechanism in transformers and apply your knowledge to a masked language modeling task, analyzing



### Exercise 2 › Part 1

<!-- {"item_id": "ex2/part1", "points": null, "points_source": null} -->

**Part 1: Understanding Multi-Head Attention in Transformer Architecture**

Assume a transformer model with the following specifications. **Note:** For simplicity, the batch dimension is not considered in this exercise. All shapes and calculations are based on sequence length and embedding dimensions only.

Maximum Sequence Length: 20 tokens

Embedding Dimension: 512 Number of Attention Heads: 8

<!-- solution:start -->
**Solution:**

**Part 1: Understanding Multi-Head Attention in Transformer Architecture**

- Assume a transformer model with the following specifications:

  - Maximum Sequence Length: 20 tokens

Number of Attention Heads: 8

Embedding Dimension: 512
<!-- solution:end -->



##### Exercise 2 › Part 1 › (a)

<!-- {"item_id": "ex2/part1/a", "points": null, "points_source": null} -->

**a. For the Full Multi-Head Attention Layer:**

<!-- solution:start -->
**Solution:**

**a. For the Full Multi-Head Attention Layer**
<!-- solution:end -->



#### Exercise 2 › Part 1 › Question 1

<!-- {"item_id": "ex2/part1/q1", "points": null, "points_source": null} -->

1. What are the shapes of the input and output matrices in the multi-head attention laver? Provide a clear explanation of how these shapes are derived.

<!-- solution:start -->
**Solution:**

**1. Shapes of Input and Output Matrices**

- **Input Shape:** 
  - Sequence Length = 20, Embedding Dimension = 512. Shape:  $20 \times 512$ .

sequence and produces a new sequence of embeddings with the same

The output shape matches the input:  $20 \times 512$ .

****Output Shape: Explanation:** This is because the multi-head attention mechanism processes the input**

dimensionality.
<!-- solution:end -->



#### Exercise 2 › Part 1 › Question 2

<!-- {"item_id": "ex2/part1/q2", "points": null, "points_source": null} -->

2. What are the shapes of the Query (Q), Key (K), and Value (V) matrices after applying the linear transformations in the multi-head attention layer?

<!-- solution:start -->
**Solution:**

**2. Shapes of Query (Q), Key (K), and Value (V) Matrices Each of O, K, and V matrices are obtained via linear transformation.**

- Input Shape:  $20 \times 512$ . Output Shape of  $O, K, V: 20 \times 512$ .
<!-- solution:end -->



#### Exercise 2 › Part 1 › Question 3

<!-- {"item_id": "ex2/part1/q3", "points": null, "points_source": null} -->

3. Write the theoretical equation for computing self-attention as a function of the Query (Q), Key (K), and Value (V) matrices. Explain each term in the equation.

<!-- solution:start -->
**Solution:**

**3. Theoretical Equation for Self-Attention**

Attention 
$$(O, K, V) =$$

**Explanation of Terms:** 

$$Attention(Q, K, V) =$$

$$Attention(Q, K, V) = S$$

Attention
$$(Q, K, V) = \text{Softmax}\left(\frac{QK^T}{\sqrt{d_*}}\right)V$$

0: Ouerv matrix (20  $\times$  512). K: Key matrix (20  $\times$  512). V: Value matrix (20  $\times$  512).

 $d_k$ : Dimensionality of each key vector. For a single head,  $d_k = \frac{512}{9} = 64$ .

SoftMax: Ensures attention weights are normalized.
<!-- solution:end -->



#### Exercise 2 › Part 1 › Question 4

<!-- {"item_id": "ex2/part1/q4", "points": null, "points_source": null} -->

4. Calculate the total number of trainable parameters in the multi-head attention layer. Provide a detailed explanation of your calculations, specifying the dimensions of each weight matrix.

<!-- solution:start -->
**Solution:**

**4. Total Trainable Parameters in Multi-Head Attention**

- O. K. V: Each 512 × 512.

- Each attention head has separate weight matrices for *Q*, *K*, and *V*, and a linear transformation for output
  - linear transformation for output.

     Weight Matrices:

- Output:  $512 \times 512$ . Parameters Calculation:

- Output  $:512 \times 512 = 262.144$

Total : 786.432 + 262.144 = 1.048.576.

- $Q, K, V : 3 \times (512 \times 512) = 786,432$
<!-- solution:end -->



##### Exercise 2 › Part 1 › Question 4 › (b)

<!-- {"item_id": "ex2/part1/q4/b", "points": null, "points_source": null} -->

**b. For a Single Attention Head Within the Multi-Head Attention Layer:**

<!-- solution:start -->
**Solution:**

**b. For a Single Attention Head Within the Multi-Head Attention Layer**
<!-- solution:end -->



#### Exercise 2 › Part 1 › Question 5

<!-- {"item_id": "ex2/part1/q5", "points": null, "points_source": null} -->

5. After applying the linear transformations (projections), what are the dimensions of the Query (Q), Key (K), and Value (V) matrices for a single attention head? Explain your reasoning based on the

embedding dimension and the number of attention heads.

<!-- solution:start -->
**Solution:**

**5. Dimensions of *Q*, *K*, and *V* Matrices**

Shape:  $20 \times 64$ .

- Each attention head receives a fraction of the embedding dimension.
  - Dimension per head:  $\frac{512}{9} = 64$ .
<!-- solution:end -->



#### Exercise 2 › Part 1 › Question 6

<!-- {"item_id": "ex2/part1/q6", "points": null, "points_source": null} -->

- 6. For a single attention head, what is the shape of the attention matrix? Provide a detailed
  - explanation of how this shape is determined during the computation of self-attention.

<!-- solution:start -->
**Solution:**

**6. Shape of the Attention Matrix**

- Shape:  $20 \times 20$ .
- Attention matrix is computed as  $OK^T$ .

Explanation: Each token attends to every other token (sequence length = 20).
<!-- solution:end -->



#### Exercise 2 › Part 1 › Question 7

<!-- {"item_id": "ex2/part1/q7", "points": null, "points_source": null} -->

7. Derive the shape of the output matrix for a single attention head. Justify your answer using the self-attention computation and the model's specifications.

<!-- solution:start -->
**Solution:**

**7. Output Shape for a Single Attention Head**

- Output of self-attention:  $20 \times 64$ . Explanation: Result of SoftMax( $OK^T$ )V retains sequence length and head-

specific dimension.
<!-- solution:end -->



#### Exercise 2 › Part 1 › Question 8

<!-- {"item_id": "ex2/part1/q8", "points": null, "points_source": null} -->

8. How can we obtain the final output shape from the outputs of individual attention heads in the multi-head attention layer? Provide the operations involved and the detailed shapes at each step.

<!-- solution:start -->
**Solution:**

**8. Combining Outputs of Individual Heads**

- Concatenate outputs from all heads:  $20 \times (8 \times 64) = 20 \times 512$ .
- After concatenation, the combined matrix of shape (20,512) is passed through a final learned linear transformation. This is done using a weight matrix Wo of shape (512,512), which maps the concatenated output back to

The resulting matrix after this transformation retains the shape: (20.512)

the original embedding dimension.
<!-- solution:end -->



### Exercise 2 › Part 2

<!-- {"item_id": "ex2/part2", "points": null, "points_source": null} -->

**Part 2: Masked Language Modeling**

Given the sentence: "The dog [MASK] the ball" and the following probability distribution for the masked token (assume this distribution is the output of a SoftMax layer, representing the model's predicted probabilities for each token):

- catches: 0.45
  - throws: 0.3
  - chases: 0.1
  - bites: 0.03
  - eats: 0.02
  - sleeps: 0.019
- hates: 0.015
- takes: 0.001

**Questions**

<!-- solution:start -->
**Solution:**

**Part 2: Masked Language Modeling**

**Given Sentence:** "The dog [MASK] the ball"

Probability Distribution:

takes: 0.001.

catches: 0.45, throws: 0.3, chases: 0.1, bites: 0.03, eats: 0.02, sleeps: 0.019, hates: 0.015,
<!-- solution:end -->



#### Exercise 2 › Part 2 › Question 1

<!-- {"item_id": "ex2/part2/q1", "points": null, "points_source": null} -->

1. What are the tokens that will be retained when using greedy decoding? Justify your answer.

<!-- solution:start -->
**Solution:**

**1. Greedy Decoding**

The token with the highest probability is "catches" (0.45). Therefore.

"catches" will be retained using greedy decoding.
<!-- solution:end -->



#### Exercise 2 › Part 2 › Question 2

<!-- {"item_id": "ex2/part2/q2", "points": null, "points_source": null} -->

2. What are the tokens that will be retained when using top-k sampling with k=3? Justify your answer by explaining how top-k sampling works and why it retains the selected tokens.

<!-- solution:start -->
**Solution:**

- **Top-k sampling** involves selecting the top k tokens with the highest probabilities and then sampling from them. k = 3 means we will retain the top 3 tokens with the highest
  - probabilities.

Top 3 tokens by probability: catches, throws, chases.

2. Top-k Sampling (k=3)
<!-- solution:end -->



#### Exercise 2 › Part 2 › Question 3

<!-- {"item_id": "ex2/part2/q3", "points": null, "points_source": null} -->

3. What are the tokens that will be retained when using top-p (nucleus) sampling with p=0.92? Justify your answer by explaining the steps involved in top-p sampling and why it retains the selected tokens.

<!-- solution:start -->
**Solution:**

**3. Top-p (Nucleus) Sampling (p=0.92)**

- cumulative probability is at least p. We include tokens from the highest

Cumulative probabilities:

• catches: 0.45 (Cumulative: 0.45)

probability down until their cumulative probability exceeds p.

- **Top-p (nucleus) sampling** involves selecting the smallest set of tokens whose

- throws: 0.3 (Cumulative: 0.45 + 0.3 = 0.75) • chases: 0.1 (Cumulative: 0.75 + 0.1 = 0.85)
  - bites: 0.03 (Cumulative: 0.85 + 0.03 = 0.88) • eats: 0.02 (Cumulative: 0.88 + 0.02 = 0.90)
    - - sleeps: 0.019 (Cumulative: 0.90 + 0.019 = 0.919)
  - hates: 0.015 (Cumulative: 0.919 + 0.015 = 0.934)
- takes: 0.001 (Cumulative: 0.934 + 0.001 = 0.935)
- Retained Tokens: catches, throws, chases, bites, eats, sleeps, hates
<!-- solution:end -->



#### Exercise 2 › Part 2 › Question 4

<!-- {"item_id": "ex2/part2/q4", "points": null, "points_source": null} -->

4. What are the tokens that will be retained when combining both top-p (p=0.92) and top-k (k=3) sampling? Justify your answer.

<!-- solution:start -->
**Solution:**

- 4. Combined Top-p (p=0.92) and Top-k (k=3) When combining top-p sampling with top-k sampling, both conditions need to be satisfied: Intersection of top-p and top-k results: **catches, throws, chases**.
<!-- solution:end -->



#### Exercise 2 › Part 2 › Question 5

<!-- {"item_id": "ex2/part2/q5", "points": null, "points_source": null} -->

5. Recalculate the probabilities using temperature scaling with T=0.5 and explain its effect. The logits (pre-SoftMax values) for the tokens are as follows:

catches:0.85 • throws:0.5 • chases:0.1 • bites: -0.3 • eats: -0.7 • sleeps: -0.8 hates: -1.0 takes: -2.0

<!-- solution:start -->
**Solution:**

**Detailed solution:**

**5. Temperature Scaling (T=0.5)**

- Formula:  $p'_i = \frac{\exp(\log p_i/T)}{\sum_i \exp(\log p_i/T)}$ .
- Adjusted Probabilities Calculation:

Adjusted logits: Multiply each logit by 1/T = 2.

- catches: 1.7, throws: 1.0, chases: 0.2, bites: -0.6,
- eats: -1.4, sleeps: -1.6, hates: -2.0, takes: -4.0.

Adjusted probabilities

- catches: 0.5181
- throws: 0.2573
- chases: 0.1156
- bites: 0.0519
- eats: 0.0233
- sleeps: 0.0191
- hates: 0.0128
- takes: 0.0017

****Explanation:****

Lower values of T (e.g., T=0.5) sharpen the probability distribution. This results in:

- o **Increased confidence** for the most likely tokens (e.g., "catches"), making them more likely to be selected.
- Decreased probability for less likely tokens (e.g., "takes"), making them much less likely to be selected.

This sharper distribution leads to a more deterministic outcome, where the most probable token is favoured.
<!-- solution:end -->



## Exercise 3 — [4.5 pts]

<!-- {"item_id": "ex3", "points": 4.5, "points_source": "heading"} -->

**Exercise 3: 4.5 points Model Overview:**

In this exercise, we use a **Skip-Gram model with negative sampling** to predict context words for a given target word (center word). The architecture is designed as follows:



#### Exercise 3 › Question 1 — [1 pt]

<!-- {"item_id": "ex3/q1", "points": 1.0, "points_source": "rubric_sum"} -->

- Inputs:

   Word Input: A single integer (index) representing the target word (center word).
  - Word Input: A single integer (index) representing the target word (center word).
     Context Input: A single integer (index) representing the context word.

1. List all the positive training instances that can be generated from the sentence "Karim was very smart" (don't use indices use actual words). 1 point

<!-- solution:start -->
**Solution:**

Question 1:

The positive training pairs are generated by pairing each word with its context words within a distance of 2.

Replacing indices with words:

Positive pairs = [(Karim, was, 1), (Karim, very, 1), (was, Karim, 1), (was, very, 1), (was, smart, 1), (very, Karim, 1),

(very, was, 1), (very, smart, 1), (smart, was, 1), (smart, very, 1)]
<!-- solution:end -->

**Marking scheme:**
- 1 point



#### Exercise 3 › Question 2 — [1 pt]

<!-- {"item_id": "ex3/q2", "points": 1.0, "points_source": "heading"} -->

- Word Embedding Layer: This layer maps the target word (input) to a dense vector

The model has two embedding layers:

**Embedding Layers:** 

- representation with dimensionality **Embedding dimension**. **Context Embedding Layer:** Similarly, this layer maps the context word to a dense

vector with the same **Embedding dimension**.

**2. List all the negative training instances that can be generated from the same sentence. 1 point**

<!-- solution:start -->
**Solution:**

****Ouestion 2:****

The negative training pairs. Replacing indices with words:

Negative pairs = [(Karim, Karim, 0), (smart, smart, 0), (was, was, 0), (Karim, smart, 0), (verv. verv. 0), (smart, Karim, 0)1
<!-- solution:end -->



#### Exercise 3 › Question 3 — [0.5 pts]

<!-- {"item_id": "ex3/q3", "points": 0.5, "points_source": "heading"} -->

3. Dense Layer:
 Both the word embedding vector and the context embedding vector are projected using dense layers to a smaller dimension of Projected dimension. This transformation reduces the

dimensionality of both vectors before calculating the dot product.

**3. How many weights are there in the Word Embedding and Context Embedding layers combined? 0.5 points**

<!-- solution:start -->
**Solution:**

**Question 3: How many weights are there in the Word Embedding and Context Embedding layers combined? Step 1: Calculate the size of each embedding layer.**

- Vocabulary size = 5000
- Embedding dimension = 128

Each embedding layer (Word Embedding and Context Embedding) has weights of size:  $5000 \times 128$ 

Step 2: Total weights in both layers.

Since there are two embedding layers (Word and Context):

2× (5000×128) =1,280,000 Total weights: 1,280,000.
<!-- solution:end -->



#### Exercise 3 › Question 4 — [1 pt]

<!-- {"item_id": "ex3/q4", "points": 1.0, "points_source": "heading"} -->

4. Dot Product:

 After the dense projections, the model computes the dot product between the two transformed embedding vectors. The dot product reflects how similar the target and context words are in the

embedding space.

**4. How many total weights are there in the entire model? 1 point**

<!-- solution:start -->
**Solution:**

Ouestion 4: How many total weights are there in the entire model? **Step 1: Weights in the embedding layers:** From Ouestion 3, the Word Embedding and Context Embedding layers have 1,280,000 weights combined.

**Step 2: Weights in the dense projection layers:** 

Projection dimension = 10

Embedding dimension = 128

Each dense layer projects from 128 to 10, so the weights in one dense layer: 128×10=1280

Additionally, there are biases in the dense layer (10 biases per layer): For both Word and Context dense lavers:

 $2 \times (1280+10) = 2 \times 1290 = 2580$ 

**Step 3: Total weights in the entire model:** 

1,280,000+2580=1,282,580

**Total weights:** 1,282,580.
<!-- solution:end -->



#### Exercise 3 › Question 5 — [1 pt]

<!-- {"item_id": "ex3/q5", "points": 1.0, "points_source": "heading"} -->

**٦.**

 The dot product result is passed through a sigmoid activation function, which outputs a probability (between 0 and 1).

**Given Parameters:**

• Window size: 2.

Output:

Vocabulary size: 5000.

Embedding dimension: 128. Projection dimension: 10.

•

**Questions:** 

•

**5. What is the appropriate loss function for the Skip-Gram model? Justify your answer. 1 point**

<!-- solution:start -->
**Solution:**

Solution:

**Question 5: What is the appropriate loss function for the Skip-Gram model? Justify your answer. Answer:**

The appropriate loss function for the Skip-Gram model with negative sampling is the binary cross-entropy loss.

Justification:

• Positive pairs: For a target-context pair, the model should predict a high probability (close to 1) that the

- context word appears around the target word.
- Negative pairs: For a target-random word pair, the model should predict a low probability (close to 0).
- Binary cross-entropy is suitable because it measures the difference between predicted probabilities and actual labels (1 for positive pairs, 0 for negative pairs).
<!-- solution:end -->



## Exercise 4 — [4 pts]

<!-- {"item_id": "ex4", "points": 4.0, "points_source": "heading"} -->

**4 points**

Exercise 4: Consider the following Context-Free Grammar of a minute subset of French:  $S \rightarrow NP VP \mid S PP$ 

 $NP \rightarrow Det N \mid Det N PP \mid N$  $VP \rightarrow V NP | V NP PP | V PP$ 

 $PP \rightarrow P NP$ 

Det -> "le" | "la" | "un" | "une"

N -> "chat" | "chien" | "fille" | "garçon" | "maison" | "parc"

V -> "voit" | "aime" | "regarde" P -> "dans" | "avec"



#### Exercise 4 › Question 1 — [2 pts]

<!-- {"item_id": "ex4/q1", "points": 2.0, "points_source": "rubric_sum"} -->

1. Convert the Grammar into Chomsky Normal Form (CNF) explaining the different steps and what they produce. Respect all the conventions. **2 points**

<!-- solution:start -->
**Solution:**

****Eliminate Null Productions:****

There are no null productions in this grammar.

****Convert Unit Productions:****

There is only one unit production; it is NP -> N and it will be replaced as follows:

NP -> "chat".

NP -> "chien", etc.

**right-hand side consists Convert rules whose of more than **Symbols:****

We need to introduce new non-terminal symbols for each of the following rules:

NP -> Det N PP VP -> V NP PP

The conversion of these rules produces:

 $NP \rightarrow X_1 PP$ 

 $X_1 \rightarrow \text{Det } N$ 

 $VP \rightarrow X_2 PP$ 

 $X_2 \rightarrow V NP$

**The CNF version of the grammar is now: $S \rightarrow NP\ VP$ $S \rightarrow S\ PP$ $NP \rightarrow Det\ N$**

NP -> X1 PP X1 -> Det N

X1 -> Det N VP -> V NP

VP -> V PP VP -> X2 PP X2 -> V NP

 $PP \rightarrow P NP$ 

NP -> "chat" | "chien" | "fille" | "garçon" | "maison" | "parc" N -> "chat" | "chien" | "fille" | "garçon" | "maison" | "parc"

V -> "voit" | "aime" | "regarde"
P -> "dans" | "avec"

Det -> "le" | "la" | "un" | "une"
<!-- solution:end -->

**Marking scheme:**
- 2 points



#### Exercise 4 › Question 2

<!-- {"item_id": "ex4/q2", "points": null, "points_source": null} -->

2. In the below table:



##### Exercise 4 › Question 2 › (a) — [1 pt]

<!-- {"item_id": "ex4/q2/a", "points": 1.0, "points_source": "rubric_sum"} -->

- a. Give the complete result of the CKY analysis of the sentence "le chat voit un chien dans le parc". Use the same conventions that we have seen in the lectures and, in case there are different parse trees for the whole sentence, use as many versions of S at cell [0,n] as
  - needed (i.e.  $S_1$ ,  $S_2$ ,  $S_3$ , etc.). 1 point

**Marking scheme:**
- 1 point



##### Exercise 4 › Question 2 › (b) — [0.5 pts]

<!-- {"item_id": "ex4/q2/b", "points": 0.5, "points_source": "rubric_sum"} -->

| b. | Using different colours   | for each parse tree (NOT using any colour red, pink, or close to them), |
|----|---------------------------|-------------------------------------------------------------------------|
|    | indicate the parse tree s | tarting from the S symbol at position [0,8]. Do not colour the same arc |
|    | with different colours.   | 0.5 points                                                              |

un

chat

Lę

| with different colours. | 0.5 points |  |
|-------------------------|------------|--|
|                         |            |  |

chien

dans

park

le

<!-- solution:start -->
**Solution:**

| Det | NP, X <sub>1</sub> | =: | н   | S            | .=  | -   | $S_1, S_2$         |
|-----|--------------------|----|-----|--------------|-----|-----|--------------------|
|     | N, NP              | =  | =   | (2.1)        | ū   | -   | S                  |
|     |                    | V  | 8   | $X_2$ , $VP$ | 100 | =   | VP, X <sub>2</sub> |
|     |                    |    | Det | $NP, X_1$    | =   | -   | NP                 |
|     |                    |    |     | N, NP        | E   | -   | =                  |
|     |                    |    |     |              | P   | =   | PP                 |
|     |                    |    |     |              |     | Det | $NP, X_1$          |
|     |                    |    |     |              |     |     | N, NP              |
<!-- solution:end -->

**Marking scheme:**
- 0.5 points



#### Exercise 4 › Question 3

<!-- {"item_id": "ex4/q3", "points": null, "points_source": null} -->

3. Let n be the number of words in a sentence. What are the following complexities of the CKY algorithm, giving a brief explanation for each:



##### Exercise 4 › Question 3 › (a) — [0.25 pts]

<!-- {"item_id": "ex4/q3/a", "points": 0.25, "points_source": "rubric_sum"} -->

a. Worst-case time complexity.

<!-- solution:start -->
**Solution:**

The time complexity of the CKY algorithm is  $O(n^3)$ , where n is the number of words

in the sentence.

To fill in the table any cell for a span of length k, we look at all possible ways of combining pairs of smaller spans (sub-spans) and there are n-k+1 wavs for this. Since there are  $n^2$  cells, the worst-case time complexity of the CKY algorithm is  $O(n^3)$ .
<!-- solution:end -->

**Marking scheme:**
- 0.25 point



##### Exercise 4 › Question 3 › (b) — [0.25 pts]

<!-- {"item_id": "ex4/q3/b", "points": 0.25, "points_source": "rubric_sum"} -->

**b. Space complexity.**

<!-- solution:start -->
**Solution:**

Since there are  $n^2$  cells in the table for a sentence of n words, even with a maximum of 2 pointers that get added to any produced non-terminal in the table cells, the space complexity of the CKY algorithm is  $O(n^2)$ . However, for an ambiguous grammar, the space complexity can grow significantly. Each span in the CKY table can contain multiple non-terminal symbols, and the number

of entries can grow exponentially with the number of derivations.
<!-- solution:end -->

**Marking scheme:**
- 0.25 point


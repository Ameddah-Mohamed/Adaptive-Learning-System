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
Contains_Solutions: False
Visibility: student_safe
---

# NLP Final 2024-2025 (questions only)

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



### Exercise 1 › Part I

<!-- {"item_id": "ex1/partI", "points": null, "points_source": null} -->

Part I. Suppose you have the following training data for Naïve Bayes:

I liked the movie [LABEL=+]

I hated the movie because it was an action movie [LABEL=-]

Really cool movie [LABEL=+]



#### Exercise 1 › Part I › Question 1 — [0.25 pts]

<!-- {"item_id": "ex1/partI/q1", "points": 0.25, "points_source": "rubric_sum"} -->

(1) What is the unsmoothed maximum likelihood estimate of P(+) for this data? A. 1/3B. 1/2C. 2/3D. 1



#### Exercise 1 › Part I › Question 2 — [0.25 pts]

<!-- {"item_id": "ex1/partI/q2", "points": 0.25, "points_source": "rubric_sum"} -->

(2) What is the unsmoothed maximum likelihood estimate of P("movie"|+) for this data? A. 2/17B. 1/5 C. 2/7

D. 1/2



#### Exercise 1 › Part I › Question 3 — [0.25 pts]

<!-- {"item_id": "ex1/partI/q3", "points": 0.25, "points_source": "rubric_sum"} -->

(3) Suppose we are given an unseen input sentence the movie. What is the joint probability P(-, "the movie")?A. 2/300B. 4/98

C. 1/12 D. 1/3



#### Exercise 1 › Part I › Question 4 — [0.25 pts]

<!-- {"item_id": "ex1/partI/q4", "points": 0.25, "points_source": "rubric_sum"} -->

- (4) What prediction will the model make on "the movie"? A. Positive

  - B. Negative
- C. Cannot decide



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



#### Exercise 1 › Part II › Question 6 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q6", "points": 0.25, "points_source": "rubric_sum"} -->

(6) Which of the following regular expressions does not match a string containing a valid email address? A.  $^{a-zA-Z0-9}([a-zA-Z0-9]+[\cdot, \%+-])+@[a-zA-Z0-9.-]+\cdot.[a-zA-Z]\{2,\}$ B.  $\forall w+\emptyset \forall w+1.\forall w+1$ 

C.  $^[A-Za-z0-9. \%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,6}$ \$

**E. None of the above.**



#### Exercise 1 › Part II › Question 7 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q7", "points": 0.25, "points_source": "rubric_sum"} -->

- (7) Consider the problem of tokenizing a sentence that contains contractions such as "don't". If you want to preserve the contraction as a single token, which regular expression would be most appropriate for tokenizing the sentence? A.  $\langle w+| \rangle w+$

B.  $\langle w+|S+\rangle$ 

C. [a-zA-Z]+(-[a-zA-Z]+)?

D. \w+|\S+|\'\w+



#### Exercise 1 › Part II › Question 8 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q8", "points": 0.25, "points_source": "rubric_sum"} -->

In the context of minimum edit distance, if you wanted to calculate the edit distance between two strings, but you want to minimize the cost of transposition operations (swap of adjacent characters), which of the following modifications would you make to the standard edit distance algorithm? A. Increase the cost of insertions and deletions

C. Add an additional operation for transpositions with lower cost

D. Increase the cost of matching characters

B. Make the cost of a substitution operation the same as that of insertion and deletion



#### Exercise 1 › Part II › Question 9 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q9", "points": 0.25, "points_source": "default_each"} -->

(9) Which of the following would increase the likelihood of overfitting in an n-gram language model?A. Using more data for training the model

D. Using lower-order n-grams (e.g., bigrams) rather than higher-order n-grams

B. Increasing the size of the n-grams (e.g., using a 5-gram instead of a 3-gram model)
C. Applying smoothing techniques



#### Exercise 1 › Part II › Question 10 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q10", "points": 0.25, "points_source": "default_each"} -->

(10) In evaluating the performance of an n-gram language model using perplexity, which of the following decreases perplexity?
A. Using a larger n-gram (e.g., from bigrams to 3-grams)
B. Increasing the size of the training corpus without changing the model

D. Applying heavier smoothing methods that assign more probability to unseen n-grams

C. Reducing the size of the training corpus to remove noisy data



#### Exercise 1 › Part II › Question 11 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q11", "points": 0.25, "points_source": "default_each"} -->

- (11) In the context of word embeddings such as Word2Vec, which of the following best describes the process of negative sampling?
- A. Replacing the rare words with a zero vector to reduce noise
- Using random word pairs from the corpus to speed up training C. Using the most frequent words in the corpus as negative examples to reduce the impact of rare

D. Using a set of randomly selected words as negative examples to improve training efficiency

words



#### Exercise 1 › Part II › Question 12 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q12", "points": 0.25, "points_source": "default_each"} -->

(12) In neural language models, word embeddings serve as input representations for words. Which of the following most likely improves the quality of these embeddings during training?
A. Reducing the size of the hidden layers
B. Using larger training corpora and more diverse contexts

C. Training the model with small batch sizesD. Using low-dimensional embeddings for words



#### Exercise 1 › Part II › Question 13 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q13", "points": 0.25, "points_source": "default_each"} -->

- (13) In a stacked RNN architecture, what is the main advantage of using multiple layers of RNNs? A. The model becomes less prone to overfitting by using more parameters.
- B. Stacking RNNs helps the model capture more complex hierarchical dependencies in the input sequences.
- C. It simplifies training by reducing the number of computational resources required. D. It prevents the model from suffering from the vanishing gradient problem.



#### Exercise 1 › Part II › Question 14 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q14", "points": 0.25, "points_source": "default_each"} -->

(14) Bidirectional RNNs are commonly used for tasks where the context from both past and future is important. What is the main disadvantage of using a bidirectional RNN in NLP?

D. It is only effective for classification tasks.

- A. It cannot handle long-term dependencies effectively.

B. It requires more computational resources due to the need for two separate RNNs.

C. It requires larger training sets to avoid overfitting.



#### Exercise 1 › Part II › Question 15 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q15", "points": 0.25, "points_source": "default_each"} -->

(15) In the multi-head attention mechanism of the Transformer, what is the main purpose of having multiple attention heads? A. To allow the model to attend to different parts of the input sequence with different attention

D. To create a more uniform attention distribution across all tokens in the sequence.

- weights.
- B. To speed up the computation by processing multiple sequences in parallel. C. To reduce the size of the model by sharing weights across heads.



#### Exercise 1 › Part II › Question 16 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q16", "points": 0.25, "points_source": "default_each"} -->

(16) One of the challenges of pretraining large language models like GPT-3 is the massive computational cost. Which of the following approaches can mitigate this cost while maintaining performance? A. Using smaller training corpora for faster convergence during pretraining

B. Training on specialized hardware such as TPUs or GPUs optimized for parallel processing C. Reducing the number of layers in the Transformer architecture D. Reducing the model size by using fewer attention heads during training



#### Exercise 1 › Part II › Question 17 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q17", "points": 0.25, "points_source": "default_each"} -->

- (17) In pretraining large language models like BERT, why is it beneficial to use masked language modeling instead of traditional left-to-right training? A. It allows the model to capture more syntactic and semantic information from both directions of
  - the sequence.
    - B. It reduces the computational cost of training by only processing part of the input sequence.
      - C. In this case, the model will be able to predict long-range dependencies across tokens. D. It speeds up training by focusing on individual tokens instead of whole sentences.



#### Exercise 1 › Part II › Question 18 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q18", "points": 0.25, "points_source": "default_each"} -->

(18) Fine-tuning a pre-trained language model on a downstream task is a common approach. Which of the following is a key disadvantage of this fine-tuning method?A. It requires a large labeled dataset for the specific task.

C. Fine-tuning is computationally inexpensive and can be done with small datasets.D. Fine-tuning reduces the flexibility of the model to generalize to new tasks.

B. Fine-tuning often leads to catastrophic forgetting, where the model forgets its prior knowledge.



#### Exercise 1 › Part II › Question 19 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q19", "points": 0.25, "points_source": "default_each"} -->

- (19) In fine-tuning a masked language model like BERT for a named entity recognition (NER) task, what is the primary reason why BERT's contextual embeddings are valuable for NER?
  - A. BERT provides a fixed representation for all tokens, which can be used across different tasks. B. The pretraining task allows BERT to learn syntactic and semantic contexts, which is crucial for

  - understanding entities in text.
  - C. Fine-tuning BERT on NER data significantly reduces the need for annotated data.

D. BERT's encoder structure allows for easy extraction of specific entity types during fine-tuning.



#### Exercise 1 › Part II › Question 20 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q20", "points": 0.25, "points_source": "default_each"} -->

(20) Masked Language Models like BERT have the advantage of capturing both local and global contexts. How does this ability influence their performance in tasks such as question answering?

A. It allows the model to generate better answers by using information only from the immediate context of the question.B. It helps the model use both the question and the surrounding context to understand and extract the relevant answer.

D. It makes the model more efficient by focusing on local word interactions.

the relevant answer.

C. It allows the model to sort irrelevant sentences in the context of the question according to their importance.



#### Exercise 1 › Part II › Question 21 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q21", "points": 0.25, "points_source": "default_each"} -->

- (21) In the CKY algorithm, what is the primary reason why it can only be used with grammars in Chomsky Normal Form (CNF)? A. CNF ensures that all productions have exactly two non-terminal symbols, making it easier to
  - combine results in a dynamic programming table.
  - B. CNF guarantees that all rules produce terminal symbols, reducing ambiguity in parsing.
  - C. The CKY algorithm requires that all rules be deterministic, which CNF ensures.

D. CNF reduces the number of recursive calls needed for parsing.



#### Exercise 1 › Part II › Question 22 — [0.25 pts]

<!-- {"item_id": "ex1/partII/q22", "points": 0.25, "points_source": "default_each"} -->

- (22) Constituency parsing aims to assign hierarchical structure to sentences. Which of the following is a primary limitation of context-free grammars (CFGs) for modeling natural language?
  - A. CFGs cannot represent dependencies between non-adjacent words. B. CFGs require a large number of production rules to account for the variety of natural language structures.

  - C. CFGs are not efficient enough for parsing large corpora. D. CFGs cannot generate sentences with multiple possible parses.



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



##### Exercise 2 › Part 1 › (a)

<!-- {"item_id": "ex2/part1/a", "points": null, "points_source": null} -->

**a. For the Full Multi-Head Attention Layer:**



#### Exercise 2 › Part 1 › Question 1

<!-- {"item_id": "ex2/part1/q1", "points": null, "points_source": null} -->

1. What are the shapes of the input and output matrices in the multi-head attention laver? Provide a clear explanation of how these shapes are derived.



#### Exercise 2 › Part 1 › Question 2

<!-- {"item_id": "ex2/part1/q2", "points": null, "points_source": null} -->

2. What are the shapes of the Query (Q), Key (K), and Value (V) matrices after applying the linear transformations in the multi-head attention layer?



#### Exercise 2 › Part 1 › Question 3

<!-- {"item_id": "ex2/part1/q3", "points": null, "points_source": null} -->

3. Write the theoretical equation for computing self-attention as a function of the Query (Q), Key (K), and Value (V) matrices. Explain each term in the equation.



#### Exercise 2 › Part 1 › Question 4

<!-- {"item_id": "ex2/part1/q4", "points": null, "points_source": null} -->

4. Calculate the total number of trainable parameters in the multi-head attention layer. Provide a detailed explanation of your calculations, specifying the dimensions of each weight matrix.



##### Exercise 2 › Part 1 › Question 4 › (b)

<!-- {"item_id": "ex2/part1/q4/b", "points": null, "points_source": null} -->

**b. For a Single Attention Head Within the Multi-Head Attention Layer:**



#### Exercise 2 › Part 1 › Question 5

<!-- {"item_id": "ex2/part1/q5", "points": null, "points_source": null} -->

5. After applying the linear transformations (projections), what are the dimensions of the Query (Q), Key (K), and Value (V) matrices for a single attention head? Explain your reasoning based on the

embedding dimension and the number of attention heads.



#### Exercise 2 › Part 1 › Question 6

<!-- {"item_id": "ex2/part1/q6", "points": null, "points_source": null} -->

- 6. For a single attention head, what is the shape of the attention matrix? Provide a detailed
  - explanation of how this shape is determined during the computation of self-attention.



#### Exercise 2 › Part 1 › Question 7

<!-- {"item_id": "ex2/part1/q7", "points": null, "points_source": null} -->

7. Derive the shape of the output matrix for a single attention head. Justify your answer using the self-attention computation and the model's specifications.



#### Exercise 2 › Part 1 › Question 8

<!-- {"item_id": "ex2/part1/q8", "points": null, "points_source": null} -->

8. How can we obtain the final output shape from the outputs of individual attention heads in the multi-head attention layer? Provide the operations involved and the detailed shapes at each step.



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



#### Exercise 2 › Part 2 › Question 1

<!-- {"item_id": "ex2/part2/q1", "points": null, "points_source": null} -->

1. What are the tokens that will be retained when using greedy decoding? Justify your answer.



#### Exercise 2 › Part 2 › Question 2

<!-- {"item_id": "ex2/part2/q2", "points": null, "points_source": null} -->

2. What are the tokens that will be retained when using top-k sampling with k=3? Justify your answer by explaining how top-k sampling works and why it retains the selected tokens.



#### Exercise 2 › Part 2 › Question 3

<!-- {"item_id": "ex2/part2/q3", "points": null, "points_source": null} -->

3. What are the tokens that will be retained when using top-p (nucleus) sampling with p=0.92? Justify your answer by explaining the steps involved in top-p sampling and why it retains the selected tokens.



#### Exercise 2 › Part 2 › Question 4

<!-- {"item_id": "ex2/part2/q4", "points": null, "points_source": null} -->

4. What are the tokens that will be retained when combining both top-p (p=0.92) and top-k (k=3) sampling? Justify your answer.



#### Exercise 2 › Part 2 › Question 5

<!-- {"item_id": "ex2/part2/q5", "points": null, "points_source": null} -->

5. Recalculate the probabilities using temperature scaling with T=0.5 and explain its effect. The logits (pre-SoftMax values) for the tokens are as follows:

catches:0.85 • throws:0.5 • chases:0.1 • bites: -0.3 • eats: -0.7 • sleeps: -0.8 hates: -1.0 takes: -2.0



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



#### Exercise 3 › Question 2 — [1 pt]

<!-- {"item_id": "ex3/q2", "points": 1.0, "points_source": "heading"} -->

- Word Embedding Layer: This layer maps the target word (input) to a dense vector

The model has two embedding layers:

**Embedding Layers:** 

- representation with dimensionality **Embedding dimension**. **Context Embedding Layer:** Similarly, this layer maps the context word to a dense

vector with the same **Embedding dimension**.

**2. List all the negative training instances that can be generated from the same sentence. 1 point**



#### Exercise 3 › Question 3 — [0.5 pts]

<!-- {"item_id": "ex3/q3", "points": 0.5, "points_source": "heading"} -->

3. Dense Layer:
 Both the word embedding vector and the context embedding vector are projected using dense layers to a smaller dimension of Projected dimension. This transformation reduces the

dimensionality of both vectors before calculating the dot product.

**3. How many weights are there in the Word Embedding and Context Embedding layers combined? 0.5 points**



#### Exercise 3 › Question 4 — [1 pt]

<!-- {"item_id": "ex3/q4", "points": 1.0, "points_source": "heading"} -->

4. Dot Product:

 After the dense projections, the model computes the dot product between the two transformed embedding vectors. The dot product reflects how similar the target and context words are in the

embedding space.

**4. How many total weights are there in the entire model? 1 point**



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



#### Exercise 4 › Question 2

<!-- {"item_id": "ex4/q2", "points": null, "points_source": null} -->

2. In the below table:



##### Exercise 4 › Question 2 › (a) — [1 pt]

<!-- {"item_id": "ex4/q2/a", "points": 1.0, "points_source": "rubric_sum"} -->

- a. Give the complete result of the CKY analysis of the sentence "le chat voit un chien dans le parc". Use the same conventions that we have seen in the lectures and, in case there are different parse trees for the whole sentence, use as many versions of S at cell [0,n] as
  - needed (i.e.  $S_1$ ,  $S_2$ ,  $S_3$ , etc.). 1 point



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



#### Exercise 4 › Question 3

<!-- {"item_id": "ex4/q3", "points": null, "points_source": null} -->

3. Let n be the number of words in a sentence. What are the following complexities of the CKY algorithm, giving a brief explanation for each:



##### Exercise 4 › Question 3 › (a) — [0.25 pts]

<!-- {"item_id": "ex4/q3/a", "points": 0.25, "points_source": "rubric_sum"} -->

a. Worst-case time complexity.



##### Exercise 4 › Question 3 › (b) — [0.25 pts]

<!-- {"item_id": "ex4/q3/b", "points": 0.25, "points_source": "rubric_sum"} -->

**b. Space complexity.**


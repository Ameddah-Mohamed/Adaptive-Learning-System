---
Title: NLP Quiz 1
Exam_Type: Quiz 1
Academic_Year: Unknown
Date: Unknown
Duration: Unknown
Total_Points: Unknown
Marks_Table: {}
Source_Type: Quiz
Linked_File: Quiz questions with answers.pdf
Contains_Solutions: False
Visibility: student_safe
---

# NLP Quiz 1 (questions only)

## Instructions / header

<!-- {"item_id": "preamble", "points": null, "points_source": null} -->

**Natural Language Processing Quiz 1 30 minutes**

- 1. The quiz duration is 30 minutes.
- 2. Some of the following questions are marked out of 1 point and the others out of 0.5.
- 3. Each incorrect answer is penalised half assigned point (or 1/2 point). You may leave questions unanswered.
- 4. For any question, there is ONLY ONE CORRECT ANSWER. If in doubt and you want to answer any question, select the most correct one.
- 5. N.B.: The questions will probably appear to you in a different order than your classmates.



#### Question 1 — [0.5 pts]

<!-- {"item_id": "general/q1", "points": 0.5, "points_source": "heading"} -->

**Question 1: Word normalization often includes processes like: 0.5 pts (A) Lemmatization and stemming (B) Tokenization and segmentation**

(C) Frequency analysis(D) Part-of-speech tagging



#### Question 2 — [0.5 pts]

<!-- {"item_id": "general/q2", "points": 0.5, "points_source": "heading"} -->

**Question 2: What distinguishes lemmatization from stemming? 0.5 pts (A) Lemmatization removes suffixes, while stemming does not (B) Lemmatization returns the base form of a word, while stemming cuts off derivational affixes**

(C) Stemming is more computationally expensive than lemmatization (D) Lemmatization requires a dictionary, while stemming does not



#### Question 3 — [0.5 pts]

<!-- {"item_id": "general/q3", "points": 0.5, "points_source": "heading"} -->

**Question 3: Which of the following is NOT a technique used in word normalization? 0.5 pts (A) Stemming (B) Lowercasing**

(C) Tokenization(D) Lemmatization



#### Question 4 — [1 pt]

<!-- {"item_id": "general/q4", "points": 1.0, "points_source": "rubric_sum"} -->

```
Question 4: Given a language model that predicts a sequence of words with a combined probability of
0.001, and the sequence consists of 5 words, what is the perplexity of this model? (Select the closest
integer to the actual perplexity.) 1 pt
        (A) 2
        (B) 4
```

(C) 8 (D) 12



#### Question 5 — [0.5 pts]

<!-- {"item_id": "general/q5", "points": 0.5, "points_source": "rubric_sum"} -->

**Question 5: Which of the following strategies can help reduce overfitting in a language model? (A) Increasing the size of the training dataset 0.5 pts (B) Decreasing the model complexity**

(C) Using regularization techniques

(D) All of the above(E) None of the above



#### Question 6 — [0.5 pts]

<!-- {"item_id": "general/q6", "points": 0.5, "points_source": "rubric_sum"} -->

****Question 6:** In interpolation for n-gram language models, what is combined to estimate the probability of a word sequence? 0.5 pts (A) Only the unigram probabilities**

(B) N-gram probabilities with equal weights(C) N-gram probabilities with different weights

(D) The training data only



#### Question 7 — [0.5 pts]

<!-- {"item_id": "general/q7", "points": 0.5, "points_source": "rubric_sum"} -->

****Question 7:** Which statement best describes the backoff technique in n-gram language modeling? (A) It combines probabilities of different n-grams to smooth the model 0.5 pts (B) It skips longer n-grams if they are not found and falls back to shorter ones**

- (C) It creates a new model with larger n-grams
- (D) It reduces the number of unique n-grams in the model



#### Question 8 — [1 pt]

<!-- {"item_id": "general/q8", "points": 1.0, "points_source": "rubric_sum"} -->

**Question 8:** If a model predicts a sequence with a probability of 0.025, what would be the perplexity for this sequence, assuming it consists of 7 words? Select the closest integer to the actual perplexity.) 1 pt (A) 10 (B) 5

> (C) 2 (D) 1



#### Question 9 — [1 pt]

<!-- {"item_id": "general/q9", "points": 1.0, "points_source": "rubric_sum"} -->

**Question 9:** During training of a Naive Bayes classifier, a specific word appears 5 times in the positive class and 3 times in the negative class. There are a total of 50 occurrences of other words in the positive class. Assuming Laplace smoothing with k=1 and a vocabulary size |V|=1000, what is the probability of encountering this word given the positive class? (Select the closest number to the actual result.) 1 pt

(A) 0.005

(B) 0.006 (C) 0.007 (D) 0.008



#### Question 10 — [0.5 pts]

<!-- {"item_id": "general/q10", "points": 0.5, "points_source": "rubric_sum"} -->

**Question 10: Which of the following techniques is commonly used to optimize a Naive Bayes classifier specifically for sentiment analysis? 0.5 pts (A) Increasing the vocabulary size (B) Feature selection to include only sentiment-bearing words**

(C) Using complex feature engineering

(D) All of the above(E) None of the above



#### Question 11 — [0.5 pts]

<!-- {"item_id": "general/q11", "points": 0.5, "points_source": "rubric_sum"} -->

**Question 11: Which of the following strategies is crucial for avoiding biases in classification models? 0.5 pts (A) Using balanced datasets (B) Including diverse feature sets**

(C) Regularly updating the model

(D) All of the above(E) None of the above



#### Question 12 — [1 pt]

<!-- {"item_id": "general/q12", "points": 1.0, "points_source": "rubric_sum"} -->

**Question 12:** In a multi-class classification problem, the following confusion matrix is given:

|          | Predicted A | Predicted B | Predicted C |
|----------|-------------|-------------|-------------|
| Actual A | 50          | 2           | 1           |
| Actual B | 5           | 45          | 5           |
| Actual C | 0           | 3           | 47          |

What is the micro-averaged precision for this model? (Select the closest number to the result.) 1 pt (A) 0.857(B) 0.899

(C) 0.912

(D) 0.940



#### Question 13 — [1 pt]

<!-- {"item_id": "general/q13", "points": 1.0, "points_source": "rubric_sum"} -->

Question 13: Using the same confusion matrix from MCQ 1, what is the micro-averaged recall for this model? 1 pt
(A) 0.857
(B) 0.899

(C) 0.912 (D) 0.940



#### Question 14 — [1 pt]

<!-- {"item_id": "general/q14", "points": 1.0, "points_source": "heading"} -->

**Question 14: For the same confusion matrix, what is the macro-averaged precision for the model? 1 pt (A) 0.797 (B) 0.852**

(C) 0.899 (D) 0.940



#### Question 15 — [1 pt]

<!-- {"item_id": "general/q15", "points": 1.0, "points_source": "rubric_sum"} -->

```
Question 15: Given the following term frequency (TF) and document frequency (DF) information:
Document 1 (D1): "cat cat dog"
Document 2 (D2): "dog dog cat"
Document 3 (D3): "dog cat cat"
For the term "cat", compute the TF-IDF for Document 1, given that the total number of documents is 3.
```

(recall that TF-IDF = TF x log(N/DF)) 1 pt

(A) 0 (B) 0.176 (C) 0.301 (D) 0.477



#### Question 16 — [1 pt]

<!-- {"item_id": "general/q16", "points": 1.0, "points_source": "rubric_sum"} -->

Ouestion 16: In the Continuous Bag-of-Words (CBOW) model of Word2Vec, given the context words "cat" and "dog" with vector representations: Context word "cat" has a vector [0.1, 0.2, 0.3] Context word "dog" has a vector [0.4, 0.5, 0.6]

The output vector corresponding to the target word is [0.3, 0.4, 0.5]. What is the cosine similarity using mean pooling, of the context vectors and the output vector? (select the

(A) 0.999

closest answer.) 1 pt

(B) 0.855 (C) 0.878(D) 0.754



#### Question 17 — [0.5 pts]

<!-- {"item_id": "general/q17", "points": 0.5, "points_source": "heading"} -->

**Question 17: What is the purpose of the forget gate in a Long Short-Term Memory (LSTM) cell? 0.5 pts (A) To decide which information from the previous hidden state should be passed forward. (B) To determine how much of the current input should be remembered.**

(C) To decide which parts of the memory cell should be discarded.(D) To update the weights of the memory cell based on the loss function.



#### Question 18 — [0.5 pts]

<!-- {"item_id": "general/q18", "points": 0.5, "points_source": "heading"} -->

**Question 18:** What is the key benefit of using stacked RNNs over a single-layer RNN? 0.5 pts (A) They improve the ability to capture long-range dependencies by introducing additional non-

(D) They increase the complexity of the model, helping to prevent overfitting.

- linearity. (B) They speed up training by adding extra layers to the model.
- (C) They reduce the number of parameters, making the model more efficient.



#### Question 19 — [0.5 pts]

<!-- {"item_id": "general/q19", "points": 0.5, "points_source": "rubric_sum"} -->

**Question 19: In an Encoder-Decoder model with RNNs (commonly used for tasks like machine translation), what is the role of the decoder? 0.5 pts (A) It processes the input sequence and generates the fixed-length representation used for prediction.**

(B) It generates the output sequence based on the encoded representation from the encoder.

(C) It generates the attention weights based on the encoder outputs.(D) It provides feedback to the encoder to improve the representation.



#### Question 20 — [0.5 pts]

<!-- {"item_id": "general/q20", "points": 0.5, "points_source": "rubric_sum"} -->

- Question 20: Which of the following best describes the role of the attention mechanism in sequence-to-sequence models? 0.5 pts

  (A) It enables the model to focus on the most relevant parts of the input sequence when
  - generating the output.

    (B) It allows the model to generate the output sequence in parallel, speeding up computation.

    (C) It reduces the need for deep LSTMs by compressing the input sequence into a single context
    - vector.

      (D) It allows the decoder to predict the next word without the need for any context from the encoder.



#### Question 21 — [1 pt]

<!-- {"item_id": "general/q21", "points": 1.0, "points_source": "rubric_sum"} -->

**Question 21:** In a scaled dot-product attention mechanism, you are given the following: Query vector Q = [0.5, 0.3]Key vector K = [0.4, 0.2]What is the attention score between the query and key? 1 pt

(A) 0.169 (B) 0.183 (C) 0.352 (D) 0.487


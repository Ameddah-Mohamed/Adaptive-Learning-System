---
Title: NLP Midterm 2025-2026
Exam_Type: Midterm
Academic_Year: 2025-2026
Date: 13/11/2025
Duration: 2 hours
Total_Points: 20.0
Marks_Table:
  Exercise 1: 10.0
  Exercise 2: 10.0
Source_Type: Past_Exam
Linked_File: NLP midterm exam with answers 2025-2026.pdf
Contains_Solutions: False
Visibility: student_safe
---

# NLP Midterm 2025-2026 (questions only)

## Instructions / header

<!-- {"item_id": "preamble", "points": null, "points_source": null} -->

| The National Higher School of Artificial Intelligence Natural Language Processing Midterm Exam 13/11/2025                                         | Exercise 1 Exercise 2 | /10 |
|---------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|-----|
| Duration: 2 hours  In the two exercises, you need to make sure you justify your answers and calculations, stating any formulas before using them. | TOTAL                 | /20 |



## Exercise 1 — [10 pts]

<!-- {"item_id": "ex1", "points": 10.0, "points_source": "marks_table"} -->

**Exercise 1**

low

low lower new lower

You are given the following training corpus:



### Exercise 1 › Part 1

<!-- {"item_id": "ex1/part1", "points": null, "points_source": null} -->

**Part 1: Byte Pair Encoding (BPE)**

We want to apply Byte Pair Encoding (BPE) to the corpus above. Complete the following

tasks:



#### Exercise 1 › Part 1 › Question 1 — [0.5 pts]

<!-- {"item_id": "ex1/part1/q1", "points": 0.5, "points_source": "rubric_sum"} -->

1. Provide the **initial vocabulary**, making sure to include all necessary boundary markers (e.g., word-end symbols).



#### Exercise 1 › Part 1 › Question 2 — [1.25 pts]

<!-- {"item_id": "ex1/part1/q2", "points": 1.25, "points_source": "rubric_sum"} -->

- 2. Determine the **top 5 BPE merges**.
  - If two merges have the same frequency, choose the one that comes first in alphabetical order. (Assume that any non-alphabetical character is ordered after the alphabetical ones.)



#### Exercise 1 › Part 1 › Question 3 — [0.5 pts]

<!-- {"item_id": "ex1/part1/q3", "points": 0.5, "points_source": "rubric_sum"} -->

3. Show the **final vocabulary** after performing the 5 merges.



#### Exercise 1 › Part 1 › Question 4 — [0.75 pts]

<!-- {"item_id": "ex1/part1/q4", "points": 0.75, "points_source": "rubric_sum"} -->

4. Using the learned 5 merges, segment the sentence:

new lower



### Exercise 1 › Part 2 — [4.25 pts]

<!-- {"item_id": "ex1/part2", "points": 4.25, "points_source": "heading"} -->

Part 2: Language Modeling



#### Exercise 1 › Part 2 › Question 1 — [0.25 pts]

<!-- {"item_id": "ex1/part2/q1", "points": 0.25, "points_source": "rubric_sum"} -->

**he lov ed stud ing**

**1. Recall the formula for computing the conditional probability of a word under the**

trigram Markov assumption.



#### Exercise 1 › Part 2 › Question 2 — [2.75 pts]

<!-- {"item_id": "ex1/part2/q2", "points": 2.75, "points_source": "rubric_sum"} -->

2. he is a stud ent Answer the following questions:

2. After adding the needed markers for trigram language model, provide the vocabulary and its size.



#### Exercise 1 › Part 2 › Question 3

<!-- {"item_id": "ex1/part2/q3", "points": null, "points_source": null} -->

3. Calculate all unigram, bigram, and trigram conditional probabilities for the provided corpus.



#### Exercise 1 › Part 2 › Question 4 — [1.25 pts]

<!-- {"item_id": "ex1/part2/q4", "points": 1.25, "points_source": "rubric_sum"} -->

- 4. Calculate the probability of each of the following sentences using the trigram
  - language model with additive smoothing (k = 0.5).

he is a stud ent

stud ent is home



#### Exercise 1 › Part 2 › Question 5

<!-- {"item_id": "ex1/part2/q5", "points": null, "points_source": null} -->

- 5. Based on your results, determine which sentence is more linguistically plausible
- under the smoothed trigram language model. Justify your answer.



### Exercise 1 › Part 3 — [1.75 pts]

<!-- {"item_id": "ex1/part3", "points": 1.75, "points_source": "heading"} -->

**Part 3: EM Algorithm**

We want to estimate the  $\lambda$  (lambda) parameters for the unigram, bigram and trigram language models using the same tokenized training corpus used in the previous part.

- What are the initial  $\lambda$  (lambda) parameters of the algorithm.
- Perform one iteration of the Expectation-Maximization (EM) algorithm and compute the updated lambda values.

What do the obtained results indicate?



## Exercise 2 — [10 pts]

<!-- {"item_id": "ex2", "points": 10.0, "points_source": "marks_table"} -->

Exercise 2: Multinomial Sentiment Analysis (Three-Way Movie Review Classification) In this exercise,

You are tasked with classifying short movie reviews into three classes: **Positive (Cpps)**. **Negative (Cpps)**.

them.

and Neutral (Cneu).

you need to make sure you justify your answers and calculations, stating any formulas before using

****Training Corpus:****

| Document              | Review Text                   | True Class       |
|-----------------------|-------------------------------|------------------|
| D <sub>1</sub>        | great movie to watch          | C <sub>pos</sub> |
| D <sub>2</sub>        | bad acting not worth watching | C <sub>neg</sub> |
| D <sub>3</sub>        | movie plot is fine            | C <sub>neu</sub> |
| D <sub>4</sub>        | not a great movie             | C <sub>neg</sub> |
| <b>D</b> <sub>5</sub> | great acting plot fine        | C <sub>pos</sub> |
| D <sub>6</sub>        | acting is not great           | C <sub>neu</sub> |

**Test Document (D**<sub>test</sub>): 'plot is fine but not great'

Assume that preprocessing includes:

- Lowercasing.
- Removing punctuation.
- Tokenization (splitting on whitespace).
- No stop word removal or stemming.
- Vocabulary V is large, but we only focus on the words present in the training corpus and test set for calculations. Vocabulary Size |V| = 16.



### Exercise 2 › Part 1

<!-- {"item_id": "ex2/part1", "points": null, "points_source": null} -->

**Part 1: Multinomial Naive Bayes Classifier (Approx. 10 minutes)**



#### Exercise 2 › Part 1 › Question 1.1 — [2.5 pts]

<!-- {"item_id": "ex2/part1/q1.1", "points": 2.5, "points_source": "heading"} -->

**Question 1.1: Total for Question 1.1 2.5pts**



##### Exercise 2 › Part 1 › Question 1.1 › (a) — [0.75 pts]

<!-- {"item_id": "ex2/part1/q1.1/a", "points": 0.75, "points_source": "rubric_sum"} -->

a. Calculate the Maximum Likelihood (ML) Estimates for  $P(C_{nos})$ ,  $P(C_{neg})$ ,  $P(C_{neu})$ .  $3 \times 0.25 =$



##### Exercise 2 › Part 1 › Question 1.1 › (b) — [1.75 pts]

<!-- {"item_id": "ex2/part1/q1.1/b", "points": 1.75, "points_source": "rubric_sum"} -->

Calculate Laplace-smoothed (add-1) conditional probabilities P(w|C) for words 'great', 'fine', 'not' for all classes by filling in the following table.

- $\hat{P}(w_i \mid c) = \frac{count(w_i, c)}{\Box (count(w, c))}$

 $w \square V$



#### Exercise 2 › Part 1 › Question 1.2 — [3 pts]

<!-- {"item_id": "ex2/part1/q1.2", "points": 3.0, "points_source": "heading"} -->

**Question 1.2: Total for Question 1.2 3pts**



##### Exercise 2 › Part 1 › Question 1.2 › (a) — [2.5 pts]

<!-- {"item_id": "ex2/part1/q1.2/a", "points": 2.5, "points_source": "rubric_sum"} -->

a. Classify  $D_{test}$  using Multinomial Naive Bayes with log probabilities. Show the details of the work in the following table and then give the final predicted class.



##### Exercise 2 › Part 1 › Question 1.2 › (b) — [0.25 pts]

<!-- {"item_id": "ex2/part1/q1.2/b", "points": 0.25, "points_source": "heading"} -->

b. Which class is most penalized by the word 'not' and why? 0.25



### Exercise 2 › Part 2

<!-- {"item_id": "ex2/part2", "points": null, "points_source": null} -->

**Part 2: Multinomial Logistic Regression (Approx. 20 minutes)**

We now switch to a Multinomial Logistic Regression model. We use  $\mathcal{C}_{nev}$  as the reference class (omitted class). The model learns two sets of weights:  $w_{pos}$  for  $C_{pos}$  and  $w_{neg}$  for  $C_{neg}$ .

The Probability for class  $c \in \{C_{nos}, C_{nea}\}$  is:

The Probability for class 
$$c \in \{C_{pos}, C_{neg}\}$$
 is: 
$$P(c|\mathbf{x}) = \frac{e^{w_c \cdot \mathbf{x} + b_c}}{1 + \sum_{c' \in C_{pos}, C_{neg}} e^{w_{c'} \cdot \mathbf{x} + b_{c'}}}$$



#### Exercise 2 › Part 2 › Question 2.1 — [0.75 pts]

<!-- {"item_id": "ex2/part2/q2.1", "points": 0.75, "points_source": "total_for"} -->

**Question 2.1: Model Interpretation and Classification**

Assume the following partially trained weights (focusing only on relevant features):

| Feature  | $w_{pos}$ | $w_{neg}$ |
|----------|-----------|-----------|
| Bias (b) | -0.2      | -0.1      |
| 'great'  | 1.8       | -0.5      |
| 'fine'   | 0.1       | -0.2      |
| 'not'    | -1.2      | 1.5       |
| 'plot'   | 0.3       | 0.0       |



##### Exercise 2 › Part 2 › Question 2.1 › (1) — [0.5 pts]

<!-- {"item_id": "ex2/part2/q2.1/1", "points": 0.5, "points_source": "rubric_sum"} -->

1. Calculate the **raw scores**  $z_{nos}$  and  $z_{nea}$  for the Test Document ( $D_{test}$ ): 'plot is fine but not great'. (Assume 'is' and 'but' have weights of 0).



##### Exercise 2 › Part 2 › Question 2.1 › (2) — [0.25 pts]

<!-- {"item_id": "ex2/part2/q2.1/2", "points": 0.25, "points_source": "rubric_sum"} -->

2. Calculate the **predicted probability** for the neutral class  $P(C_{neu}|D_{test})$ . (Recall that  $C_{neu}$  is used as the **reference class**).



#### Exercise 2 › Part 2 › Question 2.2 — [2.25 pts]

<!-- {"item_id": "ex2/part2/q2.2", "points": 2.25, "points_source": "total_for"} -->

**Question 2.2: Gradient Descent and Loss Calculation**

Assume the following partial scores before update:

•  $w_{nos} \cdot x_1 + b_{nos} = z_{nos} = 1.0$ •  $w_{neg} \cdot x_1 + b_{neg} = z_{neg} = -0.5$  $w_{pos,'great'}(current\ value) = 1.8$ 

We focus on the weight update for 
$$w_{\text{toroid}}$$
 under the  $C_{\text{mos}}$  se

We focus on the weight update for 
$$w_{\prime great^{\prime}}$$
 under the  $\mathcal{C}_{pos}$  se

We focus on the weight update for  $w_{lareat'}$  under the  $C_{pos}$  set of weights, denoted  $w_{pos,lareatl}$ .

We focus on the weight update for 
$$w_{tareat'}$$
 under the  $\mathcal{C}_{pos}$  set

We focus on the weight update for 
$$w_{target}$$
 under the  $C_{nos}$  set of

Consider a single training example,  $D_1$ : 'great movie to watch', with true class  $y = C_{nos}$ .



##### Exercise 2 › Part 2 › Question 2.2 › (1) — [0.25 pts]

<!-- {"item_id": "ex2/part2/q2.2/1", "points": 0.25, "points_source": "rubric_sum"} -->

1. Calculate Probabilities  $\widehat{P}(C|D1)$  for the 3 classes. (Recall: y is a one-hot vector [1, 0, 0] for  $C_{pos}$ .)



##### Exercise 2 › Part 2 › Question 2.2 › (2) — [0.25 pts]

<!-- {"item_id": "ex2/part2/q2.2/2", "points": 0.25, "points_source": "rubric_sum"} -->

**2. Calculate the Cross-Entropy Loss ( $L_{CE}$ ):**



##### Exercise 2 › Part 2 › Question 2.2 › (3) — [0.25 pts]

<!-- {"item_id": "ex2/part2/q2.2/3", "points": 0.25, "points_source": "rubric_sum"} -->

3. Gradient Calculation: The gradient component for the positive weight of 'great' is:

Calculate this gradient component for  $D_1$ .

$$\partial L_{CF}$$

 $\frac{\partial L_{CE}}{\partial w_{pos,'great'}} = (\hat{P}(C_{pos}|D_1) - y_{pos}) \cdot x_{'great'}$



##### Exercise 2 › Part 2 › Question 2.2 › (4) — [0.25 pts]

<!-- {"item_id": "ex2/part2/q2.2/4", "points": 0.25, "points_source": "rubric_sum"} -->

4. Perform one step of Gradient Descent to update  $w_{pos,'great'}$  using a learning rate of  $\eta = 0.1$ . What is the new weight value?



### Exercise 2 › Part 3

<!-- {"item_id": "ex2/part3", "points": null, "points_source": null} -->

**Part 3: Comparison and Evaluation (Approx. 5 minutes)**



#### Exercise 2 › Part 3 › Question 3.2 — [0.5 pts]

<!-- {"item_id": "ex2/part3/q3.2", "points": 0.5, "points_source": "total_for"} -->

**Question 3.2: Error Analysis and Evaluation**

Suppose your final Multinomial Classifier achieves the following confusion matrix on a test set (Actual/Gold × Predicted):

| Predicted → | $C_{pos}$ | $C_{neg}$ | $C_{neu}$ | Total Actual |
|-------------|-----------|-----------|-----------|--------------|
| Actual C    | 40        | 5         | 5         | 50           |

| Actual $C_{neg}$ | 0  | 45 | 5  | 50  |   |
|------------------|----|----|----|-----|---|
| Actual Cneu      | 10 | 10 | 30 | 50  |   |
| Total Predicted  | 50 | 60 | 40 | 150 | 1 |



#### Exercise 2 › Part 3 › Question 3.3 — [1 pt]

<!-- {"item_id": "ex2/part3/q3.3", "points": 1.0, "points_source": "total_for"} -->

Question 3.3: Microaveraging and Macroaveraging

Using the confusion matrix from Question 3.2, calculate the overall performance of the classifier by

determining the Micro-Averaged F1-score and the Macro-Averaged F1-score.


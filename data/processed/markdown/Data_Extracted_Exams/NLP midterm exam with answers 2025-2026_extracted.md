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
Contains_Solutions: True
Visibility: instructor_only
---

# NLP Midterm 2025-2026 (with solutions and marking scheme)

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

<!-- solution:start -->
**Solution:**

**Part 1: Byte Pair Encoding (BPE)**
<!-- solution:end -->



#### Exercise 1 › Part 1 › Question 1 — [0.5 pts]

<!-- {"item_id": "ex1/part1/q1", "points": 0.5, "points_source": "rubric_sum"} -->

1. Provide the **initial vocabulary**, making sure to include all necessary boundary markers (e.g., word-end symbols).

<!-- solution:start -->
**Solution:**

**1. Initial Vocabulary: 0.5 pts {</w>, e, l, n, o, r, w}**
<!-- solution:end -->

**Marking scheme:**
- 0.5 pts



#### Exercise 1 › Part 1 › Question 2 — [1.25 pts]

<!-- {"item_id": "ex1/part1/q2", "points": 1.25, "points_source": "rubric_sum"} -->

- 2. Determine the **top 5 BPE merges**.
  - If two merges have the same frequency, choose the one that comes first in alphabetical order. (Assume that any non-alphabetical character is ordered after the alphabetical ones.)

<!-- solution:start -->
**Solution:**

| 2. Top 5 BPE Merges: does "space low" come alphabetically before or after "e r"? If                       |
|-----------------------------------------------------------------------------------------------------------|
| we make the assumption I have stated with the question, there will be no doubt and                        |
| the $3^{rd}$ merge will be $e \rightarrow r$ . But, to be consistent with this, Merge 5 will be different |
| (as indicated below)                                                                                      |

| (M. M.) | ,                          |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |          |  |
|---------|----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|--|
| -       | Merge 1: $I \rightarrow o$ | Frequency: 4                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 1.25 pts |  |
|         | Merge 2: lo → w            | Frequency: 4                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 1.13 613 |  |
| -       | Merge 3: $e \rightarrow r$ | Frequency: 2                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |          |  |
|         |                            | The same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the same of the sa |          |  |

Merge 4: er  $\rightarrow$  </w> Frequency: 2

Merge 5: low  $\rightarrow$  </w> Frequency: 2 To be consistent with the

assumption, it should be  $low \rightarrow er</w>$
<!-- solution:end -->

**Marking scheme:**
- 1.25 pts



#### Exercise 1 › Part 1 › Question 3 — [0.5 pts]

<!-- {"item_id": "ex1/part1/q3", "points": 0.5, "points_source": "rubric_sum"} -->

3. Show the **final vocabulary** after performing the 5 merges.

<!-- solution:start -->
**Solution:**

**3**

```
3. Final Vocabulary:
                                             0.5 pts
{</w>, e, er</w>, low, low</w>, n, w}
```
<!-- solution:end -->

**Marking scheme:**
- 0.5 pts



#### Exercise 1 › Part 1 › Question 4 — [0.75 pts]

<!-- {"item_id": "ex1/part1/q4", "points": 0.75, "points_source": "rubric_sum"} -->

4. Using the learned 5 merges, segment the sentence:

new lower

<!-- solution:start -->
**Solution:**

**4. Segmentation of "new lower": 0.75 pts n e w </w > low er</w>**
<!-- solution:end -->

**Marking scheme:**
- 0.75 pts



### Exercise 1 › Part 2 — [4.25 pts]

<!-- {"item_id": "ex1/part2", "points": 4.25, "points_source": "heading"} -->

Part 2: Language Modeling

<!-- solution:start -->
**Solution:**

**Part 2: Language Modeling 4.25 pts**
<!-- solution:end -->



#### Exercise 1 › Part 2 › Question 1 — [0.25 pts]

<!-- {"item_id": "ex1/part2/q1", "points": 0.25, "points_source": "rubric_sum"} -->

**he lov ed stud ing**

**1. Recall the formula for computing the conditional probability of a word under the**

trigram Markov assumption.

<!-- solution:start -->
**Solution:**

The conditional probability of a word,  $w_i$ , given the two preceding words,  $w_{i-2}$  and  $w_{i-1}$ . under the trigram Markov assumption is calculated using the following Maximum **Likelihood Estimation (MLE)** formula:

$count(w_{i-2}, w_{i-1}, w_i)$ 

 $\overline{\operatorname{count}(w_{i-2},w_{i-1})}$ 

 $P(w_i \mid w_{i-2}, w_{i-1}) =$
<!-- solution:end -->

**Marking scheme:**
- 0.25 pts



#### Exercise 1 › Part 2 › Question 2 — [2.75 pts]

<!-- {"item_id": "ex1/part2/q2", "points": 2.75, "points_source": "rubric_sum"} -->

2. he is a stud ent Answer the following questions:

2. After adding the needed markers for trigram language model, provide the vocabulary and its size.

<!-- solution:start -->
**Solution:**

2. The vocabulary (V) is the set of all unique tokens, including the start (<s>) and end (</s>) markers needed for language modeling. Since the trigram model needs two preceding words, we must use two start markers: (s)(s)

The sentences are

```
<s> <s> he lov ed stud ing <s>
<s> <s> he is a stud ent <s>
```

- **Vocabulary (V):** { <s>, </s>, he, lov, ed, stud, ing, is, a, ent }
- **Vocabulary Size: 10**

**0.5 pts**

**2. Unigram, bigram and trigram counts and conditional probabilities (MLE)**

| Count Type                                                     | Token(s)                 | Count  |
|----------------------------------------------------------------|--------------------------|--------|
| Unigram (C(w <sub>i</sub> ))                                   | <b>(s)</b>               | 4      |
|                                                                | ⟨/s⟩                     | 2      |
|                                                                | he                       | 2      |
|                                                                | lov, ed, ing, is, a, ent | 1 each |
| Bigram (C(w <sub>i-1</sub> w <sub>i</sub> ))                   | (s)(s)                   | 2      |
|                                                                | (s) he                   | 2      |
|                                                                | he lov                   | 1      |
|                                                                | he is                    | 1      |
|                                                                | stud ent                 | 1      |
|                                                                | stud ing                 | 1      |
|                                                                | ent (/s)                 | 1      |
|                                                                | ing (/s)                 | 1      |
| Trigram (C(w <sub>i-2</sub> w <sub>i-1</sub> w <sub>i</sub> )) | (s)(s) he                | 2      |
|                                                                | (s) he lov               | 1      |
|                                                                | (s) he is                | 1      |
|                                                                | a stud ent               | 1      |
|                                                                | stud ent (/s)            | 1      |

Unigram probabilities: (N = 16) 
$$P(w_i) = \frac{\text{Count}(w_i)}{\sum_{i} \text{Count}(w_i)} = \frac{\text{Count}(w_i)}{N}$$

Bigram probabilities: 
$$P(w_i|w_{i-1}) = \frac{\text{Count}(w_{i-1}w_i)}{\text{Count}(w_{i-1})}$$

Trigram probabilities: 
$$P(w_i|w_{i-2}w_{i-1}) = \frac{\operatorname{Count}(w_{i-2}w_{i-1}w_i)}{\operatorname{Count}(w_{i-2}w_{i-1})}$$

| P( $\langle s \rangle$ ) = 0.2500 P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P( $he$ ) P | m Probabilities:<br>  <s>  = 0.5000<br/>  he   = 0.5000<br/>  he   = 0.5000<br/>  lov   = 1.0000<br/>  d   ed   = 1.0000<br/>  stud   = 0.5000<br/>  ing   = 1.0000<br/>  e   = 0.5000<br/>  s   = 1.0000<br/>  stud   = 0.5000<br/>  stud   = 0.5000<br/>  e   = 0.5000</s> | Trigram Probabilities:  P(he  <s>,<s>) = 1.0000  P(lov <s>,he) = 0.5000  P(ed he,lov) = 1.0000  P(stud lov,ed) = 1.0000  P(ing ed,stud) = 1.0000  P(</s> stud,ing) = 1.0000  P(s <s>,he) = 0.5000  P(a he,is) = 1.0000  P(stud is,a) = 1.0000  P(ent a,stud) = 1.0000  P(</s> stud,ent) = 1.0000</s></s> |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
<!-- solution:end -->

**Marking scheme:**
- 0.5 pts
- 0.75 pts 0.75 pts 0.75 pts



#### Exercise 1 › Part 2 › Question 3

<!-- {"item_id": "ex1/part2/q3", "points": null, "points_source": null} -->

3. Calculate all unigram, bigram, and trigram conditional probabilities for the provided corpus.



#### Exercise 1 › Part 2 › Question 4 — [1.25 pts]

<!-- {"item_id": "ex1/part2/q4", "points": 1.25, "points_source": "rubric_sum"} -->

- 4. Calculate the probability of each of the following sentences using the trigram
  - language model with additive smoothing (k = 0.5).

he is a stud ent

stud ent is home

<!-- solution:start -->
**Solution:**

4. Additive smoothing (Laplace variant) with k=0.5

Additive Smoothing Formula (Trigram):  $P_k(w_i|w_{i-2}w_{i-1}) = \frac{\text{Count}(w_{i-2}w_{i-1}w_i) + k}{\text{Count}(w_{i-2}w_{i-1}w_i)}$ 

 $Count(w_{i-2}w_{i-1})+k|V|$

| P(·<br>P(i<br>P(i | ( <s> <s> he) = 0.3571<br/>(<s> he is) = 0.2143<br/>(he is a) = 0.2500<br/>(is a stud) = 0.2500</s></s></s> | P( <s> <s> stud) = 0.0714<br/>P(<s> stud ent) = 0.1000<br/>P(stud ent is) = 0.0833<br/>P(ent is home) = 0.1000</s></s></s> |
|-------------------|-------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| ,                 | (is a stud) = 0.2500<br>(a stud ent) = 0.2500                                                               | P(ent is home) = 0.1000<br>P(is home ) = 0.1000                                                                            |

**Most Plausible Sentence: 0.25 pts**

Sentence 1 is more plausible - it appears in the training corpus with all observed trigrams.

The second sentence contains an OOV token home, which drastically reduces probability even with smoothing.

This is meant to be concluded after calculations.
<!-- solution:end -->

**Marking scheme:**
- 0.5 pts
- 0.5 pts
- 0.25 pts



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

<!-- solution:start -->
**Solution:**

**Solution:**

| Part 3: EM Algorithm           | 1.75 pts |  |  |
|--------------------------------|----------|--|--|
| Initial λ Parameters:          |          |  |  |
| $\lambda_1$ (unigram) = 0.3333 |          |  |  |
| $\lambda_2$ (bigram) = 0.3333  | 0.25 pts |  |  |

0.25 pts

$$\lambda_3$$
 (trigram) = 0.3333  
Expected Counts (E-step):

**E-step (compute responsibilities) and M-step (update λ)**

Procedure (standard EM for mixture of experts at each trigram position):

• For each trigram position t (every predicted token in training positions), compute:

$$\gamma_{t,1} = \frac{\lambda_1^{(0)} P_{uni}(w_t)}{\sum_{j=1}^3 \lambda_j^{(0)} P_j(w_t \mid \text{history})}$$

similarly  $\gamma_{t,2}$  for bigram term and  $\gamma_{t,3}$  for trigram term.

$$E[C_1] = 0.6474$$
  
 $E[C_2] = 5.0486$   
 $E[C_3] = 6.3040$ 

1 pts

Updated λ Parameters (M-step):

 $\lambda_1$  (unigram) = 0.0539

0.25 pts  $\lambda_2$  (bigram) = 0.4207

 $\lambda_3$  (trigram) = 0.5253

0.25 pts Interpretation:

Trigram model receives highest weight, indicating it's most predictive. The EM algorithm learns appropriate interpolation weights. Higher  $\lambda$  values indicate that model order is more reliable given the training data.
<!-- solution:end -->

**Marking scheme:**
- 0.25 pts
- 1 pts
- 0.25 pts
- 0.25 pts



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

**Marking scheme:**
- Total for Questition 1.1 2.5pts



##### Exercise 2 › Part 1 › Question 1.1 › (a) — [0.75 pts]

<!-- {"item_id": "ex2/part1/q1.1/a", "points": 0.75, "points_source": "rubric_sum"} -->

a. Calculate the Maximum Likelihood (ML) Estimates for  $P(C_{nos})$ ,  $P(C_{neg})$ ,  $P(C_{neu})$ .  $3 \times 0.25 =$

<!-- solution:start -->
**Solution:**

Priors: N = 6,  $N_{pos} = 2$ ,  $N_{neg} = 2$ ,  $N_{neu} = 2$  $P(C_{pos}) = P(C_{nea}) = P(C_{neu}) = 2/6 = 1/3$
<!-- solution:end -->

**Marking scheme:**
- 0.75



##### Exercise 2 › Part 1 › Question 1.1 › (b) — [1.75 pts]

<!-- {"item_id": "ex2/part1/q1.1/b", "points": 1.75, "points_source": "rubric_sum"} -->

Calculate Laplace-smoothed (add-1) conditional probabilities P(w|C) for words 'great', 'fine', 'not' for all classes by filling in the following table.

- $\hat{P}(w_i \mid c) = \frac{count(w_i, c)}{\Box (count(w, c))}$

 $w \square V$

<!-- solution:start -->
**Solution:**

$$Add-1\ conditional\ proba = \frac{N_w + 1}{N_{tokens,c} + |\mathcal{V}|}.$$

$$\bullet \ \ N_{tokens,pos} = 8 \ \ N_{tokens,neg} = 9 \ \ N_{tokens,neu} = 8$$

| Word (w) | $Count(C_{pos})$ | $P(w C_{pos})$   | $Count(C_{neg})$ | $P(w C_{neg}$    | $Count(C_{neu})$ | $(w C_{neu})$    |
|----------|------------------|------------------|------------------|------------------|------------------|------------------|
| 'great'  | 2                | 3/24 ≈<br>0.125  | 1                | 2/25 =<br>0.0800 | 1                | 2/24 ≈<br>0.0833 |
| 'fine'   | 1                | 2/24 ≈<br>0.0833 | 0                | 1/25 =<br>0.0400 | 1                | 2/24 =<br>0.0833 |
| 'not'    | 0                | 1/24 ≈<br>0.0417 | 2                | 3/25 =<br>0.1200 | 1                | 2/24 ≈<br>0.0833 |
<!-- solution:end -->

**Marking scheme:**
- 0.25pts for the formula.
- In the table: a totally correct row gets 0.5; 2 answers correct in a row get 0.25; otherwise; 0
- (Max total for table 1.5 pts)



#### Exercise 2 › Part 1 › Question 1.2 — [3 pts]

<!-- {"item_id": "ex2/part1/q1.2", "points": 3.0, "points_source": "heading"} -->

**Question 1.2: Total for Question 1.2 3pts**

**Marking scheme:**
- Total for Questition 1.2 3pts



##### Exercise 2 › Part 1 › Question 1.2 › (a) — [2.5 pts]

<!-- {"item_id": "ex2/part1/q1.2/a", "points": 2.5, "points_source": "rubric_sum"} -->

a. Classify  $D_{test}$  using Multinomial Naive Bayes with log probabilities. Show the details of the work in the following table and then give the final predicted class.

<!-- solution:start -->
**Solution:**

1.  $D_{test} = \{\text{'plot','is','fine','but','not','great'}\}$

- We need P('plot'|C), P('is'|C), P('but'|C). (Counts: 'plot': pos=1, neg=1, neu=1; 'is': pos=0, neg=0, neu=2; 'but': pos=0, neg=0, neu=0).
- Log probabilities table:

In this table: a totally correct row gets 0.25; otherwise; 0 (Max total for table 1.5 pts)

|         |                             | 1                           |                             |
|---------|-----------------------------|-----------------------------|-----------------------------|
| Word    | In P(w   C <sub>pos</sub> ) | In P(w   C <sub>neg</sub> ) | In P(w   C <sub>neu</sub> ) |
| 'plot'  | $ln(2/24) \approx -2.49$    | ln(1/25) ≈ -3.22            | $ln(2/24) \approx -2.49$    |
| 'is'    | $ln(1/24) \approx -3.18$    | $ln(1/25) \approx -3.22$    | $ln(3/24) \approx -2.08$    |
| 'fine'  | $ln(2/24) \approx -2.49$    | ln(1/25) ≈ -3.22            | ln(2/24) ≈ -2.49            |
| 'but'   | $ln(1/24) \approx -3.18$    | ln(1/25) ≈ -3.22            | $ln(1/24) \approx -3.18$    |
| 'not'   | ln(1/24) ≈ -3.18            | ln(3/25) ≈ -2.19            | ln(2/24) ≈ -2.49            |
| 'great' | ln(3/24) ≈ -2.08            | In(2/25) ≈ -2.53            | ln(2/24) ≈ -2.49            |

The priors for the 3 classes are all the same  $ln(1/3) \approx -1.10$ 

Score<sub>pos</sub> 
$$\approx -1.10 + (-2.49 - 3.18 - 2.49 - 3.18 - 3.18 - 2.08) \approx -17.7$$
 0.25

- **Score**<sub>neg</sub>  $\approx -1.10 + (-3.22 3.22 3.22 3.22 2.19 2.53) \approx -18.7$  0.25
- Score<sub>neu</sub>  $\approx -1.10 + (-2.49 2.08 2.49 3.18 2.49 2.49) \approx -16.32 0.25$

$$Score_{pos} \approx -17.7$$
,  $Score_{neg} \approx -18.7$ ,  $Score_{neu} \approx -16.32$ 

Predicted class:  $C_{neu}$  (Neutral), as -16.32 is the highest score. 0.25
<!-- solution:end -->

**Marking scheme:**
- statiting the formula 0.25
- In this table: a totally correct row gets 0.25; otherwise; 0 (Max total for table 1.5 pts)
- 0.25
- 0.25
- 0.25
- 0.25



##### Exercise 2 › Part 1 › Question 1.2 › (b) — [0.25 pts]

<!-- {"item_id": "ex2/part1/q1.2/b", "points": 0.25, "points_source": "heading"} -->

b. Which class is most penalized by the word 'not' and why? 0.25

<!-- solution:start -->
**Solution:**

The class most penalized by the word 'not' is  $C_{pos}$  (Positive). This is because  $P('not'|C_{pos}) \approx$ 0.0435 is the **lowest** conditional probability estimate for 'not' among the three classes (the other two being 0.125 for C<sub>neg</sub> and 0.087 for C<sub>neu</sub>). Since Naive Bayes multiplies these probabilities, a small probability results in the largest negative log probability (most penalizing evidence) for C<sub>oos</sub>,
<!-- solution:end -->

**Marking scheme:**
- (0.25 for correct answer and meaningful explanatition; otherwise, 0)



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

<!-- solution:start -->
**Solution:**

$x = \{\text{'plot'}: 1, \text{'is'}: 1, \text{'fine'}: 1, \text{'but'}: 1, \text{'not'}: 1, \text{'great'}: 1\}.$ 

D<sub>test</sub> = {'plot', 'is', 'fine', 'but', 'not', 'great'}. (Features with zero weights are ignored.)

Raw scores  $(z = w \cdot x + b)$ :

$$z_{pos} = b_{pos} + w_{pos,'great'} + w_{pos,'fine'} + w_{pos,'not'} + w_{pos,'plot'}$$
$$z_{pos} = (-0.2) + (+1.8) + (+0.1) + (-1.2) + (+0.3) = 0.8$$
 0.25

$$z_{pos} = (-0.2) + (+1.8) + (+0.1) + (-1.2) + (+0.3) = 0.8$$
 0.25   
 $Z_{neg} = b_{neg} + w_{neg,'areat'} + w_{neg,'fine'} + w_{neg,'not'} + neg_{'plot'}$ 

 $z_{neg} = (-0.1) + (-0.5) + (-0.2) + (+1.5) + (+0.0) = 0.7$  0.25
<!-- solution:end -->

**Marking scheme:**
- Max total for A2.1: 0.75 pt
- 0.25
- 0.25



##### Exercise 2 › Part 2 › Question 2.1 › (2) — [0.25 pts]

<!-- {"item_id": "ex2/part2/q2.1/2", "points": 0.25, "points_source": "rubric_sum"} -->

2. Calculate the **predicted probability** for the neutral class  $P(C_{neu}|D_{test})$ . (Recall that  $C_{neu}$  is used as the **reference class**).

<!-- solution:start -->
**Solution:**

P(C<sub>neu</sub>|D<sub>test</sub>) (Reference class probability): 
$$P(C_{neu}|x) = \frac{1}{1 + e^{z_{pos}} + e^{z_{neg}}}$$

 $P(C_{neu}|\mathbf{x}) = \frac{1}{1 + e^{0.8} + e^{0.7}} \approx 0.191$  0.25
<!-- solution:end -->

**Marking scheme:**
- 0.25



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

<!-- solution:start -->
**Solution:**

We use  $D_1$ : 'great movie to watch'  $(y = [1, 0, 0] \text{ for } C_{pos})$ . Scores:  $z_{\text{nos}} = 1.0$ ,  $z_{\text{neg}} = -0.5$ . (These values are used because GD is performed during training. and so the partial scores are used.)
<!-- solution:end -->

**Marking scheme:**
- Max total for A2.2: 2.25 pts



##### Exercise 2 › Part 2 › Question 2.2 › (1) — [0.25 pts]

<!-- {"item_id": "ex2/part2/q2.2/1", "points": 0.25, "points_source": "rubric_sum"} -->

1. Calculate Probabilities  $\widehat{P}(C|D1)$  for the 3 classes. (Recall: y is a one-hot vector [1, 0, 0] for  $C_{pos}$ .)

<!-- solution:start -->
**Solution:**

$$\frac{e^{1.0}}{1 + e^{1.0} + e^{-0.5}} \approx \frac{2.718}{1 + 2.718 + 0.606} \approx \frac{2.718}{4.324} \approx 0.6286$$

$$P_{neg} \approx \frac{e^{-0.5}}{4.324} \approx 0.1401,$$

$$P_{neu} \approx \frac{1}{4.324} \approx 0.2313$$

.
<!-- solution:end -->

**Marking scheme:**
- Stating the formula 0.25 and (0.25 pts for each of the 3 correct answers)



##### Exercise 2 › Part 2 › Question 2.2 › (2) — [0.25 pts]

<!-- {"item_id": "ex2/part2/q2.2/2", "points": 0.25, "points_source": "rubric_sum"} -->

**2. Calculate the Cross-Entropy Loss ( $L_{CE}$ ):**

<!-- solution:start -->
**Solution:**

Cross-Entropy Loss (
$$L_{CE}$$
): The true class is  $C_{pos}$  ( $y_{pos}$  = 1). 
$$L_{CE} = -\sum_{k=1}^{K} y_k \ln(\hat{P}(c_k|D_1)) = -y_{pos} \ln(P_{pos}) = -(1) \ln(0.6286) \approx 0.4643$$
 0.25 pts
<!-- solution:end -->

**Marking scheme:**
- 0.25 pts



##### Exercise 2 › Part 2 › Question 2.2 › (3) — [0.25 pts]

<!-- {"item_id": "ex2/part2/q2.2/3", "points": 0.25, "points_source": "rubric_sum"} -->

3. Gradient Calculation: The gradient component for the positive weight of 'great' is:

Calculate this gradient component for  $D_1$ .

$$\partial L_{CF}$$

 $\frac{\partial L_{CE}}{\partial w_{pos,'great'}} = (\hat{P}(C_{pos}|D_1) - y_{pos}) \cdot x_{'great'}$

<!-- solution:start -->
**Solution:**

Gradient Calculation  $\frac{\partial L_{CE}}{\partial w_{pos,'areat'}}$ : The gradient term for a weight  $w_k$  is

(Predicted Probability - True Probability) \* Feature Count.

- $\frac{\partial L_{CE}}{\partial w_{pos,'great'}} = (\hat{P}(C_{pos}|D_1) y_{pos}) \cdot x_{'great'} = (0.6286 1) \cdot 1 = -0.3714$
<!-- solution:end -->

**Marking scheme:**
- stating the formula 0.25; and 0.25 pts for the correct answer



##### Exercise 2 › Part 2 › Question 2.2 › (4) — [0.25 pts]

<!-- {"item_id": "ex2/part2/q2.2/4", "points": 0.25, "points_source": "rubric_sum"} -->

4. Perform one step of Gradient Descent to update  $w_{pos,'great'}$  using a learning rate of  $\eta = 0.1$ . What is the new weight value?

<!-- solution:start -->
**Solution:**

Weight update ( $\eta = 0.1$ ):

true class) stronger.

stating the formula 0.25; and 0.25 pts for the correct answer The weight increased, moving towards the direction that correctly makes the prediction for  $C_{nos}$  (the

**$W_{pos.'areat',new} = 1.8 - 0.1 * (-0.3714) \approx 1.8371$**

 $w_{new} = w_{old} - \eta \cdot \frac{\partial L_{CE}}{\partial w_{old}}$
<!-- solution:end -->

**Marking scheme:**
- stating the formula 0.25; and 0.25 pts for the correct answer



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

<!-- solution:start -->
**Solution:**

- Recall for  $C_{new}$  (How many actual Neutral reviews were correctly identified):  $Recall(C_{neu}) = \frac{\text{True Neutrals}}{\text{Total Actual Neutrals}} = \frac{30}{50} = 0.60$ 0.25 pts

• Precision for  $C_{pos}$  (*How many reviews predicted as Positive were actually Positive*):

Precision for 
$$C_{pos}$$
 (How many reviews predicted as Positive were actually Positive):
$$Precision(C_{pos}) = \frac{\text{True Positives}}{\text{Total Predicted Positives}} = \frac{40}{50} = 0.80 \quad \textbf{0.25 pts}$$
<!-- solution:end -->

**Marking scheme:**
- Max total for A3.2: 0.5 pts
- 0.25 pts
- 0.25 pts



#### Exercise 2 › Part 3 › Question 3.3 — [1 pt]

<!-- {"item_id": "ex2/part3/q3.3", "points": 1.0, "points_source": "total_for"} -->

Question 3.3: Microaveraging and Macroaveraging

Using the confusion matrix from Question 3.2, calculate the overall performance of the classifier by

determining the Micro-Averaged F1-score and the Macro-Averaged F1-score.

<!-- solution:start -->
**Solution:**

First, we need the True Positives (TP), False Positives (FP), and False Negatives (FN) for each class \$c\$:

| Class (c) TP <sub>c</sub>  |    | <b>FP</b> <sub>c</sub> | FNc      |  |
|----------------------------|----|------------------------|----------|--|
| $C_{pos}$                  | 40 | 0+10 = 10              | 5+5 = 10 |  |
| $C_{neg}$                  | 45 | 5+10 = 15              | 0+5 = 5  |  |
| <i>C</i> <sub>neu</sub> 30 |    | 5+5 = 10               | 10+10=20 |  |

**1. Macro-Averaged F1-score**

Macro-averaging calculates metrics for each class individually and then averages the results. This treats all classes equally, regardless of their size.

$$P_c = \frac{TP_c}{TP_c + FP_c}$$
  $R_c = \frac{TP_c}{TP_c + FN_c}$   $F1_c = \frac{2.P_c.R_c}{P_c + R_c}$ 

C<sub>pos</sub> Metrics:

$$Precision_{pos} = \frac{40}{40 + 10} = 0.80$$

$$Recall_{pos} = \frac{40}{40 + 10} = 0.80$$

$$F1_{pos} = \frac{2 * 0.80 * 0.80}{0.80 + 0.80} = 0.80$$

Cneg Metrics:

$$Precision_{neg} = \frac{45}{45 + 15} = 0.75$$

$$Recall_{neg} = \frac{45}{45 + 5} = 0.90$$

$$F1_{neg} = \frac{2 * 0.75 * 0.90}{0.75 + 0.90} \approx 0.8182$$

• Cneu Metrics:

$$Precision_{neu} = \frac{30}{30 + 10} = 0.75$$

$$Recall_{neu} = \frac{30}{30 + 20} = 0.60$$

$$F1_{neu} = \frac{2 * 0.75 * 0.60}{0.75 + 0.60} = 0.6667$$

 $Macro-Recall=\frac{Recall_{pos}+Recall_{neg}+Recall_{neu}}{3}=\frac{0.80+0.90+0.60}{3}\approx 0.767\,$  0.5 pts (including all the calculations that lead to it, Sum of TP, etc.)

$$Macro - F1 = \frac{F1_{pos} + F1_{neg} + F1_{neu}}{3} = \frac{0.80 + 0.8182 + 0.6667}{3} \approx 0.7616$$

**2.** Micro-Averaged F1-score This question was dropped at the last minute; it does not appear in the exam statement so as not to make it too long.

Micro-averaging sums the individual TPs, FPs, and FNs across all classes to calculate a single overall Precision and Recall. This method is dominated by the performance on the largest classes.

$$\sum TP = 40 + 45 + 30 = 115$$

$$\sum FP = 10 + 15 + 10 = 35$$

$$\sum FN = 10 + 5 + 20 = 35$$

$$Micro - Precision = \frac{\sum TP}{\sum TP + \sum FP} = \frac{115}{115 + 35} = 0.7667$$
 0.5 pts (including all the calculations that lead to it, Sum of TP, etc.)
$$Micro - Recall = \frac{\sum TP}{\sum TP + \sum FN} = \frac{115}{115 + 35} = 0.7667$$

$$Micro - F1 = \frac{2. Micro - Precision \cdot Micro - Recall}{Micro - Precision + Micro - Recall} = \frac{2 * 0.7667 * 0.7667}{0.7667 + 0.7667} = 0.7667$$
<!-- solution:end -->

**Marking scheme:**
- Max total for A3.3: 1 pt
- 0.5 pts (including all the
- calculations that lead to it, Sum of TP, etc.)
- This questition was dropped at the last minute; it does not appear in the
- exam statement so as not to make it too long.
- 0.5 pts (including all the calculations that
- lead to it, Sum of TP, etc.)


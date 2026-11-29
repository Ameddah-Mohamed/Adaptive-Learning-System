---
Title: NLP Midterm 2024-2025
Exam_Type: Midterm
Academic_Year: 2024-2025
Date: 28/11/2024
Duration: 1 hour 30 minutes
Total_Points: 20.0
Marks_Table:
  Exercise 1: 7.5
  Exercise 2: 13.0
Source_Type: Past_Exam
Linked_File: NLP midterm exam with answers 2024-2025.pdf
Contains_Solutions: False
Visibility: student_safe
---

# NLP Midterm 2024-2025 (questions only)

## Instructions / header

<!-- {"item_id": "preamble", "points": null, "points_source": null} -->

| The National Higher School of Artificial Intelligence | Exercise 1 | / 7.5 |
|-------------------------------------------------------|------------|-------|
| Natural Language Processing Final Exam 28/11/2024     | Exercise 2 | / 13  |
| Duration: 1 hour 30 minutes                           |            | /20.5 |
|                                                       | TOTAT      |       |
|                                                       | TOTAL      | /20   |



## Exercise 1 — [7.5 pts]

<!-- {"item_id": "ex1", "points": 7.5, "points_source": "heading"} -->

**Exercise 1: 7.5 points**

In this exercise, you will build a modified version of the multinomial Naive Bayes classifier that uses a bigram language model for sentiment classification.

****Training Data****

- Positive (pos): "Liking movie, good acting!!"
  - Positive (pos): "Liked acting, really good!"
  - Negative (neg): "Really bad! Bad acting!!"
  - Negative (neg): "Played badly, real bad!! Hating movie!"



### Exercise 1 › Part 1 — [1 pt]

<!-- {"item_id": "ex1/part1", "points": 1.0, "points_source": "heading", "breakdown": [0.25, 0.75]} -->

**Part 1 - Naive Bayes Formula (0.25+0.75 = 1 point)**



##### Exercise 1 › Part 1 › (a) — [0.25 pts]

<!-- {"item_id": "ex1/part1/a", "points": 0.25, "points_source": "from_parent_breakdown"} -->

**a.** Write the general Naive Bayes formula (the base formula, without using the log-linear form).



##### Exercise 1 › Part 1 › (b) — [0.75 pts]

<!-- {"item_id": "ex1/part1/b", "points": 0.75, "points_source": "from_parent_breakdown"} -->

****b.** Write a modified version of the formula that incorporates a bigram language model (still without using the log-linear form).**



### Exercise 1 › Part 2 — [5 pts]

<!-- {"item_id": "ex1/part2", "points": 5.0, "points_source": "heading", "breakdown": [1.0, 1.0, 3.0]} -->

**Part 2 - Sentiment Classification: (1+1+3=5 points)**

- Given the following assumptions:
- Preprocessing will include word tokenization, punctuation removal, word normalization, and lemmatization. Special tokens that are necessary for the bigram language model will also be
- added.

   Add-1 smoothing (Laplace smoothing) will be applied for the language model.



##### Exercise 1 › Part 2 › (a) — [1 pt]

<!-- {"item_id": "ex1/part2/a", "points": 1.0, "points_source": "from_parent_breakdown"} -->

****a.** Provide the training sentences after preprocessing.**



##### Exercise 1 › Part 2 › (b) — [1 pt]

<!-- {"item_id": "ex1/part2/b", "points": 1.0, "points_source": "from_parent_breakdown"} -->

**b.** Provide the add-1 smoothing equation that will be used for the language model as well as the content of the vocabulary V that will be used in it.



##### Exercise 1 › Part 2 › (c) — [3 pts]

<!-- {"item_id": "ex1/part2/c", "points": 3.0, "points_source": "from_parent_breakdown"} -->

- Using the assumptions above, and the modified formula from question 1.b, classify the sentiment of the following test sentences. Show your calculations in detail.
- Test Sentences:

- **Sent 1**: "Liked acting, bad!!!" Sent 2: "Really bad!!! liking movie, good!"



### Exercise 1 › Part 3 — [1.5 pts]

<!-- {"item_id": "ex1/part3", "points": 1.5, "points_source": "heading", "breakdown": [0.5, 0.5, 0.5]} -->

**Part 3 – Reflection (0.5+0.5+0.5 = 1.5 points)**



##### Exercise 1 › Part 3 › (a) — [0.5 pts]

<!-- {"item_id": "ex1/part3/a", "points": 0.5, "points_source": "from_parent_breakdown"} -->

**a. Do you think lemmatization was useful in this exercise? Justify your answer.**



##### Exercise 1 › Part 3 › (b) — [0.5 pts]

<!-- {"item_id": "ex1/part3/b", "points": 0.5, "points_source": "from_parent_breakdown"} -->

**b. Do you think the bigram language model was useful in this exercise? Justify your answer.**



##### Exercise 1 › Part 3 › (c) — [0.5 pts]

<!-- {"item_id": "ex1/part3/c", "points": 0.5, "points_source": "from_parent_breakdown"} -->

c. What would happen if we had used a 4-gram language model instead? Justify your reasoning.



## Exercise 2 — [13 pts]

<!-- {"item_id": "ex2", "points": 13.0, "points_source": "heading"} -->

**Exercise 2: 13 points In this exercise, you will use a modified TF-IDF formula to represent a set of documents,**

**Training Data** 

You are given the following set of documents:

considering both unigram and bigram features.

- **Document 1**: "He loves music."
- **Document 2**: "He love programming." • **Document 3**: "He loves programing and traveling!"



### Exercise 2 › Part 1 — [2 pts]

<!-- {"item_id": "ex2/part1", "points": 2.0, "points_source": "heading", "breakdown": [1.0, 1.0]} -->

**Part 1 - Standard TF-IDF Formula (1 + 1 = 2 point)**



##### Exercise 2 › Part 1 › (a) — [1 pt]

<!-- {"item_id": "ex2/part1/a", "points": 1.0, "points_source": "from_parent_breakdown"} -->

a) Write the general TF-IDF formula (the base formula, without using the log) stating what each factor represents.



##### Exercise 2 › Part 1 › (b) — [1 pt]

<!-- {"item_id": "ex2/part1/b", "points": 1.0, "points_source": "from_parent_breakdown"} -->

b) Write a modified version of the TF-IDF formula that applies 1+log 10 (TF) to the term frequency and [1+log 10 (IDF)]2 to the inverse document frequency. Explain the goal of these adjustments. There's no need to add 1 to TF or IDF inside the logarithm, as we assume that TF-IDF will only be calculated for terms that exist in the vocabulary (0 otherwise).



### Exercise 2 › Part 2 — [6 pts]

<!-- {"item_id": "ex2/part2", "points": 6.0, "points_source": "heading", "breakdown": [1.5, 1.0, 3.5]} -->

**Part 2 - Modified TF-IDF (1.5 + 1 + 3.5 = 6 points)**

TF-IDF will use the formula from 1.b.

- Given the following assumptions:

   Preprocessing will include word tokenization, punctuation removal, word

  parmalization propours and connectors removal, and lammatization
- normalization, pronouns and connectors removal, and lemmatization.

   The TF-IDF will consider both unigrams and bigrams as features.



##### Exercise 2 › Part 2 › (a) — [1.5 pts]

<!-- {"item_id": "ex2/part2/a", "points": 1.5, "points_source": "from_parent_breakdown"} -->

****a.** Provide the resulting training documents after preprocessing.**



##### Exercise 2 › Part 2 › (b) — [1 pt]

<!-- {"item_id": "ex2/part2/b", "points": 1.0, "points_source": "from_parent_breakdown"} -->

****b.** Build the vocabulary from the training data and provide its size.**



##### Exercise 2 › Part 2 › (c) — [3.5 pts]

<!-- {"item_id": "ex2/part2/c", "points": 3.5, "points_source": "from_parent_breakdown"} -->

c. Compute the IDF scores for each entry in the vocabulary for each document (fill the below matrix).



### Exercise 2 › Part 3 — [5 pts]

<!-- {"item_id": "ex2/part3", "points": 5.0, "points_source": "heading", "breakdown": [2.0, 3.0]} -->

**Part 3 - Query Representation and Similarity (2 + 3 = 5 points)**



##### Exercise 2 › Part 3 › (a) — [2 pts]

<!-- {"item_id": "ex2/part3/a", "points": 2.0, "points_source": "from_parent_breakdown"} -->

- a) For the given test query: "He loves music, programming, and traveling.", represent it along with all the training documents using the TF-IDF matrix below.
  Begin by listing all the terms (entries) in the TF-IDF vocabulary as the first row of the
  - matrix.
    For each document (including the test query), calculate and populate the TF-IDF values for each term in the vocabulary.
  - values for each term in the vocabulary.
    The result will be a vector representation of each document, including the test query.



##### Exercise 2 › Part 3 › (b) — [3 pts]

<!-- {"item_id": "ex2/part3/b", "points": 3.0, "points_source": "from_parent_breakdown"} -->

b) Write the cosine similarity equation that finds the similarity between two vectors. Use this equation to calculate the cosine similarity between the query vector and each training document vector. Rank the training documents based on their similarity to the query, from

highest to lowest.


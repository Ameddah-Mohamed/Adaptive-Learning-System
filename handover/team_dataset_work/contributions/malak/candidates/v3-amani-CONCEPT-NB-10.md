id: v3-amani-CONCEPT-NB-10
answer_sha256: 5c045bf10f4ddead12fc2f3ae47d08fd6c5207484759b8483dfab0937a50e4db
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch04 p29,30,31,33
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: No worked example of the estimates; added a full example with priors, likelihoods and smoothing.

# Question and answer: shown/v3-amani-CONCEPT-NB-10.txt

=== corrected_answer ===
Multinomial Naive Bayes uses **maximum likelihood estimates**: simply the frequencies in the training data.

**1. The prior of each class:** the fraction of training documents in that class.

$$\hat{P}(c_j) = \frac{N_{c_j}}{N_{total}}$$

**2. The likelihood of each word given the class:** the fraction of times the word appears among all the words of all the documents of that class.

$$\hat{P}(w_i \mid c_j) = \frac{count(w_i, c_j)}{\sum_{w \in V} count(w, c_j)}$$

**The mega-document.** Concatenate all the training documents of class $c_j$ into one document, $Text_j$. Then $\hat{P}(w_i \mid c_j)$ is just the frequency of $w_i$ in that mega-document.

**The vocabulary V** is the union of the word types of all classes, so every class needs a probability for every word.

**Worked example.** Three training documents:

- positive: *great fun*, *great plot*
- negative: *boring plot*

Priors: 2 of the 3 documents are positive, so $\hat{P}(+) = 2/3 \approx 0.667$ and $\hat{P}(-) = 1/3 \approx 0.333$.

Vocabulary: V = {great, fun, plot, boring}, so |V| = 4.

Positive mega-document: *great fun great plot*, 4 tokens.

- $\hat{P}(\text{great} \mid +) = 2/4 = 0.5$
- $\hat{P}(\text{fun} \mid +) = 1/4 = 0.25$
- $\hat{P}(\text{plot} \mid +) = 1/4 = 0.25$
- $\hat{P}(\text{boring} \mid +) = 0/4 = 0$

Check: $0.5 + 0.25 + 0.25 + 0 = 1$.

Negative mega-document: *boring plot*, 2 tokens: boring and plot get $1/2 = 0.5$ each, while great and fun get 0.

**The problem these zeros cause.** A positive test review containing *boring* would get probability 0 for the positive class, whatever its other words. So in practice the counts are smoothed. The learning algorithm in the slides uses

$$\hat{P}(w_k \mid c_j) = \frac{n_k + \alpha}{n + \alpha |V|}$$

where $n_k$ is the count of $w_k$ in $Text_j$ and n the number of tokens in $Text_j$. With $\alpha = 1$ (add-one smoothing), for the positive class:

- great: $(2 + 1) / (4 + 4) = 3/8 = 0.375$
- fun: $(1 + 1) / (4 + 4) = 2/8 = 0.25$
- plot: $(1 + 1) / (4 + 4) = 2/8 = 0.25$
- boring: $(0 + 1) / (4 + 4) = 1/8 = 0.125$

Check: $0.375 + 0.25 + 0.25 + 0.125 = 1$. No word has probability 0 any more.

**Summary of the algorithm:** extract V; for each class, compute the prior and build $Text_j$; for each word, count $n_k$ in $Text_j$ and compute the smoothed likelihood.

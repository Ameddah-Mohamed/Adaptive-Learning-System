id: v3-amani-CONCEPT-RNN-06
answer_sha256: acfd40c9a1928046fd3fe743684e6fbcea6fab24c36806672154d951d91017e8
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch08 p13,14,15
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: The index remark was confusing and there was no worked example; clarified and added a numeric example.

# Question and answer: shown/v3-amani-CONCEPT-RNN-06.txt

=== corrected_answer ===
**Input.** The words are one-hot vectors $\mathbf{x}_t$ of size $|V| \times 1$.

**At each time step t**, three computations:

$$\mathbf{e}_t = E\mathbf{x}_t \qquad \text{(embedding of the current word)}$$

$$\mathbf{h}_t = g(U\mathbf{h}_{t-1} + W\mathbf{e}_t) \qquad \text{(new hidden state)}$$

$$\mathbf{y}_t = \text{softmax}(V\mathbf{h}_t) \qquad \text{(distribution over the vocabulary)}$$

**Shapes:** E is $d \times |V|$, so $\mathbf{e}_t$ is $d \times 1$. W is $d_h \times d$ and U is $d_h \times d_h$, so $\mathbf{h}_t$ is $d_h \times 1$. V is $|V| \times d_h$, so $V\mathbf{h}_t$ and $\mathbf{y}_t$ are $|V| \times 1$.

**Reading the equations:**

1. E retrieves the embedding of the current word.
2. The hidden state combines that embedding with the previous hidden state, so it carries information about all the preceding words.
3. $V\mathbf{h}_t$ gives one score per vocabulary word, and the softmax turns the scores into probabilities.

**Next-word probability.** The probability that word k of the vocabulary comes next is the k-th component of the output: $\mathbf{y}_t[k]$.

**Sentence probability.** Multiply the probabilities that the model gives to each true word, one step at a time:

$$P(w_{1:n}) = \prod_{i=1}^{n} P(w_i \mid w_{1:i-1})$$

The slides write each factor as $\mathbf{y}_i[w_i]$: the probability of the true word $w_i$ at time step i. It is read from the output computed after the words before $w_i$ have been processed.

**Worked example.** Suppose that for the sentence *I like tea* the model gives:

- $P(\text{I} \mid \text{start}) = 0.2$
- $P(\text{like} \mid \text{I}) = 0.1$
- $P(\text{tea} \mid \text{I like}) = 0.05$

Then:

- $0.2 \times 0.1 = 0.02$
- $0.02 \times 0.05 = 0.001$

So $P(\text{I like tea}) = 0.001$.

Check: the result is smaller than every factor, as a product of probabilities must be. For long sentences these products get very small, so in practice the log probabilities are added instead: $\log_{10} 0.2 + \log_{10} 0.1 + \log_{10} 0.05 \approx -0.699 - 1 - 1.301 = -3$, and $10^{-3} = 0.001$.

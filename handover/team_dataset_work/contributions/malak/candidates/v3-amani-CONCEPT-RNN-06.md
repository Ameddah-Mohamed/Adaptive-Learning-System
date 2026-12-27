id: v3-amani-CONCEPT-RNN-06
answer_sha256: acfd40c9a1928046fd3fe743684e6fbcea6fab24c36806672154d951d91017e8
reviewer: malak
date: 2026-12-27
decision: fix
checked_pages: ch08 p13,14,15
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Indexing aligned: y_t predicts w_(t+1), so w_i is scored with y_(i-1) after a start token; 'at most' replaces 'smaller than'.

# Question and answer: shown/v3-amani-CONCEPT-RNN-06.txt

=== corrected_answer ===
**Input.** The words are one-hot vectors $\mathbf{x}_t$ of size $|V| \times 1$. The sentence starts with a start token, $w_0$ = `<s>`.

**At each time step t**, three computations:

$$\mathbf{e}_t = E\mathbf{x}_t \qquad \text{(embedding of the current word)}$$

$$\mathbf{h}_t = g(U\mathbf{h}_{t-1} + W\mathbf{e}_t) \qquad \text{(new hidden state)}$$

$$\mathbf{y}_t = \text{softmax}(V\mathbf{h}_t) \qquad \text{(distribution over the vocabulary)}$$

**Shapes:** E is $d \times |V|$, so $\mathbf{e}_t$ is $d \times 1$. W is $d_h \times d$ and U is $d_h \times d_h$, so $\mathbf{h}_t$ is $d_h \times 1$. V is $|V| \times d_h$, so $V\mathbf{h}_t$ and $\mathbf{y}_t$ are $|V| \times 1$.

**Reading the equations:**

1. E retrieves the embedding of the current word $w_t$.
2. The hidden state combines it with the previous hidden state, so it carries information about all the words so far.
3. $V\mathbf{h}_t$ gives one score per vocabulary word, and the softmax turns the scores into probabilities.

**Next-word probability.** After reading $w_t$, the output $\mathbf{y}_t$ is the distribution over the **next** word: the probability that word k comes next is $\mathbf{y}_t[k]$.

**Sentence probability.** So the true word $w_i$ is scored by the output of the step before it, $\mathbf{y}_{i-1}$:

$$P(w_{1:n}) = \prod_{i=1}^{n} P(w_i \mid w_{0:i-1}) = \prod_{i=1}^{n} \mathbf{y}_{i-1}[w_i]$$

The first factor uses $\mathbf{y}_0$, computed after reading `<s>`. The slides write each factor as $\mathbf{y}_i[w_i]$, numbering the output by the word it predicts; it is the same quantity.

**Worked example.** For *I like tea*, suppose the model gives:

- $\mathbf{y}_0[\text{I}] = P(\text{I} \mid \texttt{<s>}) = 0.2$
- $\mathbf{y}_1[\text{like}] = P(\text{like} \mid \texttt{<s>}\ \text{I}) = 0.1$
- $\mathbf{y}_2[\text{tea}] = P(\text{tea} \mid \texttt{<s>}\ \text{I like}) = 0.05$

Then:

- $0.2 \times 0.1 = 0.02$
- $0.02 \times 0.05 = 0.001$

So $P(\text{I like tea}) = 0.001$.

Check: a product of probabilities is at most each of its factors, since every factor is at most 1. Here 0.001 is below 0.2, 0.1 and 0.05. For long sentences these products get very small, so in practice the log probabilities are added: $\log_{10} 0.2 + \log_{10} 0.1 + \log_{10} 0.05 \approx -0.699 - 1 - 1.301 = -3$, and $10^{-3} = 0.001$.

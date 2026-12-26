id: v3-amani-CONCEPT-TRF-04
answer_sha256: 622828ea14657f9deaa0a43745e3ca96135ce9f005d611d9be7772e7bfc9f83f
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch09 p18,19,20,21,22,23
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Formulas only, no worked example; added a complete numeric example with every intermediate value.

# Question and answer: shown/v3-amani-CONCEPT-TRF-04.txt

=== corrected_answer ===
**Goal.** Given token embeddings $\mathbf{x}_1, \dots, \mathbf{x}_i$, produce an output $\mathbf{a}_i$ for position $i$: a weighted sum of the vectors up to $i$, each weighted by its similarity to $\mathbf{x}_i$.

**Step 1: score.** Compare $\mathbf{x}_i$ with each $\mathbf{x}_j$ for $j \le i$, itself included, using the dot product:

$$\text{score}(\mathbf{x}_i, \mathbf{x}_j) = \mathbf{x}_i \cdot \mathbf{x}_j$$

**Step 2: normalise.** Turn the scores into weights with a softmax over $j \le i$, so they are positive and sum to 1:

$$\alpha_{ij} = \text{softmax}(\text{score}(\mathbf{x}_i, \mathbf{x}_j)) \quad \forall j \le i$$

**Step 3: weighted sum.**

$$\mathbf{a}_i = \sum_{j \le i} \alpha_{ij}\, \mathbf{x}_j$$

**Worked example.** Three tokens with 2-dimensional embeddings: $\mathbf{x}_1 = (1, 0)$, $\mathbf{x}_2 = (0, 1)$, $\mathbf{x}_3 = (1, 1)$. We compute $\mathbf{a}_3$.

Scores against $\mathbf{x}_3$:

- $\mathbf{x}_3 \cdot \mathbf{x}_1 = 1 \times 1 + 1 \times 0 = 1$
- $\mathbf{x}_3 \cdot \mathbf{x}_2 = 1 \times 0 + 1 \times 1 = 1$
- $\mathbf{x}_3 \cdot \mathbf{x}_3 = 1 \times 1 + 1 \times 1 = 2$

Softmax: $e^{1} \approx 2.718$, $e^{1} \approx 2.718$ and $e^{2} \approx 7.389$, with sum $2.718 + 2.718 + 7.389 = 12.825$. So

- $\alpha_{31} = 2.718 / 12.825 \approx 0.212$
- $\alpha_{32} = 2.718 / 12.825 \approx 0.212$
- $\alpha_{33} = 7.389 / 12.825 \approx 0.576$

Check: $0.212 + 0.212 + 0.576 = 1$.

Weighted sum, one coordinate at a time:

- first coordinate: $0.212 \times 1 + 0.576 \times 1 = 0.788$
- second coordinate: $0.212 \times 1 + 0.576 \times 1 = 0.788$

So $\mathbf{a}_3 = (0.788, 0.788)$. Token 3 gets the largest weight because it is most similar to itself, and the output mixes in the other two tokens.

**Attention is left to right:** the sums run only over $j \le i$, so a token never uses information from the tokens after it.

**Limitation:** each vector plays three roles: it is compared as the current token, compared as a previous token, and summed. A real attention head gives each role its own learned projection, with the matrices $W^Q$, $W^K$ and $W^V$: queries, keys and values.

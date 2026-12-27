id: v3-amani-CONCEPT-NB-12
answer_sha256: cafeffd88f624c00cde06587a8ed71a65688bb94b087fb5a423e27efdc87622c
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch04 p33
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Unsupported typical values and dev-set claim; added a worked comparison of alpha = 1 and alpha = 0.5.

# Question and answer: shown/v3-amani-CONCEPT-NB-12.txt

=== corrected_answer ===
**The general formula** from the learning algorithm:

$$\hat{P}(w_k \mid c_j) = \frac{n_k + \alpha}{n + \alpha |V|}$$

where $n_k$ is the number of occurrences of $w_k$ in the mega-document $Text_j$ of class $c_j$, n is the number of tokens in $Text_j$, and $\alpha > 0$.

- **Add-one (Laplace) smoothing** is the special case $\alpha = 1$.
- **Add-$\alpha$ smoothing** allows any $\alpha > 0$, for example 0.5.

In both cases every word gets a non-zero probability, and the probabilities still sum to 1, because the denominator adds $\alpha$ once for each of the |V| words.

**Worked example.** A class whose mega-document has n = 4 tokens, *great fun great plot*, with vocabulary V = {great, fun, plot, boring}, so |V| = 4. Compare *great* (seen twice) and *boring* (never seen).

Without smoothing: great $= 2/4 = 0.5$, boring $= 0/4 = 0$.

With $\alpha = 1$, the denominator is $4 + 1 \times 4 = 8$:

- great: $(2 + 1) / 8 = 0.375$
- boring: $(0 + 1) / 8 = 0.125$

With $\alpha = 0.5$, the denominator is $4 + 0.5 \times 4 = 6$:

- great: $(2 + 0.5) / 6 \approx 0.417$
- boring: $(0 + 0.5) / 6 \approx 0.083$

Check for $\alpha = 0.5$: fun and plot each get $(1 + 0.5) / 6 = 0.25$, and $2.5 + 1.5 + 1.5 + 0.5 = 6$, so the four probabilities sum to $6 / 6 = 1$.

**What the example shows.** The smaller $\alpha$ keeps the estimates closer to the observed frequencies: great is 0.417 instead of 0.375, nearer to its unsmoothed 0.5. It also gives less probability to the unseen word: boring gets 0.083 instead of 0.125. A larger $\alpha$ flattens the distribution more.

**How to choose $\alpha$.** In this setting $\alpha$ is a **hyperparameter**: it is not computed from the counts, it has to be fine-tuned.

**Summary:** add-one is add-$\alpha$ with $\alpha = 1$; the value of $\alpha$ decides how strongly the counts are flattened.

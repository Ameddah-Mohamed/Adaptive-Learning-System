id: v3-amani-CONCEPT-CFG-32
answer_sha256: 1b18b7224e5629169d6f8f82bfdde534b797d26ed97bd83f6f86e4178e39b5c5
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch13 p56,57
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Empty-label and treebank-training claims are not on the slides; replaced by a step-by-step reading of the formula.

# Question and answer: shown/v3-amani-CONCEPT-CFG-32.txt

=== corrected_answer ===
**Input.** The span vector $\mathbf{v}(i,j)$, built from the fencepost representations of the span's two ends.

**The classifier.** It is an MLP span classifier with:

- two fully connected layers, with weights $W_1$ and $W_2$;
- layer normalisation and one ReLU activation between them;
- an output dimension equal to the number of possible non-terminal labels.

**The formula:**

$$s(i, j, \cdot) = W_2\, \text{ReLU}(\text{LayerNorm}(W_1\, \mathbf{v}(i,j)))$$

**Reading it from the inside out:**

1. $W_1\, \mathbf{v}(i,j)$: the first layer transforms the span vector.
2. LayerNorm normalises the result.
3. ReLU replaces the negative values by 0.
4. $W_2$ maps the result to one number per label.

**Output.** A vector of scores, one for each non-terminal: $s(i,j,\text{NP})$, $s(i,j,\text{VP})$, $s(i,j,\text{PP})$, and so on.

**Example.** For span (1, 3), *the flight*, we expect a high score for NP and low scores for labels such as VP or PP.

**What the scores are used for.** The score of a whole tree is the sum of the scores of its labelled spans, and a CKY-style algorithm finds the tree with the highest total.

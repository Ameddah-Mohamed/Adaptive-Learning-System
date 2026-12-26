id: v3-amani-CONCEPT-VEC-15
answer_sha256: 258ff65a30ea471e8cc26a6222de8b087aeb00c005bb56ead741b26057916099
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch06 p50,51
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Formula jumped straight to the result; every intermediate value now shown; the slide's .017 is a truncated 0.0178.

# Question and answer: shown/v3-amani-CONCEPT-VEC-15.txt

=== corrected_answer ===
**Range of the cosine:**

- **+1:** the vectors point in the same direction.
- **0:** the vectors are orthogonal.
- **−1:** the vectors point in opposite directions.

Raw frequency counts are never negative, so for the vectors of a term-term count matrix the cosine ranges from **0 to 1**.

**The example from the slides**, with the context words *pie*, *data* and *computer*:

| | pie | data | computer |
|---|---|---|---|
| cherry | 442 | 8 | 2 |
| digital | 5 | 1683 | 1670 |
| information | 5 | 3982 | 3325 |

The formula: $\cos(\mathbf{v}, \mathbf{w}) = \frac{\mathbf{v} \cdot \mathbf{w}}{|\mathbf{v}|\,|\mathbf{w}|}$, the dot product divided by the product of the two lengths.

**Length of *information*** (needed twice):

- squares: $5^2 = 25$, $3982^2 = 15{,}856{,}324$, $3325^2 = 11{,}055{,}625$
- sum: $25 + 15{,}856{,}324 + 11{,}055{,}625 = 26{,}911{,}974$
- length: $\sqrt{26{,}911{,}974} \approx 5187.68$

**cos(cherry, information)**

1. Dot product: $442 \times 5 = 2210$, $8 \times 3982 = 31{,}856$, $2 \times 3325 = 6650$. Sum: $2210 + 31{,}856 + 6650 = 40{,}716$.
2. Length of *cherry*: $442^2 = 195{,}364$, $8^2 = 64$, $2^2 = 4$. Sum: $195{,}364 + 64 + 4 = 195{,}432$. Length: $\sqrt{195{,}432} \approx 442.08$.
3. Product of the lengths: $442.08 \times 5187.68 \approx 2{,}293{,}350$.
4. Cosine: $40{,}716 / 2{,}293{,}350 \approx 0.0178$.

The slide shows .017 because it cuts off the digits; rounded to three decimals, the value is 0.018.

**cos(digital, information)**

1. Dot product: $5 \times 5 = 25$, $1683 \times 3982 = 6{,}701{,}706$, $1670 \times 3325 = 5{,}552{,}750$. Sum: $25 + 6{,}701{,}706 + 5{,}552{,}750 = 12{,}254{,}481$.
2. Length of *digital*: $5^2 = 25$, $1683^2 = 2{,}832{,}489$, $1670^2 = 2{,}788{,}900$. Sum: $25 + 2{,}832{,}489 + 2{,}788{,}900 = 5{,}621{,}414$. Length: $\sqrt{5{,}621{,}414} \approx 2370.95$.
3. Product of the lengths: $2370.95 \times 5187.68 \approx 12{,}299{,}730$.
4. Cosine: $12{,}254{,}481 / 12{,}299{,}730 \approx 0.996$.

**Check and interpretation.** Both values lie between 0 and 1, as expected for count vectors. *Digital* and *information* point in almost the same direction (0.996), while *cherry* is nearly orthogonal to *information* (about 0.018). Note that *information*'s vector is more than twice as long as *digital*'s (5187.68 against 2370.95), yet the cosine is close to 1: the cosine compares directions and ignores lengths.

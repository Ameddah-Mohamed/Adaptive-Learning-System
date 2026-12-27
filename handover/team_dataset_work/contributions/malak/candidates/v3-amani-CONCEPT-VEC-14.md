id: v3-amani-CONCEPT-VEC-14
answer_sha256: 6f84af74e6654a06292268526be1fe0a7df571c0e03df68d2e27f87363fcd9e9
reviewer: malak
date: 2026-12-27
decision: fix
checked_pages: ch06 p47,48,49
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Scaling, not one coordinate, raises the dot product; nonzero norms required; worked scaling example shows the cosine unchanged.

# Question and answer: shown/v3-amani-CONCEPT-VEC-14.txt

=== corrected_answer ===
**Dot product:**

$$\mathbf{v} \cdot \mathbf{w} = \sum_{i=1}^{N} v_i w_i$$

It is high when the two vectors have large values in the same dimensions, so it is a natural similarity measure.

**The problem: it grows with the length of the vectors.** If a vector is scaled by a positive factor, all its dot products are scaled by the same factor. With count vectors, where every value is 0 or more, a word that occurs more often has larger counts, a longer vector and therefore larger dot products. The length is

$$|\mathbf{v}| = \sqrt{\sum_{i=1}^{N} v_i^2}$$

Frequent words such as *of*, *the* or *you* co-occur many times with many words, so they have long vectors, and the raw dot product makes them look similar to everything.

Note that it is scaling the whole vector that matters. Increasing a single coordinate does not always raise the dot product: it leaves it unchanged if the other vector has 0 in that dimension, and lowers it if the other vector is negative there.

**Cosine:** divide the dot product by both lengths, which requires two nonzero vectors:

$$\cos(\mathbf{v}, \mathbf{w}) = \frac{\mathbf{v} \cdot \mathbf{w}}{|\mathbf{v}|\,|\mathbf{w}|}$$

This follows from $\mathbf{a} \cdot \mathbf{b} = |\mathbf{a}|\,|\mathbf{b}| \cos\theta$: the cosine measures the angle between the vectors and ignores their lengths.

**Worked example.** v = (1, 2) and w = (2, 1); then triple w to 3w = (6, 3).

- dot products: $1 \times 2 + 2 \times 1 = 4$, and $1 \times 6 + 2 \times 3 = 12$, three times larger
- lengths: $|\mathbf{v}| = \sqrt{1 + 4} = \sqrt{5}$, $|\mathbf{w}| = \sqrt{4 + 1} = \sqrt{5}$, $|3\mathbf{w}| = \sqrt{36 + 9} = \sqrt{45} = 3\sqrt{5}$
- cosines: $4 / (\sqrt{5} \times \sqrt{5}) = 4 / 5 = 0.8$, and $12 / (\sqrt{5} \times 3\sqrt{5}) = 12 / 15 = 0.8$

Check: tripling w tripled the dot product but left the cosine at 0.8. So the cosine compares the direction of the context distributions, not how frequent the words are.

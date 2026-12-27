id: v3-amani-CONCEPT-TRF-02
answer_sha256: 8dbc313e8b5deefdba82c59ce9f75f8d42a69e25e7494bc6edb5a30c06fcf187
reviewer: malak
date: 2026-12-27
decision: fix
checked_pages: ch09 p10,11,12,13,15, ch11 p5
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: The deciding adjective comes after it, so only a bidirectional encoder separates the two vectors of it; coordinated with E13.

# Question and answer: shown/v3-amani-CONCEPT-TRF-02.txt

=== corrected_answer ===
**Static embeddings** give each word type one fixed vector, whatever its context.

Compare:

1. *The chicken didn't cross the road because **it** was too tired.*
2. *The chicken didn't cross the road because **it** was too wide.*

A static vector for *it* can at best encode "a pronoun used for animals and inanimate things". But in sentence 1, *it* means **the chicken**; in sentence 2, **the road**. Its meaning depends on context, and one fixed vector can't show that.

**Contextual embeddings** give each occurrence of a word its own vector, expressing its meaning given the surrounding words. Ideally the vector of *it* is close to *chicken* in sentence 1 and close to *road* in sentence 2.

**Which context is needed here?** The deciding words are the adjectives *tired* and *wide*, and they come **after** *it*. The two sentences are identical up to *it*, so:

- a left-to-right (causal) transformer builds the vector of *it* from *it* and the words before it, so it computes the **same** vector for *it* in both sentences; the difference only appears from *tired* or *wide* onwards;
- a **bidirectional encoder** such as BERT uses the words on both sides, so *tired* and *wide* can make the two vectors of *it* different.

| | Static (word2vec, GloVe) | Contextual (transformer) |
|---|---|---|
| Vectors per word type | 1 | one per occurrence |
| How computed | lookup table | attention over the context |
| Vector of *it* in sentences 1 and 2 | same | different with a bidirectional encoder; same with a causal model, whose context stops at *it* |

**How to compute them:** with **attention**. At each layer, a token's representation is updated by integrating information from the relevant tokens around it.

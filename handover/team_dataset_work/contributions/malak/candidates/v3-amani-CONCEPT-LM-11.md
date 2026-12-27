id: v3-amani-CONCEPT-LM-11
answer_sha256: 2645ba697e158bcee6fca214b4cf8ee9da9ea82ce63d8238111467713d136006
reviewer: malak
date: 2026-12-27
decision: fix
checked_pages: ch03 p42,43,44,45,46,47, ch10 p21,22,23,24,25,26
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Temperature reshapes and does not truncate, unlike top-k and top-p; worked cumulative-line example added.

# Question and answer: shown/v3-amani-CONCEPT-LM-11.txt

=== corrected_answer ===
**Sampling** means generating words according to the probabilities the model assigns: likely sentences come out often and unlikely ones rarely. It is a good way to *see* what knowledge a model has captured.

**Sampling one word (unigram):**

1. Lay out all the words on the interval [0, 1], each covering a segment as long as its probability: a cumulative probability line.
2. Draw a random number between 0 and 1.
3. Output the word whose segment contains it.
4. Repeat until the sentence-end token `</s>` is drawn.

**Worked example.** Suppose the model gives *the* 0.5, *cat* 0.3 and `</s>` 0.2. The segments are:

- *the*: from 0 to 0.5
- *cat*: from 0.5 to $0.5 + 0.3 = 0.8$
- `</s>`: from 0.8 to $0.8 + 0.2 = 1$

A random number of 0.62 falls between 0.5 and 0.8, so the word is *cat*. Over many draws, *cat* comes out about 30% of the time, because its segment covers 0.3 of the line.

**Sampling with a bigram model (the Shannon visualization method):**

1. Choose a bigram (`<s>`, w) according to P(w | `<s>`).
2. Choose the next bigram (w, x) according to P(x | w).
3. Continue until `</s>` is chosen, then string the words together.

Example chain: `<s> I` → `I want` → `want to` → `to eat` → `eat Chinese` → `Chinese food` → `food </s>` gives *I want to eat Chinese food*.

**What samples reveal:** unigram samples are word salad. Bigram and trigram samples become increasingly fluent locally, but not globally coherent.

**Refined methods for neural LMs** (chapter 10) work in two different ways:

- **Top-k and top-p sampling truncate** the distribution: they keep only the most probable words and sample among them, so the very unlikely tail is never chosen.
- **Temperature sampling reshapes** it instead: the logits are divided by a temperature τ before the softmax. With τ < 1, likely words gain probability and rare words lose some, but every word that had a nonzero probability keeps a nonzero probability. Temperature alone cuts nothing off.

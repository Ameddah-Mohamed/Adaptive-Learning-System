id: v3-amani-CONCEPT-CFG-31
answer_sha256: 2b0720a6e7e0967a51e7780fcf0c61b907191c44d68d782555d6864bd7d3f586
reviewer: malak
date: 2026-12-26
decision: fix
checked_pages: ch13 p53,54,55,56
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Arrow directions reversed compared with p55; tooling remark removed; formula now applied to span (1,3).

# Question and answer: shown/v3-amani-CONCEPT-CFG-31.txt

=== corrected_answer ===
**Goal.** The parser gives a score $s(i, j, l)$ to the span from fencepost $i$ to fencepost $j$ with label $l$. For example, *the flight* is span (1, 3), and we want its score as an NP. The first job is to build a vector for the span.

**Step 1: encode the words.**

- Embed the tokens with a pretrained language model such as BERT.
- BERT works on subwords, so its outputs are converted to word representations. The standard way uses the first subword of each word.
- Pass these through post-processing layers, for example 8 Transformer layers. This gives one output $\mathbf{y}_t$ per word.

**Step 2: from words to fenceposts.** Spans start and end at fenceposts, the positions between words. An endpoint to the right of a word carries different information from an endpoint to its left, so each $\mathbf{y}_t$ is split into two halves:

- a leftward-pointing value $\overleftarrow{\mathbf{y}_t}$, for spans **ending** at this fencepost;
- a rightward-pointing value $\overrightarrow{\mathbf{y}_t}$, for spans **beginning** at this fencepost.

**Step 3: the span vector.** The traditional way to represent span (i, j) is the difference between the embeddings at its end and at its start. Here, the differences of both halves are concatenated:

$$\mathbf{v}(i,j) = [\overrightarrow{\mathbf{y}_j} - \overrightarrow{\mathbf{y}_i};\ \overleftarrow{\mathbf{y}_{j+1}} - \overleftarrow{\mathbf{y}_{i+1}}]$$

**For *the flight*:** i = 1 and j = 3, so

$$\mathbf{v}(1,3) = [\overrightarrow{\mathbf{y}_3} - \overrightarrow{\mathbf{y}_1};\ \overleftarrow{\mathbf{y}_4} - \overleftarrow{\mathbf{y}_2}]$$

**Next step:** this vector goes to an MLP span classifier, which outputs one score per label, including $s(1, 3, \text{NP})$.

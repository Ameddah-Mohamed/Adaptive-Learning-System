# Mohammed: mathematical reasoning, chapters 2 to 6 and 12

**Your responsibility:** worked solutions that a student can follow line by line, for text processing, language models, Naive Bayes, logistic regression, word vectors and information retrieval.

| | rows | time per row | total |
|---|---|---|---|
| Corrections of V3.1 solutions | 61 | 12 min | 12.2 h |
| New exercises (one is a derivation) | 23 | 20 min | 7.7 h |
| New concept explanations | 17 | 15 min | 4.3 h |
| Reviews of Amani and Yacine | 119 | varies | 11.1 h |
| Follow-up readings | 113 | 4 to 5 min | 8.9 h |
| **Together** | | | **44.1 h** |

Keep your 105 reviews of Amani. Add **YAC-E44 through E57** and 33 follow-up program readings in 11 intact families. Spread the extra work over several sessions after the rows arrive. See [team instructions](TEAM_UPDATE.md).

The times are planning values. The pilot will correct them. Your reviewer is **Amani**. Your worklist is `assignments/mohammed.csv`.

<!-- table pilot mohammed -->
**Your five pilot slots:** MOH-C01, MOH-C02, MOH-E01, MOH-E02 and MOH-E24. Check assignments/release.json for open waves.
<!-- end -->

## Part 1: correct 61 existing solutions

In V3.1, many solutions of these chapters jump: they press several operations into one step, or give a result straight after the formula. You repair one or two rows of each exercise family. The dataset lead then uses your layout for the remaining rows of the family, and Yacine or Amani reads every one of them: your 61 corrections stand for 189 rows. An error in your row would be repeated, so these rows need special care.

**What to do for each slot.** `pack.py start` writes the question and the old answer to `shown/`. Keep the question. Solve it yourself. Rewrite the answer so that every value can be checked. Where a family has two slots, use a clearly different layout in the second one, for example a table instead of lines, so that the models do not learn one fixed pattern.

If your result differs from V3.1, recompute, then add `wrong_answer` to `original.defects` and tell the dataset lead.

<!-- table corrections mohammed -->
| slots | ch. | topic | problem in V3.1 |
|---|---|---|---|
| MOH-C01, C02 * | 2 | Minimum Edit Distance (Levenshtein) | no computation shown; table missing |
| MOH-C03 | 2 | Byte-Pair Encoding | steps too large |
| MOH-C04 | 2 | Minimum Edit Distance | steps too large; table missing |
| MOH-C05 | 3 | Language Modeling & Perplexity | no computation shown |
| MOH-C06, C07 | 3 | Linear Interpolation Smoothing | steps too large |
| MOH-C08 † | 3 | N-gram Interpolation | numbers never put into the formula; no computation shown |
| MOH-C09, C10 | 3 | Laplace Add-1 Smoothing on Trigram | steps too large |
| MOH-C11 | 3 | Perplexity | numbers never put into the formula |
| MOH-C12, C13 | 3 | Perplexity | no computation shown |
| MOH-C14 † | 4 | Naive Bayes Decision | steps too large |
| MOH-C15, C16 | 4 | Precision, Recall and F1-Score | numbers never put into the formula |
| MOH-C17 † | 4 | Macro-Averaged Precision | steps too large |
| MOH-C18, C19 | 4 | Naive Bayes | steps too large |
| MOH-C20, C21 | 4 | Naive Bayes | steps too large |
| MOH-C22, C23 | 4 | Naive Bayes as a Language Model; Language ID | steps too large |
| MOH-C24 | 4 | Naive Bayes as a Language Model; Language ID | steps too large |
| MOH-C25, C26 | 4 | Precision, Recall and F1 | steps too large |
| MOH-C27, C28 | 4 | Precision, Recall and F1 | numbers never put into the formula |
| MOH-C29 | 4 | Precision, Recall and F1 | numbers never put into the formula |
| MOH-C30, C31 | 4 | Precision, Recall and F1 (further structures) | steps too large |
| MOH-C32, C33 | 4 | Precision, Recall and F1 (further structures) | steps too large |
| MOH-C34, C35 | 5 | Logistic Regression & Binary Cross-Entropy | steps too large; numbers never put into the formula |
| MOH-C36, C37 | 5 | Cross-Entropy Loss | no computation shown |
| MOH-C38 | 5 | Logistic Regression | steps too large; numbers never put into the formula |
| MOH-C39 † | 6 | Vector Semantics & Word Vectors | numbers never put into the formula; no computation shown |
| MOH-C40, C41 | 6 | Positive Pointwise Mutual Information (PPMI) | steps too large |
| MOH-C42, C43 | 6 | Word2Vec Skip-Gram Negative Sampling Objective | no computation shown |
| MOH-C44, C45 | 6 | Cosine Similarity | steps too large |
| MOH-C46 | 6 | Pointwise Mutual Information | no computation shown |
| MOH-C47, C48 | 6 | Skip-gram with Negative Sampling | numbers never put into the formula; no computation shown |
| MOH-C49, C50 | 6 | Skip-gram with Negative Sampling | no computation shown; numbers never put into the formula |
| MOH-C51, C52 | 6 | Skip-gram with Negative Sampling (further structures) | no computation shown |
| MOH-C53, C54 | 6 | TF-IDF Variants and Cosine | numbers never put into the formula; no computation shown |
| MOH-C55, C56 | 6 | TF-IDF (further structures) | steps too large |
| MOH-C57, C58 | 12 | BM25 Document Scoring Calculation | steps too large |
| MOH-C59 | 12 | Average Precision | steps too large |
| MOH-C60, C61 | 12 | BM25 | steps too large |

\* belongs to the pilot. † comes from a past exam or quiz and stays closed until the dataset lead opens it. The worklist names the exact V3.1 row for each slot.
<!-- end -->

## Part 2: write 23 new exercises

These exercises connect several steps, as in an exam: from raw data to a decision. For 15 of the 22 objectives with a multi-step exercise in this list, V3.1 has none of this kind. Choose your own numbers and texts, small enough for paper.

The first two are in the pilot. The other 21 are closed until the dataset lead opens wave 3.

<!-- table math mohammed -->
| slot | obj. | level | exercise |
|---|---|---|---|
| MOH-E01 * | 2.6 | intermediate | Learn three BPE merges from a five-word corpus with counts. Recount the pairs after every merge. |
| MOH-E02 * | 2.8 | advanced | Fill the complete edit-distance table for two words (insert 1, delete 1, substitute 2), then trace back one alignment. |
| MOH-E03 | 3.1 | beginner | Write the factors of one sentence probability under a unigram, a bigram and a trigram model, and say what each model forgets. |
| MOH-E04 | 3.2 | intermediate | Start from four short sentences with <s> and </s>: count, estimate the bigram probabilities, then score a fifth sentence. |
| MOH-E05 | 3.4 | intermediate | Two models give probabilities for the words of the same sentence. Compute both perplexities and say which model is better and why. |
| MOH-E06 | 3.5 | beginner | Turn a small next-word distribution into cumulative intervals and generate three words from three given random numbers. |
| MOH-E07 | 3.7 | advanced | From raw bigram counts, compute the add-one probability, the reconstituted count and the discount of one bigram. |
| MOH-E08 | 3.8 | advanced | Three settings of the interpolation weights are proposed. Choose one by the log-likelihood of a short held-out text. |
| MOH-E09 | 4.2 | intermediate | Classify one document twice: with products of probabilities and with sums of logs. Show that the decision is the same. |
| MOH-E10 | 4.3 | intermediate | Start from six labelled texts: build the vocabulary, the class counts, the priors and the full add-one likelihood table. |
| MOH-E11 | 4.4 | beginner | Work the sentiment example from raw reviews to the decision. One test word is not in the vocabulary. |
| MOH-E12 | 4.7 | beginner | Start from a list of true labels and a list of predictions (three classes): build the confusion matrix, then precision and recall per class. |
| MOH-E13 | 5.2 | beginner | Extract three features from a short review, compute z = w.x + b, then the sigmoid, then the decision. |
| MOH-E14 | 5.3 | intermediate | Compute the cross-entropy loss of three examples and their mean. Say which example costs most and why. |
| MOH-E15 | 5.4 | advanced | One SGD step for logistic regression with two features: prediction, loss, gradient, update, and the loss after the update. |
| MOH-E16 | 5.5 | advanced | Derive the gradient of the cross-entropy loss with an L2 penalty and explain what the extra term does to the weights. *(derivation)* |
| MOH-E17 | 5.6 | intermediate | Three-class logistic regression: scores, exponentials, their sum, the three probabilities, the loss of the true class. |
| MOH-E18 | 6.3 | beginner | Build the term-document matrix and the word-word matrix (window of one word) of two short texts. |
| MOH-E19 | 6.4 | intermediate | Rank three words by similarity to a fourth, with the dot product and with the cosine. Explain why the order changes. |
| MOH-E20 | 6.5 | intermediate | Start from three short texts: count, document frequencies, idf, then the full tf-idf table. |
| MOH-E21 | 6.6 | advanced | SGNS loss of one training pair, starting from the vectors: dot products, sigmoids, logs, sum. |
| MOH-E22 | 12.5 | intermediate | Relevance of six ranked documents is given: precision and recall at every rank, then interpolated precision at three recall levels. |
| MOH-E23 | 12.6 | intermediate | Rank three passages with a dense retriever (dot products), then re-order the best two with given re-ranker scores. |

\* belongs to the pilot.
<!-- end -->

## Part 3: write 17 concept explanations

Six objectives have too few explanations. Each form has another reader: *beginner* (intuition and a small example), *comparison* (with the closest other idea of the course), *advanced* (limits, consequences, precise terms), *claim to judge* (a student's claim that is partly right), *multiple choice* (the wrong options are typical errors).

<!-- table concept mohammed -->
| slots | obj. | topic | forms, in the order of the slots |
|---|---|---|---|
| MOH-E24 to E26 * | 3.3 | Practical issues: log space, toolkits, Google N-grams | beginner, comparison, advanced |
| MOH-E27, E28 | 3.5 | Sampling sentences from an LM (Shannon method); genre sensitivity | beginner, comparison |
| MOH-E29, E30 | 3.6 | Overfitting and zeros; unknown words, OOV, `<UNK>` | beginner, comparison |
| MOH-E31 to E33 | 4.4 | Worked sentiment example with add-1 smoothing | beginner, comparison, advanced |
| MOH-E34 to E38 | 6.3 | Term-document and word-word (co-occurrence) matrices | beginner, comparison, advanced, claim to judge, multiple choice |
| MOH-E39, E40 | 6.4 | Dot product and cosine similarity | beginner, comparison |

\* holds pilot slots.
<!-- end -->

## Part 4: read 113 follow-up rows

The dataset lead rewrites these rows once Amani’s and Yacine’s model corrections are accepted. The rules are in chapter 8, *Follow-up readings*.

<!-- table readings mohammed -->
| ch. | families (rows) | models to follow | rows |
|---|---|---|---|
| 2 | programs: counter (3); regex findall (3); split tokenise (3) | YAC-C02, C04, C06 | 9 |
| 3 | programs: padded bigrams (3) | YAC-C10 | 3 |
| 4 | programs: nb train (3) | YAC-C15 | 3 |
| 6 | programs: tfidf idf (3) | YAC-C18 | 3 |
| 7 | programs: broadcast (3); linear params (3) | YAC-C24, C26 | 6 |
| 8 | programs: lstm shapes (3) | YAC-C28 | 3 |
| 11 | programs: wordpiece (3) | YAC-C42 | 3 |
| 14 | programs: stack parse (3) | YAC-C45 | 3 |
| 5 | Temperature-Scaled Softmax Probability (2) | AMA-C01, C02 | 2 |
| 7 | Perceptrons and the XOR Problem (12); Softmax (1) | AMA-C03, C04, C05, C06, C07 | 13 |
| 8 | LSTM Cell Parameter Counting (3); RNN and LSTM Parameters (7); RNNs for Sequence Labeling and Classification (8); Recurrent Neural Networks (2); Stacked and Bidirectional RNNs (7) | AMA-C08, C09, C10, C11, C12, C13, C14, C15, C16 | 27 |
| 9 | Sinusoidal Positional Encoding (3); Scaled Dot-Product Attention (2); Transformer Block Parameters (2); Positional Encoding (7) | AMA-C17, C18, C20, C21, C22, C23, C24 | 14 |
| 10 | Decoding Strategies (3); Temperature and Truncation (7); Temperature Sampling (1) | AMA-C25, C26, C27, C28, C29, C30, C31 | 11 |
| 13 | Parser Evaluation (PARSEVAL) (10) | AMA-C32, C33, C34, C35 | 10 |
| 15 | Distributed Deep Learning & Ring-AllReduce (3) | AMA-C36, C37 | 3 |
<!-- end -->

## Examples

**Not acceptable.** Three fractions and two products in one step:

```text
$P = \frac{3}{12} \times \frac{2}{8} \times \frac{4}{16} \approx 0.0156$
```

**Acceptable.** Each value is written down, then used:

```text
The three factors are $\frac{3}{12} = 0.25$, $\frac{2}{8} = 0.25$ and $\frac{4}{16} = 0.25$.

$0.25 \times 0.25 = 0.0625$

$0.0625 \times 0.25 \approx 0.0156$

**Result:** $P \approx 0.0156$
```

**Not acceptable** as an explanation: "The formula is applied to the values, which gives the result." It would fit any exercise. **Acceptable:** "The second factor is small because *cat* follows *the* in only 2 of 8 cases."

## Finished means

- [ ] all 101 slots (as far as they were opened) are written and `author_checked`, and `validate.py --member mohammed` reports 0 errors
- [ ] you recomputed every value; every remaining warning is explained in `verification.notes`
- [ ] Amani has accepted at least 95 of the 101 rows, and the others are repaired or reported to the dataset lead
- [ ] you have reviewed all 105 rows of Amani and 14 of Yacine, each with your own independent answer, and signed all 113 follow-up rows

**Output files** in `contributions/mohammed/`: `corrections/corrections.jsonl` (61 rows), `extensions/extensions.jsonl` (40 rows), `reviews/` (119 sheets).

# Yacine: code, algorithms and grading

**Your responsibility:** everything that has to run or to be marked: tracing programs, implementing and repairing them, step-by-step algorithms, and grading of partly correct work.

| | rows | time per row | total |
|---|---|---|---|
| Corrections: trace before output | 27 | 10 min | 4.5 h |
| Corrections: reviews of correct code | 19 | 5 min | 1.6 h |
| New algorithm exercises | 7 | 20 min | 2.3 h |
| New implementations | 14 | 35 min | 8.2 h |
| New debugging tasks | 10 | 20 min | 3.3 h |
| New gradings with partial credit | 26 | 16 min | 6.9 h |
| Reviews of Malak's rows | 67 | 4 to 8 min | 6.2 h |
| Follow-up readings: solutions | 88 | 5 min | 7.3 h |
| **Together** | | | **40.4 h** |

The times are planning values. The pilot will correct them. Submit YAC-C01, C07, E01, E08 and E22 first. The lead reviews your corrections and E01–31, Amani E32–43, and Mohammed E44–57. Your 67 reviews of Malak’s original rows stay in place. See [team instructions](TEAM_UPDATE.md). Your worklist is `assignments/yacine.csv`.

<!-- table pilot yacine -->
**Your five pilot slots:** YAC-C01, YAC-C07, YAC-E01, YAC-E08 and YAC-E22. Check assignments/release.json for open waves.
<!-- end -->

You need PyTorch for 12 of the 27 trace corrections, 13 of the 19 code reviews and several new tasks. Google Colab on a CPU is enough. The tools do not install it.

## Part 1: correct 27 output questions

All 108 answers of this kind in V3.1 give the output first and the reason afterwards. A model that learns this has to guess the output before it has traced the program. Turn the order around: trace, line by line or turn by turn, then the exact output. Your 27 corrections cover 27 types of program and serve as models for all 108 rows; Mohammed and Amani read the other 81. In the draft, `@v31_program` stands for the program of the question; leave it as it is.

## Part 2: correct 19 reviews of correct code

A student asks whether a piece of code is right, and it is. All 19 answers in V3.1 open with the same sentence. Say **why** the code is right: name the line that matters, what it does to the shapes or counts, and which typical bug it avoids.

<!-- table corrections yacine -->
| slots | ch. | topic | problem in V3.1 |
|---|---|---|---|
| YAC-C01 * | 2 | output: bpe pairs | output before trace |
| YAC-C02 | 2 | output: counter | output before trace |
| YAC-C03 | 2 | output: edit first row | output before trace |
| YAC-C04 | 2 | output: regex findall | output before trace |
| YAC-C05 | 2 | output: regex sub | output before trace |
| YAC-C06 | 2 | output: split tokenise | output before trace |
| YAC-C07 * | 2 ‡ | review: Layer Normalisation | same sentence everywhere |
| YAC-C08 | 2 ‡ | review: Layer Normalisation | same sentence everywhere |
| YAC-C09 | 3 | output: bigram zip | output before trace |
| YAC-C10 | 3 | output: padded bigrams | output before trace |
| YAC-C11 | 3 | output: ppl | output before trace |
| YAC-C12 | 3 | review: Laplace Smoothing | same sentence everywhere |
| YAC-C13 | 3 ‡ | review: Naive Bayes | same sentence everywhere |
| YAC-C14 | 3 | review: Perplexity | same sentence everywhere |
| YAC-C15 | 4 | output: nb train | output before trace |
| YAC-C16 | 5 | output: sigmoid | output before trace |
| YAC-C17 | 5 | review: Softmax | same sentence everywhere |
| YAC-C18 | 6 | output: tfidf idf | output before trace |
| YAC-C19 | 6 | review: CBOW | same sentence everywhere |
| YAC-C20 | 6 | review: Cosine Similarity | same sentence everywhere |
| YAC-C21 | 6 | review: Skip-gram with Negative Sampling | same sentence everywhere |
| YAC-C22 | 6 ‡ | review: Neural Language Models | same sentence everywhere |
| YAC-C23 | 7 | output: argmax batch | output before trace |
| YAC-C24 | 7 | output: broadcast | output before trace |
| YAC-C25 | 7 | output: embedding shape | output before trace |
| YAC-C26 | 7 | output: linear params | output before trace |
| YAC-C27 | 7 | output: no grad | output before trace |
| YAC-C28 | 8 | output: lstm shapes | output before trace |
| YAC-C29 | 8 | review: Bidirectional RNNs | same sentence everywhere |
| YAC-C30 | 9 | output: attention shapes | output before trace |
| YAC-C31 | 9 | output: causal mask | output before trace |
| YAC-C32 | 9 | output: heads shape | output before trace |
| YAC-C33 | 9 | output: residual | output before trace |
| YAC-C34 | 9 | review: Causal Masking | same sentence everywhere |
| YAC-C35 | 9 | review: Causal Masking | same sentence everywhere |
| YAC-C36 | 9 | review: Multi-Head Attention | same sentence everywhere |
| YAC-C37 | 9 | review: Multi-Head Attention | same sentence everywhere |
| YAC-C38 | 9 ‡ | review: Masked Language Modelling | same sentence everywhere |
| YAC-C39 | 9 | review: Transformer Blocks | same sentence everywhere |
| YAC-C40 | 10 | output: cumsum topp | output before trace |
| YAC-C41 | 10 | output: ignore index | output before trace |
| YAC-C42 | 11 | output: wordpiece | output before trace |
| YAC-C43 | 12 | output: recall k | output before trace |
| YAC-C44 | 12 | review: Dense Retrieval | same sentence everywhere |
| YAC-C45 | 14 | output: stack parse | output before trace |
| YAC-C46 | 14 | review: Transition-Based Parsing | same sentence everywhere |

\* belongs to the pilot. ‡ V3.1 probably files this row under the wrong chapter. A correction is proposed, but not confirmed; keep the given one. The worklist names the exact V3.1 row for each slot.
<!-- end -->

## Part 3: write 7 algorithm exercises

The first one is in the pilot. The other 6 are closed until the dataset lead opens wave 3.

<!-- table math yacine -->
| slot | obj. | level | exercise |
|---|---|---|---|
| YAC-E01 * | 11.2 | beginner | Words become subwords, then [CLS] and [SEP] are added and the sequence is cut at the maximum length. Follow the counts. |
| YAC-E02 | 11.3 | intermediate | Masked language modelling on a sequence of 200 tokens: expected numbers of chosen, masked, replaced and kept tokens, and which ones enter the loss. |
| YAC-E03 | 13.6 | advanced | Fill a CKY table for a five-word sentence with a small grammar in Chomsky normal form. Show every split point that succeeds. |
| YAC-E04 | 13.8 | intermediate | Two parse trees in bracket form: list the labelled spans of both, then compute labelled precision and recall. |
| YAC-E05 | 14.3 | intermediate | Arc-standard parsing of a five-word sentence: stack, buffer, action and new arc at every step. |
| YAC-E06 | 14.4 | advanced | Derive the training pairs (configuration, action) that the oracle produces from one gold tree, with the reason for each action. |
| YAC-E07 | 15.1 | intermediate | Ring All-Reduce with three workers and vectors of three numbers: show what each worker holds after every step. |

\* belongs to the pilot.
<!-- end -->

## Part 4: write 14 implementations

V3.1 holds only 28 implementation tasks, and none for 13 of these 14 objectives. Give a clear signature in the question. The answer shows the code, explains the two or three lines that matter, and names one test. The program in `=== program ===` contains the code exactly as shown, plus the test.

<!-- table implement yacine -->
| slot | obj. | level | exercise |
|---|---|---|---|
| YAC-E08 * | 2.3 | beginner | A small ELIZA: an ordered list of regex rules with capture groups and pronoun swapping. |
| YAC-E09 | 2.5 | beginner | Greedy longest-match (MaxMatch) word segmentation, with single characters as the fallback. |
| YAC-E10 | 3.5 | beginner | Generate a sentence from a bigram model; random numbers are passed in, so that the output is fixed. |
| YAC-E11 | 3.8 | intermediate | Linear interpolation of unigram, bigram and trigram estimates, and a grid search for the weights on held-out text. |
| YAC-E12 | 7.6 | advanced | Forward and backward pass of a two-layer network in NumPy, checked against numerical gradients. |
| YAC-E13 | 8.1 | intermediate | RNN forward pass over a sequence, compared with torch.nn.RNN. |
| YAC-E14 | 8.2 | intermediate | One training step of an RNN language model with teacher forcing: shifted targets and cross-entropy. |
| YAC-E15 | 8.5 | advanced | An LSTM cell from its equations, compared with torch.nn.LSTMCell. |
| YAC-E16 | 9.4 | advanced | A pre-norm transformer block: residual stream, attention (may be given), feed-forward layer. Test shapes and residual path. |
| YAC-E17 | 9.7 | intermediate | A language-model head that shares its weights with the embedding layer. Test that both use one tensor. |
| YAC-E18 | 10.7 | intermediate | A LoRA wrapper around nn.Linear: frozen base weights, zero initial change, and a merge function. |
| YAC-E19 | 11.3 | intermediate | Create masked-language-model inputs and labels with the 80/10/10 rule and a fixed random generator. |
| YAC-E20 | 12.4 | beginner | Build an inverted index and answer AND queries by intersecting sorted postings lists. |
| YAC-E21 | 12.6 | intermediate | Dense retrieval: normalise, score with a matrix product, return the best k passages. |

\* belongs to the pilot.
<!-- end -->

## Part 5: write 10 debugging tasks

The student shows code with **one** realistic bug and says what goes wrong. The answer names the line, explains the cause, shows the corrected code, and says how the student could have noticed it.

<!-- table debug yacine -->
| slot | obj. | level | exercise |
|---|---|---|---|
| YAC-E22 * | 2.6 | intermediate | BPE segmentation applies the merges in the wrong order. |
| YAC-E23 | 2.8 | intermediate | The backtrace of the edit-distance table follows the wrong neighbour when costs tie or letters match. |
| YAC-E24 | 3.8 | beginner | The interpolation weights do not sum to one, so the probabilities do not either. |
| YAC-E25 | 4.7 | intermediate | A function that should return macro-averaged recall returns the micro average. |
| YAC-E26 | 5.5 | intermediate | The L2 penalty is also applied to the bias, or has the wrong sign in the update. |
| YAC-E27 | 6.3 | beginner | The co-occurrence window also counts the target word itself. |
| YAC-E28 | 8.6 | intermediate | The decoder starts from a zero state instead of the last encoder state. |
| YAC-E29 | 10.2 | intermediate | Top-p removes the word that crosses the threshold. |
| YAC-E30 | 11.4 | advanced | Mean pooling of BERT outputs includes the padding tokens. |
| YAC-E31 | 12.4 | beginner | The query is not normalised like the documents, so nothing is found. |

\* belongs to the pilot.
<!-- end -->

## Part 6: write 26 gradings

Only 16 of the 141 grading rows in V3.1 give between 35 % and 100 % of the points. Most say "everything" or "almost nothing", but real submissions lie in between. For each of 13 topics, write one exercise with a marking scheme of 3 to 5 criteria, and **two** different submissions: one that deserves 35 to 65 % of the points, one that deserves 65 to 95 %. Submissions show work, not only a final answer.

<!-- table grading yacine -->
| slots | obj. | topic | what the student hands in |
|---|---|---|---|
| YAC-E32, E33 | 2.6 | Byte-pair encoding: token learner and segmenter | a short Python function |
| YAC-E34, E35 | 3.7 | Smoothing: add-one/add-k, reconstituted counts | a calculation |
| YAC-E36, E37 | 4.3 | Training multinomial NB: priors, likelihoods, log space, Laplace smoothing, unknown/stop words | a calculation |
| YAC-E38, E39 | 5.4 | Gradient descent / SGD: gradient of LR, learning rate, worked update, mini-batches | a derivation |
| YAC-E40, E41 | 6.5 | TF-IDF (and PPMI summary); document vectors | a calculation |
| YAC-E42, E43 | 7.6 | Training: loss, computation graphs, chain rule, backpropagation | a derivation |
| YAC-E44, E45 | 8.5 | LSTM gates and cell state; vanishing gradients (GRU only in Lab 7, not slides) | a written explanation |
| YAC-E46, E47 | 9.2 | Attention head: Q, K, V projections, scaled dot product, softmax weights | a short PyTorch function |
| YAC-E48, E49 | 10.2 | Decoding: greedy, random sampling, top-k, top-p, temperature | a calculation |
| YAC-E50, E51 | 11.3 | Masked language modelling (80/10/10), NSP, training data | a written explanation |
| YAC-E52, E53 | 12.5 | IR evaluation: precision/recall, PR curve, interpolated precision, MAP | a calculation |
| YAC-E54, E55 | 13.6 | CKY algorithm: table filling, backpointers, complexity | a table |
| YAC-E56, E57 | 14.3 | Transition-based (arc-standard) parsing: stack, buffer, SHIFT/LEFTARC/RIGHTARC | a list of parser steps |

The first slot of each pair deserves 35 to 65 %, the second 65 to 95 %.
<!-- end -->

## Part 7: read 88 follow-up rows

The dataset lead rewrites these rows once Mohammed's model corrections are accepted. They use methods that you can also check with a short program. The rules are in chapter 8, *Follow-up readings*.

<!-- table readings yacine -->
| ch. | families (rows) | models to follow | rows |
|---|---|---|---|
| 2 | Edit Distance: Saturday to Sunday (6); Minimum Edit Distance (2) | MOH-C01, C02, C04 | 8 |
| 3 | Linear Interpolation Smoothing (3); Medical Diagnosis Sentiment Metrics (3); Lidstone Add-k (k=0.5) Smoothing (6); Perplexity (4) | MOH-C06, C07, C09, C10, C11, C12, C13, C15, C16 | 16 |
| 4 | Naive Bayes (14); Naive Bayes as a Language Model; Language ID (9); Precision, Recall and F1 (25) | MOH-C18, C19, C20, C21, C22, C23, C24, C25, C26, C27, C28, C29, C30, C31, C32, C33 | 48 |
| 6 | Pointwise Mutual Information (2); TF-IDF Variants and Cosine (4); TF-IDF (4) | MOH-C46, C53, C54, C55, C56 | 10 |
| 12 | BM25 Document Scoring Calculation (3); Average Precision (1); BM25 (2) | MOH-C57, C58, C59, C60, C61 | 6 |
<!-- end -->

## Examples

A student asks what this program prints:

```python
total = 0
for w in ["a", "bb", "cc"]:
    if len(w) == 2:
        total += 1
print(total)
```

**Not acceptable:** "It prints 2, because two words have length 2."

**Acceptable:**

```text
`total` starts at 0.
- `"a"` has length 1, so the condition is false and `total` stays 0.
- `"bb"` has length 2, so `total` becomes 1.
- `"cc"` has length 2, so `total` becomes 2.
After the loop the program prints `total` once.
```

The answer then ends with a `text` code block that holds only `2`. A comment on a criterion that earned 1 of 2 points:

**Not acceptable:** "Wrong calculation."

**Acceptable:** "The method is right, but line 2 divides by all 4 documents. The scheme asks for the 3 documents of the class. That costs 1 point; the later steps are consistent and lose nothing."

## Finished means

- [ ] all 103 slots (as far as they were opened) are written and `author_checked`, and `validate.py --member yacine --run-code` reports 0 errors
- [ ] every program was run (a note says where, if not here), and each buggy one fails for the reason you explain
- [ ] your assigned reviewers have accepted at least 98 of the 103 rows, and the others are repaired or reported to the dataset lead
- [ ] you solved and reviewed all 67 rows of Malak, and signed all 88 follow-up rows

**Output files** in `contributions/yacine/`: `corrections/corrections.jsonl` (46 rows), `extensions/extensions.jsonl` (57 rows), `reviews/` (67 sheets).

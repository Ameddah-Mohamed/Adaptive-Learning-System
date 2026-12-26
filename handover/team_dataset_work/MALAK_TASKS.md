# Malak: concepts, sources and conversations that continue

**Your responsibility:** clear explanations at the right level, answers that rest on course material, and dialogues in which the student keeps asking or changes the question. You also decide on concept rows that were written earlier and still wait for a human check.

| | rows | time per row | total |
|---|---|---|---|
| Decisions on waiting concept rows | 59 | 5 min | 4.9 h |
| New concept rows (8 of them from course material) | 41 | 15 min | 10.3 h |
| New tutoring dialogues | 26 | 25 min | 10.8 h |
| Reviews of Yacine's rows | 103 | 3 to 12 min | 10.1 h |
| Follow-up readings: output questions | 66 | 4 min | 4.4 h |
| **Together** | | | **40.5 h** |

The times are planning values. The pilot will correct them. Your reviewer is **Yacine**. Your worklist is `assignments/malak.csv`. You correct no V3.1 rows; the waiting rows take their place.

<!-- table pilot malak -->
**Your five pilot slots:** MAL-E01, MAL-E02, MAL-E03, MAL-E42 and MAL-E43. Wave 2 is also open for you from 26 December 2026.
<!-- end -->

## Wave 2

Write MAL-E04 through E41 and MAL-E44 through E67. Keep the assigned forms and levels. Include the [pilot edits](audit/malak_pilot.md) in your next package. Work from the markdown guides if your PDF still shows the pilot schedule.

- For E04 and E05, use a different problem from the pilot. Explain a limit or show where a partly correct claim breaks down.
- E03 covers one partial answer. Choose one of the seven remaining grounded slots for the other. Cite each supported statement, identify any suggested application as such and state exactly what the passages leave open.
- In E44 and E45, show the conditioning history or interpolation weights when relevant. For a numerical change in E51, recompute the dot product and affected norms before giving the new cosine. In E57 show the shapes and which positions are masked. In E67 trace the stack and buffer through the changed transition. Keep conceptual turns focused on the question.
- Run any snippets in conversation order and check the printed values yourself. The validator skips programs embedded in dialogues.
- You can prepare the 59 candidate decisions locally. Keep any repaired candidate text local until the lead confirms permission to publish it. Stage drafts and extensions separately from candidate sheets.

To review Yacine's programs you need to read Python and run it. Rows with PyTorch run in Google Colab.

## Part 1: decide on 59 waiting concept rows

An earlier round produced 304 concept rows for which no human check is recorded. The 59 in your list are those that would fill gaps. When wave 2 is open, `pack.py candidates` writes one sheet for each into `contributions/malak/candidates/`, and the row itself into `shown/`.

For each row, open the slide pages it names. Then decide:

- **accept**: every statement is right and supported
- **fix**: useful, but something is wrong or unclear. Write the full corrected answer under `=== corrected_answer ===`
- **reject**: not worth repairing. Say why

Do not accept a row to reach a number. If you reject many, new slots will be made for the gaps.

<!-- table candidates malak -->
| obj. | topic | rows |
|---|---|---|
| 2.2 | False positives/negatives (precision vs recall) when writing patterns | 3 |
| 2.3 | Capture groups, substitutions, lookahead; ELIZA | 2 |
| 3.5 | Sampling sentences from an LM (Shannon method); genre sensitivity | 2 |
| 4.3 | Training multinomial NB: priors, likelihoods, log space, Laplace smoothing, unknown/stop words | 4 |
| 4.8 | Harms in classification: representational harms, censorship, performance disparities | 2 |
| 6.4 | Dot product and cosine similarity | 2 |
| 7.5 | Feedforward neural LM: forward inference, why it beats n-grams | 3 |
| 8.2 | RNN language models: forward inference, teacher forcing, weight tying, generation | 3 |
| 9.1 | Static vs contextual embeddings; intuition of attention | 3 |
| 9.7 | Language modelling head, unembedding, weight tying, final model | 2 |
| 10.4 | Pretraining data: web corpora, The Pile, quality/safety filtering, scraping problems | 3 |
| 10.8 | Harms: hallucination, toxicity, bias, privacy, copyright, misinformation | 2 |
| 11.1 | Bidirectional encoders vs causal LMs; architecture | 3 |
| 12.2 | Ad-hoc IR: TF-IDF term weighting, document scoring, variants | 3 |
| 12.4 | Stop words and the inverted index | 1 |
| 12.7 | QA evaluation: MMLU, mean reciprocal rank | 2 |
| 13.3 | Treebanks and treebank grammars | 2 |
| 13.4 | Structural ambiguity (attachment, coordination); Catalan counts are NOT on the slides | 3 |
| 13.7 | Span-based neural constituency parsing | 4 |
| 14.1 | Dependency grammars, head-dependent relations, Universal Dependencies | 5 |
| 14.4 | Training oracle and feature-based / neural classifiers | 5 |
<!-- end -->

## Part 2: write 41 concept rows

Fifteen objectives have too few explanations. Each form has another reader: *beginner* (intuition and a small example), *comparison* (with the closest other idea of the course), *advanced* (limits, consequences, precise terms), *claim to judge* (a student's claim that is partly right), *multiple choice* (the wrong options are typical errors).

*From course material* (8 rows): write one or two short numbered passages **in your own words** from the slides, a student question, and an answer that cites the passages as `[1]`. In two of the eight, let the passages answer only part of the question, and let the answer say so.

<!-- table concept malak -->
| slots | obj. | topic | forms, in the order of the slots |
|---|---|---|---|
| MAL-E01 * | 1.2 | Kinds of linguistic knowledge (phonetics … pragmatics, discourse) | clear answer, one example |
| MAL-E02 to E05 * | 1.4 | Models and algorithms (state machines, rules, probabilistic models, search, ML) | beginner, from course material, advanced, claim to judge |
| MAL-E06 | 1.5 | Data growth and multilinguality (Arabic) as motivation | from course material |
| MAL-E07 to E09 | 2.3 | Capture groups, substitutions, lookahead; ELIZA | beginner, comparison, advanced |
| MAL-E10 | 4.8 | Harms in classification: representational harms, censorship, performance disparities | clear answer, one example |
| MAL-E11, E12 | 6.7 | Properties: window size, analogies (parallelogram), cultural bias, historical change | beginner, comparison |
| MAL-E13 to E15 | 9.1 | Static vs contextual embeddings; intuition of attention | beginner, from course material, advanced |
| MAL-E16 to E20 | 9.7 | Language modelling head, unembedding, weight tying, final model | beginner, comparison, advanced, claim to judge, multiple choice |
| MAL-E21 to E23 | 10.4 | Pretraining data: web corpora, The Pile, quality/safety filtering, scraping problems | beginner, from course material, advanced |
| MAL-E24, E25 | 10.8 | Harms: hallucination, toxicity, bias, privacy, copyright, misinformation | beginner, from course material |
| MAL-E26 to E28 | 11.1 | Bidirectional encoders vs causal LMs; architecture | beginner, from course material, advanced |
| MAL-E29 to E32 | 12.4 | Stop words and the inverted index | beginner, from course material, advanced, claim to judge |
| MAL-E33 | 13.4 | Structural ambiguity (attachment, coordination); Catalan counts are NOT on the slides | clear answer, one example |
| MAL-E34 to E37 | 13.7 | Span-based neural constituency parsing | beginner, from course material, advanced, claim to judge |
| MAL-E38 to E41 | 15.1 | Distributed training: ring All-Reduce, data parallelism (Horovod) | beginner, comparison, advanced, claim to judge |

\* holds pilot slots.
<!-- end -->

## Part 3: write 26 tutoring dialogues

V3.1 has no dialogue at all, although tutoring over several turns is a core task of the project. You write two for each chapter from 2 to 14:

- **follow-up** (13): the student asks two or three questions that build on each other, with words such as "that" or "the second one". Later answers use earlier ones.
- **changed question** (13): in the middle, the student changes a number, an assumption, or the level ("simpler, please"). Keep what still holds, and redo only what changes.

A dialogue has 2 to 4 student turns. A tutor answer is as long as the turn needs: sometimes one sentence, sometimes a paragraph with an example. Students write like students: short, sometimes incomplete.

<!-- table dialogue malak -->
| slot | obj. | topic | student | level |
|---|---|---|---|---|
| MAL-E42 * | 2.7 | Normalization: case folding, lemmatization, stemming (Porter), sentence segmentation | follow up | beginner |
| MAL-E43 * | 2.1 | Regular expressions: disjunction, negation, ranges, quantifiers, anchors, Python syntax | changed question | advanced |
| MAL-E44 | 3.1 | Chain rule, Markov assumption, unigram/bigram/N-gram models | follow up | intermediate |
| MAL-E45 | 3.8 | Backoff and interpolation; setting lambdas; EM | changed question | advanced |
| MAL-E46 | 4.2 | Naive Bayes: Bayes' rule, bag of words, independence assumption, generative view | follow up | beginner |
| MAL-E47 | 4.6 | NB as a language model; NB for spam and language ID | changed question | advanced |
| MAL-E48 | 5.1 | Generative vs discriminative classifiers; components of a probabilistic classifier | follow up | intermediate |
| MAL-E49 | 5.5 | Regularisation: overfitting, L2 (ridge), L1 (lasso) | changed question | advanced |
| MAL-E50 | 6.2 | Distributional hypothesis; words as vectors | follow up | beginner |
| MAL-E51 | 6.4 | Dot product and cosine similarity | changed question | advanced |
| MAL-E52 | 7.2 | XOR problem, perceptrons, need for hidden layers | follow up | intermediate |
| MAL-E53 | 7.1 | Neural unit: weighted sum, bias, activations (sigmoid, tanh, ReLU) | changed question | advanced |
| MAL-E54 | 8.6 | Encoder-decoder with RNNs; training; attention for seq2seq | follow up | beginner |
| MAL-E55 | 8.4 | Stacked and bidirectional RNNs | changed question | advanced |
| MAL-E56 | 9.1 | Static vs contextual embeddings; intuition of attention | follow up | intermediate |
| MAL-E57 | 9.5 | Parallel attention with matrices, causal masking, quadratic cost | changed question | advanced |
| MAL-E58 | 10.5 | Finetuning: continued pretraining, instruction tuning/alignment | follow up | beginner |
| MAL-E59 | 10.6 | Evaluation (perplexity), scaling laws, estimating parameter counts (KV cache: NOT on slides) | changed question | advanced |
| MAL-E60 | 11.1 | Bidirectional encoders vs causal LMs; architecture | follow up | intermediate |
| MAL-E61 | 11.4 | Fine-tuning encoders: [CLS] classification, pair classification, sequence labeling, contextual embeddings | changed question | advanced |
| MAL-E62 | 12.4 | Stop words and the inverted index | follow up | beginner |
| MAL-E63 | 12.1 | QA with LLMs: problems of prompting (hallucination, private/stale data); why RAG | changed question | advanced |
| MAL-E64 | 13.1 | Constituency and CFGs: rules, derivations, generativity, L0 grammar | follow up | intermediate |
| MAL-E65 | 13.4 | Structural ambiguity (attachment, coordination); Catalan counts are NOT on the slides | changed question | advanced |
| MAL-E66 | 14.1 | Dependency grammars, head-dependent relations, Universal Dependencies | follow up | beginner |
| MAL-E67 | 14.3 | Transition-based (arc-standard) parsing: stack, buffer, SHIFT/LEFTARC/RIGHTARC | changed question | advanced |

\* belongs to the pilot.
<!-- end -->

## Part 4: read 66 follow-up rows

The dataset lead rewrites these rows once Yacine's model traces are accepted. Seven of the 22 types need PyTorch. The rules are in chapter 8, *Follow-up readings*.

<!-- table readings malak -->
| ch. | families (rows) | models to follow | rows |
|---|---|---|---|
| 2 | programs: bpe pairs (3); counter (3); edit first row (3); regex findall (3); regex sub (3); split tokenise (3) | YAC-C01, C02, C03, C04, C05, C06 | 18 |
| 3 | programs: bigram zip (3); padded bigrams (3); ppl (3) | YAC-C09, C10, C11 | 9 |
| 4 | programs: nb train (3) | YAC-C15 | 3 |
| 5 | programs: sigmoid (3) | YAC-C16 | 3 |
| 6 | programs: tfidf idf (3) | YAC-C18 | 3 |
| 7 | programs: argmax batch (3); broadcast (3); embedding shape (3); linear params (3); no grad (3) | YAC-C23, C24, C25, C26, C27 | 15 |
| 8 | programs: lstm shapes (3) | YAC-C28 | 3 |
| 10 | programs: cumsum topp (3) | YAC-C40 | 3 |
| 11 | programs: wordpiece (3) | YAC-C42 | 3 |
| 12 | programs: recall k (3) | YAC-C43 | 3 |
| 14 | programs: stack parse (3) | YAC-C45 | 3 |
<!-- end -->

## Examples

A student claims: *"Stemming and lemmatisation are the same thing."*

**Not acceptable:** "This is partly true. They are related but different techniques."

**Acceptable:** "You are right that both bring several forms of a word together. They do it differently. A stemmer applies simple rules that cut or replace endings: *studies* may become *studi*, which is not a word. A lemmatiser looks for the dictionary form, using vocabulary and grammar: *studies* becomes *study*, and *are* becomes *be*. No rule about endings leads from *are* to *be*. And a lemma need not be shorter: *mice* becomes *mouse*."

A follow-up. After an explanation of stop words, the student asks: *"And why did you keep 'not'?"*

**Not acceptable:** "Stop words are frequent words such as *the* and *of*." The answer starts again and ignores the conversation.

**Acceptable:** "Because of what we want to find out. I dropped *the* and *of* since they appear in every review. *Not* is frequent too, but *not good* and *good* mean opposite things, so here it carries the opinion."

## Finished means

- [ ] all 67 slots (as far as they were opened) are written and `author_checked`, and `validate.py --member malak` reports 0 errors
- [ ] all 59 waiting rows have a decision; each fact was compared with the slides, and the page numbers are right
- [ ] Yacine has accepted at least 64 of the 67 rows, and the others are repaired or reported to the dataset lead
- [ ] you solved and reviewed all 103 rows of Yacine, and signed all 66 follow-up rows

**Output files** in `contributions/malak/`: `extensions/extensions.jsonl` (67 rows), `candidates/` (59 sheets), `reviews/` (103 sheets).

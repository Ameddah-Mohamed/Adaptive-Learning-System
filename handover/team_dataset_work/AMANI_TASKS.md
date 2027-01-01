# Amani: neural models, and students who are stuck or wrong

**Your responsibility:** worked solutions for neural networks, recurrent networks, transformers, decoding and parser evaluation; replies to wrong beliefs; tutoring dialogues in which the student needs help to find the way.

| | rows | time per row | total |
|---|---|---|---|
| Corrections of V3.1 solutions | 37 | 12 min | 7.4 h |
| Corrections of replies to wrong beliefs | 26 | 8 min | 3.5 h |
| New exercises (two are derivations) | 16 | 20 min | 5.3 h |
| New tutoring dialogues | 26 | 25 min | 10.8 h |
| Reviews of Mohammed, Yacine and Malak | 125 | varies | 11.3 h |
| Follow-up readings | 88 | 4 to 5 min | 6.5 h |
| **Together** | | | **44.9 h** |

Keep your 101 reviews of Mohammed. Add **YAC-E32 through E43** and 33 follow-up program readings in 11 intact families. Spread the extra work over several sessions after the rows arrive. See [team instructions](TEAM_UPDATE.md).

The times are planning values. The pilot will correct them. Your reviewer is **Mohammed**. Your worklist is `assignments/amani.csv`.

<!-- table pilot amani -->
**Your five pilot slots:** AMA-C01, AMA-C02, AMA-C38, AMA-E01 and AMA-E17. Check assignments/release.json for open waves.
<!-- end -->

## Submit the remaining Wave 2 work

PR #20 is merged. Submit AMA-C20–37, C39–63 and E18–42 together (43 corrections and 25 dialogues). Leave C19 on hold. The pilot already included C38 and E17.

If you have completed batches locally on `dataset/amani`, save them **before pulling**. From the repository root in Git Bash, check that only your own drafts and generated files are staged. Skip the commit if everything is already committed.

```bash
git switch dataset/amani
git add handover/team_dataset_work/contributions/amani/{drafts,corrections,extensions}
git diff --cached --stat
git commit -m "Save completed Wave 2 batches locally"
git fetch origin
git switch -c dataset/amani-wave2 origin/feat/dataset-v3.2-collaboration
```

Your saved branch remains local. Bring across only new drafts so the corrected rows from #20 stay intact. Rebuild both JSONL files from the combined drafts.

```bash
git diff --name-only --diff-filter=A HEAD dataset/amani -- handover/team_dataset_work/contributions/amani/drafts | git restore --source=dataset/amani --pathspec-from-file=-
python handover/team_dataset_work/tools/pack.py build amani
python handover/team_dataset_work/tools/validate.py --member amani --progress --frozen
```

Expect 62 corrections and 27 extensions before Wave 3. The existing C13 precision warning is documented. Resolve errors and check any other warnings before pushing.

```bash
git add handover/team_dataset_work/contributions/amani/{drafts,corrections,extensions}
git diff --cached --stat
git commit -m "Submit remaining Amani Wave 2 corrections and dialogues"
git push -u origin dataset/amani-wave2
```

[Open one PR for all batches](https://github.com/Ameddah-Mohamed/Adaptive-Learning-System/compare/feat/dataset-v3.2-collaboration...dataset/amani-wave2?expand=1). Check the base is `feat/dataset-v3.2-collaboration`. You can begin Wave 3 immediately after the Wave 2 push. Keep private files local.

## Part 1: correct 37 existing solutions

In V3.1, many solutions jump: they press several operations into one step, or give a result straight after the formula. You repair one or two rows of each exercise family. The dataset lead then uses your layout for the remaining rows of the family, and Mohammed reads every one of them: your 37 corrections stand for 117 rows. An error in your row would be repeated, so these rows need special care.

**What to do for each slot.** `pack.py start` writes the question and the old answer to `shown/`. Keep the question. Solve it yourself. Rewrite the answer so that every value can be checked. With matrices, write the shapes first and compute one entry in full. Where a family has two slots, use a clearly different layout in the second one.

The question of AMA-C04 is in quarantine: two of its options are the same function. There you also change the question: replace the wrong one by a real error, write the new question in a `user` section, and give the reason in `original.question_changed`. The row may be used only after Mohammed has solved the new question independently and accepted it.

If your result differs from V3.1, recompute, then add `wrong_answer` to `original.defects` and tell the dataset lead.

<!-- table corrections amani -->
| slots | ch. | topic | problem in V3.1 |
|---|---|---|---|
| AMA-C01, C02 * | 5 | Temperature-Scaled Softmax Probability | numbers never put into the formula; no computation shown |
| AMA-C03, C04 | 7 | Perceptrons and the XOR Problem | no computation shown; two options are identical |
| AMA-C05, C06 | 7 | Perceptrons and the XOR Problem | steps too large |
| AMA-C07 | 5 | Softmax | no computation shown |
| AMA-C08, C09 | 8 | LSTM Cell Parameter Counting | steps too large |
| AMA-C10, C11 | 8 | RNN and LSTM Parameters | steps too large |
| AMA-C12, C13 | 8 | RNNs for Sequence Labeling and Classification | steps too large |
| AMA-C14 | 8 | Recurrent Neural Networks | steps too large |
| AMA-C15, C16 | 8 | Stacked and Bidirectional RNNs | steps too large |
| AMA-C17, C18 | 9 | Sinusoidal Positional Encoding | no computation shown |
| AMA-C19 † | 9 | Scaled Dot-Product Attention Calculation | steps too large |
| AMA-C20, C21 | 9 | Scaled Dot-Product Attention | no computation shown |
| AMA-C22 | 9 | Transformer Block Parameters | steps too large |
| AMA-C23, C24 | 9 | Positional Encoding | no computation shown |
| AMA-C25, C26 | 10 | Decoding Strategies | numbers never put into the formula; no computation shown |
| AMA-C27, C28 | 10 | Temperature and Truncation (further structures) | no computation shown |
| AMA-C29, C30 | 10 | Temperature and Truncation (further structures) | numbers never put into the formula |
| AMA-C31 | 10 | Temperature Sampling | no computation shown |
| AMA-C32, C33 | 13 | Parser Evaluation (PARSEVAL) | steps too large |
| AMA-C34, C35 | 13 | Parser Evaluation (PARSEVAL) | numbers never put into the formula |
| AMA-C36, C37 | 15 | Distributed Deep Learning & Ring-AllReduce | steps too large |

\* belongs to the pilot. † comes from a past exam or quiz and stays closed until the dataset lead opens it. The worklist names the exact V3.1 row for each slot.
<!-- end -->

## Part 2: correct 26 replies to wrong beliefs

V3.1 answers most of these with one or two sentences: "No", and the right fact. That corrects the student but does not teach. Your version says what is right in the belief, shows where it goes wrong, gives a counterexample, and ends with one question the student can use to test the new understanding. Some beliefs need three sentences, others a small calculation: let the belief decide the length. There are two for each chapter from 2 to 14.

<!-- table beliefs amani -->
| slot | obj. | the belief is about |
|---|---|---|
| AMA-C38 * | 2.5 | Byte-Pair Encoding |
| AMA-C39 | 2.8 | Minimum Edit Distance |
| AMA-C40 | 3.1 | N-gram Language Models |
| AMA-C41 | 3.1 | N-gram Language Models |
| AMA-C42 | 4.2 | Sentiment Analysis |
| AMA-C43 | 4.1 | Text Classification |
| AMA-C44 | 5.1 | Logistic Regression |
| AMA-C45 | 5.4 | Gradient Descent |
| AMA-C46 | 6.2 | Word2Vec |
| AMA-C47 | 6.2 | Bias in Embeddings |
| AMA-C48 | 7.1 | Neural Networks |
| AMA-C49 | 7.6 | Backpropagation |
| AMA-C50 | 8.6 | Encoder-Decoder |
| AMA-C51 | 8.2 | Teacher Forcing |
| AMA-C52 | 9.2 | Self-Attention |
| AMA-C53 | 9.4 | Transformer Blocks |
| AMA-C54 | 10.1 | Fine-Tuning |
| AMA-C55 | 10.7 | LoRA |
| AMA-C56 | 11.3 | Masked Language Modelling |
| AMA-C57 | 11.2 | Sequence Labelling |
| AMA-C58 | 12.1 | Retrieval-Augmented Generation |
| AMA-C59 | 12.5 | Retrieval Evaluation |
| AMA-C60 | 13.1 | Context-Free Grammars |
| AMA-C61 | 13.3 | Treebanks |
| AMA-C62 | 14.2 | Projectivity |
| AMA-C63 | 14.3 | Transition-Based Parsing |

\* belongs to the pilot. `pack.py start` shows you the exact belief.
<!-- end -->

## Part 3: write 16 new exercises

AMA-E01 was the pilot. AMA-E02–16 are open for drafting after you push Wave 2. Explain why the formula fits and identify inputs, shapes and assumptions before substitution. Show one operation at a time, carry full precision and check the result. For derivations justify each transition. Use original problems and vary the presentation naturally. Keep these rows separate from the Wave 2 commit. They need independent review before integration.

<!-- table math amani -->
| slot | obj. | level | exercise |
|---|---|---|---|
| AMA-E01 * | 7.1 | beginner | One neuron, the same weighted sum, three activations (sigmoid, tanh, ReLU). Compare the three outputs. |
| AMA-E02 | 7.3 | intermediate | Forward pass through a network with two inputs, two hidden ReLU units and a softmax over two classes. |
| AMA-E03 | 7.5 | intermediate | Feed-forward language model with a window of three words: shapes of every matrix, then the number of parameters. |
| AMA-E04 | 7.6 | advanced | Derive all gradients of a small computation graph with the chain rule, from the loss back to the inputs. *(derivation)* |
| AMA-E05 | 8.1 | beginner | Unroll an RNN over three words: list every matrix product with its shapes and say which matrices are shared. |
| AMA-E06 | 8.2 | intermediate | Teacher forcing: the model's distribution at three steps is given. Compute the loss of each step and the mean. |
| AMA-E07 | 8.5 | advanced | One complete LSTM step with small numbers: forget, input and output gate, candidate, cell state, hidden state. |
| AMA-E08 | 8.6 | intermediate | Encoder-decoder without attention: which state feeds which step, and how many parameters each part has. |
| AMA-E09 | 9.2 | intermediate | Two token vectors and small matrices W_Q, W_K, W_V: compute Q, K, V and the scaled score matrix. |
| AMA-E10 | 9.3 | advanced | Two heads on two tokens with d = 4: split, one output per head (given), concatenate, multiply by W_O. |
| AMA-E11 | 9.5 | beginner | Count the positions a token may attend to in a causal model of N tokens, in total and per row, and see what happens when N doubles. |
| AMA-E12 | 9.7 | intermediate | Language-model head with tied embeddings: a hidden vector of size 3 and a vocabulary of four words give logits, then the most likely word. |
| AMA-E13 | 10.2 | intermediate | The same next-word distribution under greedy decoding, top-k and top-p: which words can each method produce? |
| AMA-E14 | 10.3 | beginner | Build inputs and targets for language-model pretraining from one text of eight tokens, then compute the mean loss from given probabilities. |
| AMA-E15 | 10.6 | beginner | Estimate the number of parameters of a GPT-style model from its width and number of layers. State every approximation. |
| AMA-E16 | 10.7 | advanced | Derive why xW + (xA)B equals x(W + AB), and what this means for training and for merging a LoRA adapter. *(derivation)* |

\* belongs to the pilot.
<!-- end -->

## Part 4: write 26 tutoring dialogues

V3.1 has no dialogue at all, although tutoring over several turns is a core task of the project. You write two for each chapter from 2 to 14:

- **stuck** (13): the student does not know how to start or go on. Your hints become stronger. The result comes only in the last answer.
- **wrong method** (13): the student shows work with a wrong idea. Name the idea, ask a question that exposes it, let the student repair the work, then confirm.

A dialogue has 2 to 4 student turns. A tutor answer is as long as the turn needs: a hint can be one question, an explanation a paragraph. Do not hold a lecture. Students write like students: short, sometimes incomplete.

<!-- table dialogue amani -->
| slot | obj. | topic | student | level |
|---|---|---|---|---|
| AMA-E17 * | 2.8 | Minimum edit distance: DP table, backtrace, alignment, complexity, weighted variant | stuck | beginner |
| AMA-E18 | 2.6 | Byte-pair encoding: token learner and segmenter | wrong method | intermediate |
| AMA-E19 | 3.7 | Smoothing: add-one/add-k, reconstituted counts | stuck | beginner |
| AMA-E20 | 3.4 | Evaluation: train/dev/test, perplexity and its relation to probability/branching factor | wrong method | intermediate |
| AMA-E21 | 4.3 | Training multinomial NB: priors, likelihoods, log space, Laplace smoothing, unknown/stop words | stuck | beginner |
| AMA-E22 | 4.7 | Evaluation: confusion matrix, precision, recall, F1, micro vs macro averaging | wrong method | intermediate |
| AMA-E23 | 5.4 | Gradient descent / SGD: gradient of LR, learning rate, worked update, mini-batches | stuck | beginner |
| AMA-E24 | 5.6 | Multinomial LR and softmax; features in multinomial LR | wrong method | intermediate |
| AMA-E25 | 6.5 | TF-IDF (and PPMI summary); document vectors | stuck | beginner |
| AMA-E26 | 6.6 | Word2vec skip-gram with negative sampling: classifier, training data, loss, gradients, two embeddings | wrong method | intermediate |
| AMA-E27 | 7.6 | Training: loss, computation graphs, chain rule, backpropagation | stuck | beginner |
| AMA-E28 | 7.3 | Feedforward networks: notation, layers, softmax output, parameter counts | wrong method | intermediate |
| AMA-E29 | 8.5 | LSTM gates and cell state; vanishing gradients (GRU only in Lab 7, not slides) | stuck | beginner |
| AMA-E30 | 8.1 | RNN recurrence, inference, unrolling, training (BPTT) | wrong method | intermediate |
| AMA-E31 | 9.2 | Attention head: Q, K, V projections, scaled dot product, softmax weights | stuck | beginner |
| AMA-E32 | 9.3 | Multi-head attention: why, shapes, concatenation, W^O, parameter counts | wrong method | intermediate |
| AMA-E33 | 10.2 | Decoding: greedy, random sampling, top-k, top-p, temperature | stuck | beginner |
| AMA-E34 | 10.7 | Parameter-efficient finetuning: LoRA | wrong method | intermediate |
| AMA-E35 | 11.3 | Masked language modelling (80/10/10), NSP, training data | stuck | beginner |
| AMA-E36 | 11.2 | BERT architecture: sizes, WordPiece/subwords, context length | wrong method | intermediate |
| AMA-E37 | 12.5 | IR evaluation: precision/recall, PR curve, interpolated precision, MAP | stuck | beginner |
| AMA-E38 | 12.6 | Dense retrieval: bi-encoders, rescoring, ANN/efficiency | wrong method | intermediate |
| AMA-E39 | 13.6 | CKY algorithm: table filling, backpointers, complexity | stuck | beginner |
| AMA-E40 | 13.2 | Agreement, subcategorization, syntactic features | wrong method | intermediate |
| AMA-E41 | 14.3 | Transition-based (arc-standard) parsing: stack, buffer, SHIFT/LEFTARC/RIGHTARC | stuck | beginner |
| AMA-E42 | 14.4 | Training oracle and feature-based / neural classifiers | wrong method | intermediate |

\* belongs to the pilot.
<!-- end -->

## Part 5: read 88 follow-up rows

The dataset lead rewrites these rows once the model corrections by Mohammed and Yacine are accepted. The rules are in chapter 8, *Follow-up readings*.

<!-- table readings amani -->
| ch. | families (rows) | models to follow | rows |
|---|---|---|---|
| 3 | Language Modeling & Perplexity (1) | MOH-C05 | 1 |
| 5 | Logistic Regression & Binary Cross-Entropy (3); Cross-Entropy Loss (2); Logistic Regression (2) | MOH-C34, C35, C36, C37, C38 | 7 |
| 6 | Positive Pointwise Mutual Information (PPMI) (4); Word2Vec Skip-Gram Negative Sampling Objective (6); Cosine Similarity (8); Skip-gram with Negative Sampling (14) | MOH-C40, C41, C42, C43, C44, C45, C47, C48, C49, C50, C51, C52 | 32 |
| 9 | programs: attention shapes (3); causal mask (3); heads shape (3); residual (3) | YAC-C30, C31, C32, C33 | 12 |
| 10 | programs: ignore index (3); cumsum topp (3) | YAC-C40, C41 | 6 |
| 2 | programs: bpe pairs (3); edit first row (3); regex sub (3) | YAC-C01, C03, C05 | 9 |
| 3 | programs: bigram zip (3); ppl (3) | YAC-C09, C11 | 6 |
| 5 | programs: sigmoid (3) | YAC-C16 | 3 |
| 7 | programs: argmax batch (3); embedding shape (3); no grad (3) | YAC-C23, C25, C27 | 9 |
| 12 | programs: recall k (3) | YAC-C43 | 3 |
<!-- end -->

## Examples

Excerpts from a dialogue. The student writes: *"The vector (3, 4) has length 3 + 4 = 7."*

**Not acceptable.** The tutor takes over, and the student learns nothing about the error:

```text
That is wrong. The length is $\sqrt{25} = 5$.
```

**Acceptable.** The tutor names the idea and lets the student find the repair:

```text
You added the two components. That is how far you walk if you first go along one
axis and then along the other. The length is the straight line from the origin to
the point. Draw the triangle with sides 3 and 4: which side is the one you need,
and which rule gives it?
```

A reply to the belief *"Converting text to lower case always helps"*:

**Not acceptable:** "No, it depends on the task."

**Acceptable:** "It does help in one way: *The* and *the* become one word, so counts are less scattered. But it also removes information. *US* the country and *us* the pronoun become the same word, and a system that looks for names loses a clue. Check yourself: would you convert to lower case for topic classification? And for finding names of people?"

## After Wave 3 review Malak’s pilot

Finish and push AMA-E02–16 first. Then review **MAL-F01–06 and MAL-G01–06** (about 72 minutes). You are the sole reviewer of these 12 rows. No legacy remediation is assigned.

From the project root on your own branch with your work committed, run

```bash
git pull --no-rebase --no-edit origin feat/dataset-v3.2-collaboration
python handover/team_dataset_work/tools/pack.py review amani
```

Under `handover/team_dataset_work/`, use only the following pilot files for this batch.

1. Open the questions in `shown/amani/MAL-F01.txt` through `MAL-F06.txt` and `MAL-G01.txt` through `MAL-G06.txt`. Before opening any solutions, record each `independent_answer` in the matching sheet in `contributions/amani/reviews/`. F01 maps to `team-malak-feedback-001.md` and G01 to `team-malak-grading-001.md`, continuing through 006.
2. For F, solve the problem and identify the first mistake or explain why the work is correct. For G, award points criterion by criterion and justify deductions without double penalties. Judge the reasoning independently of length and formatting.
3. Compare with the matching `shown/team-malak-*.txt` answers and cited pages. Check that equivalent short and long attempts receive equal credit, and that feedback addresses the actual work. Record your own date, checks and decision (`accept`, `fix` or `reject`). Explain fixes or rejections. Leave any uncertain judgement unsigned.
4. Validate from the project root with `python handover/team_dataset_work/tools/validate.py --progress`. Submit only the completed pilot sheets on your branch to `feat/dataset-v3.2-collaboration`. Keep `shown/` private. Leave Malak’s originals unchanged.

## Finished means

- [ ] all 105 slots (as far as they were opened) are written and `author_checked`, and `validate.py --member amani` reports 0 errors
- [ ] you recomputed every value; every remaining warning is explained in `verification.notes`
- [ ] you read each dialogue aloud once, in both roles
- [ ] Mohammed has accepted at least 100 of the 105 rows, and the others are repaired or reported to the dataset lead
- [ ] you have reviewed all 101 rows of Mohammed, 12 of Yacine and 12 of Malak, each with your own independent answer, and signed all 88 follow-up rows

**Output files** in `contributions/amani/`: `corrections/corrections.jsonl` (63 rows), `extensions/extensions.jsonl` (42 rows), `reviews/` (125 sheets).

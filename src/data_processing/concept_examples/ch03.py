"""Chapter 3 (Language Modeling) concept examples: 20 train + 5 eval.

Each eval concept is absent from train (different `group`).
"""

CHAPTER = 3
PREFIX = "CONCEPT-LM"
SOURCE = "Chapter 03_Language Modeling (slides)"

TRAIN = [
dict(kind="explanation", topic="Probabilistic Language Models", group="lm/what-is-a-language-model",
     pages="3-4",
     q="What exactly is a language model, and why would we want to put a probability on a sentence?",
     a=r"""A **language model (LM)** is any model that computes either

- the probability of a whole word sequence, $P(W) = P(w_1, w_2, \dots, w_n)$, or
- the probability of the next word given the previous ones, $P(w_n \mid w_1, \dots, w_{n-1})$.

The two are equivalent: with the chain rule, next-word probabilities multiply out to the sentence probability.

**Why it is useful:** many tasks have to choose between several candidate word sequences, and the LM tells us which one is more plausible as language.

- **Spell correction:** "fifteen *minuets* from my house" vs "fifteen *minutes* from my house". Since $P(\text{about fifteen minutes from}) > P(\text{about fifteen minuets from})$, we pick *minutes*.
- **Speech recognition:** the audio may fit both "I saw a van" and "eyes awe of an", but $P(\text{I saw a van}) \gg P(\text{eyes awe of an})$.
- **Augmentative communication:** suggesting the most likely next word for people who select words with eye gaze.
- Summarization, question answering, machine translation and so on.

In this chapter the LM is built from **N-gram counts**, the simplest approach. The same definition holds for the neural LMs and LLMs seen later: they are also models of $P(w_n \mid \text{history})$."""),

dict(kind="explanation", topic="Chain Rule of Probability", group="lm/chain-rule",
     pages="5-8",
     q="The chain rule gives the exact probability of a sentence. So why can't we just use it with counts instead of making approximations?",
     a=r"""The chain rule is exact:

$$P(w_1 w_2 \dots w_n) = \prod_{i} P(w_i \mid w_1 \dots w_{i-1})$$

For example, $P(\text{its water is so transparent}) = P(\text{its}) \times P(\text{water} \mid \text{its}) \times P(\text{is} \mid \text{its water}) \times \dots$

The problem is **estimating** each factor. The natural idea is to count and divide:

$$P(\text{the} \mid \text{its water is so transparent that}) = \frac{C(\text{its water is so transparent that the})}{C(\text{its water is so transparent that})}$$

This fails in practice:

- **Language is creative.** There are far too many possible sentences, so most long histories never appear in any corpus, even a huge one.
- **Zero counts:** the numerator, and often the denominator, is 0. We would assign probability 0 (or an undefined ratio) to perfectly normal sentences.

So the chain rule is not wrong; its conditional probabilities are just impossible to estimate reliably with long histories. This is why we make the **Markov assumption**: we keep only the last few words of the history, whose counts we *can* estimate."""),

dict(kind="explanation", topic="Markov Assumption", group="lm/markov-assumption",
     pages="9-11",
     q="Can you explain the Markov assumption in N-gram models and what we lose by making it?",
     a=r"""**The assumption:** the probability of a word depends only on the last few words, not on the whole history.

$$P(w_i \mid w_1 \dots w_{i-1}) \approx P(w_i \mid w_{i-k} \dots w_{i-1})$$

- **Bigram** ($k=1$): $P(\text{the} \mid \text{its water is so transparent that}) \approx P(\text{the} \mid \text{that})$
- **Trigram** ($k=2$): $\approx P(\text{the} \mid \text{transparent that})$

The sentence probability then becomes $P(w_1 \dots w_n) \approx \prod_i P(w_i \mid w_{i-k} \dots w_{i-1})$.

**Why we make it:** short contexts occur often enough in a corpus to be counted reliably, while full histories almost never repeat. Markov models in general are the class of models that predict the future without looking too far into the past.

**What we lose:** any dependency longer than the window. In *"The computer which I had just put into the machine room on the fifth floor **crashed**"*, the verb *crashed* agrees with *computer*, many words earlier. A trigram model only sees *"fifth floor"* when predicting *crashed*.

So N-gram models are, strictly, an **insufficient model of language**. In practice we can often get away with them, and later chapters (RNNs, Transformers) are largely about capturing these longer dependencies."""),

dict(kind="explanation", topic="Maximum Likelihood Estimation", group="lm/mle-meaning",
     pages="16-17, 59",
     q="Why is the count-and-divide bigram estimate called the 'maximum likelihood' estimate? What is it maximizing?",
     a=r"""The bigram MLE is

$$P(w_i \mid w_{i-1}) = \frac{C(w_{i-1}\, w_i)}{C(w_{i-1})}$$

It is called **maximum likelihood** because, of all possible parameter settings, these relative frequencies make the **training corpus itself as likely as possible** under the model.

**Unigram example:** "bagel" occurs 400 times in a 1,000,000-word corpus. The MLE is $P(\text{bagel}) = 400 / 1{,}000{,}000 = 0.0004$. No other value makes "bagel appears 400 times in a million words" more probable.

**Bigram example** with the corpus `<s> I am Sam </s>`, `<s> Sam I am </s>`, `<s> I do not like green eggs and ham </s>`:

- $P(\text{I} \mid \texttt{<s>}) = 2/3$ (2 of the 3 sentences start with *I*)
- $P(\text{am} \mid \text{I}) = 2/3$
- $P(\texttt{</s>} \mid \text{Sam}) = 1/2$

**The catch:** maximizing the likelihood of the *training* data is not the same as predicting *new* text well. The MLE gives probability 0 to every N-gram it never saw, which is why we later need smoothing. The estimate is "most likely" for this corpus, and may be a bad estimate for another one."""),

dict(kind="explanation", topic="Log Probabilities", group="lm/log-space",
     pages="23",
     q="Why do language models compute everything with log probabilities instead of multiplying probabilities directly?",
     a=r"""A sentence probability is a product of many numbers smaller than 1, so it shrinks quickly with sentence length. Even a short sentence in the Berkeley Restaurant example gets $P(\texttt{<s>}\text{ I want english food }\texttt{</s>}) \approx 0.000031$. Over a long text the product becomes so small that it **underflows** to 0 in floating point, which also breaks any later division (for example in perplexity).

Taking logs turns the product into a sum:

$$\log(p_1 \times p_2 \times p_3 \times p_4) = \log p_1 + \log p_2 + \log p_3 + \log p_4$$

**Benefits:**

1. **No underflow:** the sum of logs is a moderate negative number instead of a vanishingly small one.
2. **Speed:** adding is cheaper than multiplying.
3. **Nothing is lost:** $\log$ is monotonic, so comparing log probabilities gives the same ranking as comparing probabilities. If we need the actual probability, we take $\exp$ at the end.

The same idea appears later: training objectives such as cross-entropy are written as sums of log probabilities."""),

dict(kind="explanation", topic="Perplexity", group="lm/perplexity-definition",
     pages="36-38",
     q="What is perplexity, and how should I interpret a perplexity value?",
     a=r"""**Perplexity** is the standard intrinsic metric for language models: the inverse probability of the test set, normalized by the number of words $N$.

$$PP(W) = P(w_1 w_2 \dots w_N)^{-\frac{1}{N}} = \sqrt[N]{\frac{1}{P(w_1 w_2 \dots w_N)}}$$

With the chain rule, and then a bigram approximation:

$$PP(W) = \sqrt[N]{\prod_{i=1}^{N} \frac{1}{P(w_i \mid w_{i-1})}}$$

**How to read it:**

- **Lower is better.** Because of the inverse, a higher test-set probability gives a lower perplexity, so minimizing perplexity is the same as maximizing the probability of the test set.
- **Range:** probability is in $[0,1]$, perplexity is in $[1, \infty)$. A perplexity of 1 would mean the model predicts every word with certainty.
- **Intuition:** perplexity is roughly "how many words the model is choosing between, on average" at each step (its weighted average branching factor). A perplexity of 170 means the model is about as uncertain as if it were picking uniformly among 170 words.

**Example (WSJ, 38M training words, 1.5M test words):** unigram 962, bigram 170, trigram 109, so more context makes the model less surprised.

**Caveat:** perplexity measures how well the model predicts words. A lower perplexity does not guarantee better performance in a downstream application."""),

dict(kind="explanation", topic="Perplexity", group="lm/branching-factor",
     pages="39",
     q="My notes say perplexity is a 'weighted average branching factor'. What does that mean? Can you show it with an example?",
     a=r"""The **branching factor** of a language is the number of words that can follow any word.

**Example:** the language $L = \{\text{red}, \text{blue}, \text{green}\}$, where any word can follow any word, so the branching factor is 3. Test set $T$ = "red red red red blue" ($N=5$).

**Model A, uniform** ($P = 1/3$ for every word):

$$PP_A(T) = \left(\left(\tfrac{1}{3}\right)^5\right)^{-1/5} = \left(\tfrac{1}{3}\right)^{-1} = 3$$

The perplexity equals the branching factor: the model is choosing among 3 words with no preference.

**Model B, trained on data where red is common** ($P(\text{red}) = 0.8$, $P(\text{green}) = P(\text{blue}) = 0.1$):

$$PP_B(T) = (0.8 \times 0.8 \times 0.8 \times 0.8 \times 0.1)^{-1/5} = 0.04096^{-1/5} \approx 1.89$$

The language still allows 3 choices, but model B knows that one choice is much more likely, so it is effectively choosing among about **1.89** equally likely words.

**Takeaway:** perplexity is the number of choices the model *behaves as if* it has at each step, with the probabilities weighting them. A better model concentrates probability on the words that actually occur, so its effective branching factor, and its perplexity, goes down."""),

dict(kind="explanation", topic="Training, Dev and Test Sets", group="lm/train-dev-test",
     pages="30-33",
     q="Why do we need a separate dev set when evaluating language models? Isn't a train/test split enough?",
     a=r"""**Training set:** used to estimate the model's parameters (the N-gram counts and probabilities).

**Test set:** unseen data used to measure generalization. It must stay strictly separate. If test sentences leak into training, the LM gives them an artificially high probability, its perplexity looks better than it really is, and we are **"training on the test set"**, which is bad science.

**Why a third set (dev / validation) is needed:** we usually try many variants: N-gram order, smoothing method, interpolation weights and so on. If we check each variant on the test set, we gradually pick the changes that happen to work on *that particular* test set. We are then implicitly tuning to it, and the final score is again over-optimistic.

**The workflow:**

1. Train on the **training set**.
2. Compare variants and tune choices on the **dev set**, as many times as needed.
3. Evaluate the final model on the **test set** once, or only a few times.

**Choosing the sets:** for a task-specific LM, the test set should look like the language of that task. For a general-purpose LM, neither set should come from a single domain, author or language."""),

dict(kind="explanation", topic="Zero Probabilities and Sparsity", group="lm/zeros",
     pages="53-55",
     q="What is the 'zeros' problem in N-gram models, and why does it break perplexity?",
     a=r"""**The problem:** any finite training corpus misses many perfectly acceptable word sequences. With maximum likelihood estimates, an N-gram that never appeared in training gets probability **exactly 0**.

**Example:**
- Training set: "... ate lunch", "... ate dinner", "... ate a", "... ate the"
- Test set: "... ate lunch", "... ate **breakfast**"

Since *ate breakfast* was never seen, $P(\text{breakfast} \mid \text{ate}) = 0$.

**Why it is serious:**

1. **One zero kills the whole sentence.** The sentence probability is a product, so a single zero bigram makes the entire test sentence, and the whole test set, probability 0.
2. **Perplexity becomes undefined.** $PP(W) = P(W)^{-1/N}$ requires dividing by $P(W)$; with $P(W)=0$ we cannot compute it.
3. **The model underestimates plausible text in general,** not just in the zero cases, because it hands all its probability mass to what it happened to see.

**The fix** is **smoothing**: take a little probability mass from seen N-grams and give it to unseen ones, so that nothing plausible gets probability 0. Add-one (Laplace) smoothing is the simplest version; backoff and interpolation are better options for N-gram LMs."""),

dict(kind="explanation", topic="Add-one (Laplace) Smoothing", group="lm/add-one",
     pages="57-58, 64-65",
     q="How does add-one smoothing work, and why do the slides call it a 'blunt instrument'?",
     a=r"""**Intuition:** pretend we saw every word one more time than we actually did, so that no count is zero. Smoothing in general "steals" probability mass from seen events to give to unseen ones.

**Bigram estimates:**

$$P_{MLE}(w_i \mid w_{i-1}) = \frac{C(w_{i-1} w_i)}{C(w_{i-1})} \qquad P_{Add\text{-}1}(w_i \mid w_{i-1}) = \frac{C(w_{i-1} w_i) + 1}{C(w_{i-1}) + V}$$

We add 1 to every bigram count. To keep a valid distribution we add $V$ to the denominator, since there are $V$ possible next words, each getting +1.

**Why it is a blunt instrument:** for N-grams, $V$ is large and most possible bigrams are unseen. Giving +1 to every one of them moves **too much** probability mass to unseen events. In the Berkeley Restaurant corpus:

- $P(\text{to} \mid \text{want})$ drops from **0.66** (MLE) to **0.26** after add-one smoothing, even though *want to* was seen 608 times.

So add-one distorts frequent, reliable events a lot.

**Where it is still used:** not for N-gram LMs, where interpolation and backoff work better, but in models where the number of zeros is not so huge. **Text classification** (Naive Bayes) is the typical example."""),

dict(kind="explanation", topic="Sampling from a Language Model", group="lm/sampling-shannon",
     pages="42-46",
     q="How do we generate sentences by sampling from an N-gram language model?",
     a=r"""**Sampling** means generating words according to the probabilities the model assigns: likely sentences come out often and unlikely ones rarely. It is a good way to *see* what knowledge a model has captured.

**Sampling one word (unigram):**

1. Lay out all the words on the interval $[0, 1]$, each covering a segment proportional to its probability (a cumulative probability line).
2. Draw a random number between 0 and 1.
3. Output the word whose segment contains it.
4. Repeat until the sentence-end token `</s>` is drawn.

**Sampling with a bigram model (the Shannon visualization method):**

1. Choose a bigram $(\texttt{<s>}, w)$ according to $P(w \mid \texttt{<s>})$.
2. Choose the next bigram $(w, x)$ according to $P(x \mid w)$.
3. Continue until `</s>` is chosen, then string the words together.

Example chain: `<s> I` → `I want` → `want to` → `to eat` → `eat Chinese` → `Chinese food` → `food </s>` gives **"I want to eat Chinese food"**.

**What samples reveal:** unigram samples are word salad. Bigram and trigram samples become increasingly fluent locally, but not globally coherent.

Neural LMs use refined sampling methods (temperature, top-k, top-p) that avoid the very unlikely tail of the distribution (see Chapter 10)."""),

dict(kind="explanation", topic="Linear Interpolation", group="lm/setting-lambdas",
     pages="69-73",
     q="In linear interpolation, how do we choose the lambda weights? Why not just pick them on the training data?",
     a=r"""In simple linear interpolation

$$\hat{P}(w_n \mid w_{n-2} w_{n-1}) = \lambda_1 P(w_n \mid w_{n-2} w_{n-1}) + \lambda_2 P(w_n \mid w_{n-1}) + \lambda_3 P(w_n), \qquad \sum_i \lambda_i = 1$$

the $\lambda$s decide how much we trust each N-gram order.

**Why not the training data:** on the training set, the trigram MLE is always the best fit; it reproduces exactly what was seen. Tuning there would push $\lambda_1 \to 1$, which is the overfit model we are trying to avoid. The weights must be chosen for **unseen** data.

**The procedure:**

1. **Fix the N-gram probabilities** using the training set.
2. On a separate **held-out** set, search for the $\lambda$s that maximize its log probability:

$$\log P(w_1 \dots w_n \mid M(\lambda_1 \dots \lambda_k)) = \sum_i \log P_{M(\lambda)}(w_i \mid w_{i-1} \dots)$$

**The EM algorithm** is a standard way to do this search:
- Initialize the $\lambda$s (for example equal, summing to 1).
- **E-step:** on the held-out data, compute how much each N-gram model is expected to contribute to each observed word.
- **M-step:** set each new $\lambda$ proportional to its share of those expected contributions, then normalize to sum to 1.
- Iterate until the $\lambda$s stop changing."""),

dict(kind="comparison", topic="N-gram Order", group="lm/ngram-order-tradeoff",
     pages="12-14, 40",
     q="Unigram vs bigram vs trigram models: what is the trade-off when choosing N?",
     a=r"""| | Unigram | Bigram | Trigram |
|---|---|---|---|
| Approximation | $P(w_i)$ | $P(w_i \mid w_{i-1})$ | $P(w_i \mid w_{i-2} w_{i-1})$ |
| Context used | none | 1 previous word | 2 previous words |
| WSJ test perplexity | 962 | 170 | 109 |
| Samples look like | word salad | locally plausible pairs | short fluent phrases |

**More context = better predictions.** A unigram model ignores context entirely, so it predicts "the" just as readily after "for breakfast I ate my usual" as anywhere else. Each extra word of context lets the model specialize, and the WSJ perplexity drops from 962 to 170 to 109.

**More context = sparser counts.** The number of possible N-grams grows as $V^N$, so higher-order N-grams are seen far less often:
- many perfectly valid N-grams get zero counts;
- the estimates rest on few observations;
- the model starts to memorize its training text instead of generalizing.

**In practice:**
- Trigrams (or 4/5-grams with very large corpora) are common.
- The sparsity of higher orders is handled with **smoothing, backoff or interpolation**, which fall back on lower orders when the higher-order evidence is thin.
- No fixed N captures long-distance dependencies; that needs neural models."""),

dict(kind="comparison", topic="Evaluating Language Models", group="lm/extrinsic-vs-intrinsic",
     pages="28-29",
     q="What is the difference between extrinsic and intrinsic evaluation of a language model? When would I use each?",
     a=r"""**Extrinsic (in-vivo) evaluation** puts the LM inside a real application and measures the application.
1. Plug model A and model B into, for example, a speech recognizer or a machine translation system.
2. Run the task and score it (words transcribed correctly, translation quality, ...).
3. The better LM is the one that gives the better application score.

**Intrinsic (in-vitro) evaluation** measures the LM on its own, independent of any application. The standard metric is **perplexity** on a held-out test set.

| | Extrinsic | Intrinsic (perplexity) |
|---|---|---|
| What it measures | what we actually care about (task performance) | how well the model predicts words |
| Cost | expensive and slow (full system runs) | cheap and fast |
| Generality | tied to one task | one number, any task |
| Risk | — | lower perplexity does not always mean a better application |

**When to use each:**
- Use **perplexity** during development, to compare many variants quickly (N-gram order, smoothing, interpolation weights). It works for LLMs as well as N-grams.
- Use **extrinsic evaluation** to confirm that an improvement matters in the real task, because a perplexity gain does not necessarily carry over."""),

dict(kind="comparison", topic="Backoff and Interpolation", group="lm/backoff-vs-interpolation",
     pages="67-68",
     q="Backoff vs interpolation: how are they different, and which one works better?",
     a=r"""Both address the same idea: **sometimes it helps to use less context**. When we have learned little about a long context, a shorter one is more reliable.

**Backoff** uses the N-gram hierarchy **one level at a time**:
- use the trigram if there is good evidence for it (a nonzero count);
- otherwise fall back ("back off") to the bigram;
- otherwise to the unigram.

Only one order contributes to each prediction.

**Interpolation** **always mixes** all orders, weighted:

$$\hat{P}(w_n \mid w_{n-2} w_{n-1}) = \lambda_1 P(w_n \mid w_{n-2} w_{n-1}) + \lambda_2 P(w_n \mid w_{n-1}) + \lambda_3 P(w_n), \qquad \sum_i \lambda_i = 1$$

Every prediction draws on trigram, bigram and unigram evidence together.

| | Backoff | Interpolation |
|---|---|---|
| Orders used per prediction | one (the highest with evidence) | all, weighted |
| Seen trigram with a tiny count | trusts it fully | tempers it with bigram/unigram |
| Parameters | the backoff rule | the $\lambda$s, tuned on held-out data |

**Which is better:** the slides state that **interpolation works better**. Backoff trusts a trigram completely as soon as it has a count, even a count of 1. Interpolation still blends in the more reliable lower-order estimates."""),

dict(kind="comparison", topic="Linear Interpolation", group="lm/interp-lambda-variants",
     pages="68",
     q="What is the difference between simple linear interpolation and interpolation with context-conditioned lambdas?",
     a=r"""**Simple linear interpolation** uses **one fixed set** of weights for every context:

$$\hat{P}(w_n \mid w_{n-2} w_{n-1}) = \lambda_1 P(w_n \mid w_{n-2} w_{n-1}) + \lambda_2 P(w_n \mid w_{n-1}) + \lambda_3 P(w_n)$$

**Context-conditioned interpolation** lets the weights **depend on the context** $w_{n-2}^{n-1}$:

$$\hat{P}(w_n \mid w_{n-2} w_{n-1}) = \lambda_1(w_{n-2}^{n-1}) P(w_n \mid w_{n-2} w_{n-1}) + \lambda_2(w_{n-2}^{n-1}) P(w_n \mid w_{n-1}) + \lambda_3(w_{n-2}^{n-1}) P(w_n)$$

**Why condition on context?** How much the trigram deserves to be trusted varies from context to context:
- If the bigram context (for example *"want to"*) was seen hundreds of times, its trigram estimates are reliable, so $\lambda_1$ should be large.
- If the context was seen once or twice, the trigram estimate is noisy, so more weight should go to the bigram and unigram.

A single fixed $\lambda_1$ has to compromise between these cases; context-dependent $\lambda$s can do the right thing in each.

| | Simple | Context-conditioned |
|---|---|---|
| Number of weights | 3 in total | 3 per context (in practice, per bucket of contexts) |
| Flexibility | low | high |
| Data needed to tune | little | more held-out data |

In both cases the weights sum to 1 and are learned on a **held-out** set, for example with EM."""),

dict(kind="comparison", topic="Perplexity", group="lm/probability-vs-perplexity",
     pages="35-37",
     q="If a better LM gives a higher probability to the test set, why don't we just compare test-set probabilities instead of using perplexity?",
     a=r"""We could compare raw probabilities, and the intuition is the same: a better model is **less surprised** by the test set, so it gives it a higher probability. But raw probability has a practical problem.

**Raw probability depends on length.** Every word multiplies in another factor below 1, so a longer text always gets a smaller probability, regardless of model quality. Comparing $P(\text{test set})$ is only meaningful for the *same* text; we cannot compare results on texts of different lengths, and the numbers become astronomically small.

**Perplexity normalizes per word:**

$$PP(W) = P(w_1 \dots w_N)^{-\frac{1}{N}}$$

- The $N$-th root gives a **per-word** quantity, comparable across texts of different lengths.
- The inverse makes **lower = better**, with a readable scale (an effective branching factor) instead of something like $10^{-500}$.

| | Raw probability $P(W)$ | Perplexity $PP(W)$ |
|---|---|---|
| Better model | higher | lower |
| Range | $[0, 1]$, shrinks with length | $[1, \infty)$, per word |
| Compare across texts | no | yes |

The two never disagree on the same test set: minimizing perplexity is exactly maximizing the test-set probability."""),

dict(kind="explanation", topic="Perplexity", group="lm/unigram-shannon-game",
     pages="34",
     q="Why are unigram models so bad at the Shannon game of predicting the next word?",
     a=r"""**The Shannon game:** given the start of a sentence, guess the next word. A good LM gives high probability to the word that actually comes next:

- "Once upon a ___" → *time* (0.9), *dream* (0.03), *midnight* (0.02), ...
- "For breakfast I ate my usual ___"

**A unigram model ignores the context entirely.** It predicts with $P(w_i)$, the overall frequency of each word, so its guess is identical after "Once upon a" and after "For breakfast I ate my usual". Its best guess is always the most frequent words, such as *the*, *of*, *and*, *a*, which are almost never the right continuation of "Once upon a".

**Consequences:**
- It gives low probability to the word that actually occurs, so its perplexity is high: **962** on WSJ, against **170** for a bigram model.
- Its samples are word salad, e.g. *"fifth, an, of, futures, the, an, incorporated, a, a, the, inflation ..."*.

**The fix** is to condition on context: even one previous word (a bigram) tells the model a lot. After "a", *time* becomes likely; after "upon a", even more so with a trigram. This is the whole point of N-gram models over plain word frequencies."""),

dict(kind="explanation", topic="Sentence Boundary Tokens", group="lm/sentence-boundaries",
     pages="17, 21, 46",
     q="Why do N-gram models add <s> and </s> tokens around sentences?",
     a=r"""**`<s>` (sentence start)** gives the first word a context. Without it, the first word of a sentence has no previous word, so a bigram model could not use $P(w_1 \mid w_0)$. With it, we can learn which words tend to *start* sentences:

- in the corpus `<s> I am Sam </s>`, `<s> Sam I am </s>`, `<s> I do not like green eggs and ham </s>`, we get $P(\text{I} \mid \texttt{<s>}) = 2/3$ and $P(\text{Sam} \mid \texttt{<s>}) = 1/3$;
- in the Berkeley Restaurant corpus, $P(\text{i} \mid \texttt{<s>}) = 0.25$, because users' requests often start with "I".

**`</s>` (sentence end)** lets the model learn **where sentences end** and makes the probabilities sum correctly over sentences of all lengths.

- It appears in the probability: $P(\texttt{<s>}\text{ I want english food }\texttt{</s>}) = P(\text{I} \mid \texttt{<s>}) \times P(\text{want} \mid \text{I}) \times \dots \times P(\texttt{</s>} \mid \text{food})$.
- When generating, sampling stops when `</s>` is drawn. Without it, the model would have no way to decide to end a sentence.

Without `</s>`, the model would only define a distribution over sentences of each fixed length separately, not one distribution over all sentences."""),

dict(kind="explanation", topic="Markov Assumption", group="lm/ngram-vs-full-history-generation",
     pages="48-51",
     q="Sentences sampled from 3-gram or 4-gram models look surprisingly fluent. Does that mean the model understands the text?",
     a=r"""No. Fluent-looking samples mostly reflect **local** statistics, and sometimes plain memorization.

**Why samples get more fluent with N:** Shakespeare samples go from
- 1-gram: *"To him swallowed confess hear both. Which. Of save on trail..."*
- 2-gram: *"Why dost stand forth thy canopy, forsooth; he is this palpable hit..."*
- 3-gram: *"Fly, and will rid me these news of price..."*

Each word fits the 1–3 words before it, so short stretches read well.

**Why that is not understanding:**
- **No global coherence.** The window is only $N-1$ words; nothing ensures the sentence or paragraph makes sense overall, or that a subject agrees with a verb far away.
- **Memorization at high N.** In a small corpus, most long contexts occur once, so each has only one possible continuation. A 4-gram model trained on Shakespeare often just reproduces actual Shakespeare lines.
- **Style, not meaning.** A 3-gram model trained on WSJ produces finance-sounding text (*"ninety nine point six billion dollars..."*), and one trained on Jane Austen produces Austen-like text. The style of the training corpus comes through, not any understanding.

Sampling is therefore a useful window into what statistics a model has captured, but fluency is not comprehension."""),
]

EVAL = [
dict(kind="explanation", topic="Choosing Training Data", group="lm/eval/training-data-genre-dialect",
     pages="50-52",
     q="How should I choose the training corpus for an N-gram language model, and why does it matter so much?",
     a=r"""An N-gram model only knows the statistics of its training corpus, so it works well only on text that **looks like** that corpus.

**Genre matters.** The Wall Street Journal is not Shakespeare: a trigram model trained on WSJ generates *"ninety nine point six billion dollars from two hundred four oh six three percent of the rates of interest..."*, while one trained on Shakespeare generates *"This shall forbid it should be branded, if renown made it empty."* A WSJ model would be very surprised (high perplexity) by Shakespeare, and the other way round.

**Guidelines:**

1. **Task-specific LM: match the genre.** For legal or medical applications, train on large amounts of legal or medical documents.
2. **Cover dialects and varieties.** Include different speakers, authors and varieties of the language. For example, African-American Vernacular English (AAVE) can use the auxiliary *finna* to mark immediate future ("My phone finna die"). A model trained only on standard written English treats such sentences as very unlikely and performs worse for those speakers.
3. **General-purpose LM: diversity.** Use many kinds of text, not just one domain, author or language.

**And still:** even a well-chosen corpus will be surprised by the test set. That is why we also need smoothing and other ways to generalize to unseen N-grams."""),

dict(kind="explanation", topic="Bigram Probabilities", group="lm/eval/knowledge-in-bigrams",
     pages="22",
     q="What kinds of linguistic knowledge do bigram probabilities actually capture? Can you give examples?",
     a=r"""Bigram probabilities are just counts, but they capture several kinds of knowledge. Examples from the Berkeley Restaurant corpus:

**Syntax (what can follow what grammatically):**
- $P(\text{to} \mid \text{want}) = 0.66$: *want* is very often followed by an infinitive *to*.
- $P(\text{eat} \mid \text{to}) = 0.28$: after *to* comes a verb.
- $P(\text{food} \mid \text{to}) = 0$ and $P(\text{want} \mid \text{spend}) = 0$: these word orders are ungrammatical, or at least very unusual.

**World and cultural knowledge (what people actually talk about):**
- $P(\text{chinese} \mid \text{want}) = 0.0065$ vs $P(\text{english} \mid \text{want}) = 0.0011$: users of this restaurant system asked for Chinese food much more often than English food. That is a fact about the world and the users, not about grammar.

**Discourse and task conventions (how utterances are structured):**
- $P(\text{i} \mid \texttt{<s>}) = 0.25$: in this dialogue system, a quarter of requests start with "I" ("I want...", "I'm looking for...").

**The limit:** all of this is **local** (one word of context) and specific to the corpus. The same model trained on another domain would encode different "world knowledge", and it cannot capture dependencies longer than two words."""),

dict(kind="explanation", topic="Add-one (Laplace) Smoothing", group="lm/eval/reconstituted-counts-discount",
     pages="62-64",
     q="What are 'reconstituted counts' in add-one smoothing, and what does the discount tell us?",
     a=r"""**Reconstituted counts** translate the smoothed probabilities back into counts, so we can see directly how much smoothing changed the data:

$$c^*(w_{n-1} w_n) = \frac{[C(w_{n-1} w_n) + 1] \times C(w_{n-1})}{C(w_{n-1}) + V}$$

This is the count that, with the original denominator $C(w_{n-1})$, would give the add-one probability.

**The discount** $d = c^* / c$ is the ratio of the new count to the old one. It shows how much mass each seen bigram lost to the unseen ones.

Examples from the Berkeley Restaurant corpus:

| Bigram | Raw count $c$ | Reconstituted $c^*$ | Discount $d$ |
|---|---|---|---|
| *want to* | 608 | 238 | 0.39 |
| *to spend* | 211 | 133 | 0.63 |
| *chinese food* | 82 | 8.2 | 0.10 |

**What this tells us:** add-one smoothing is far too aggressive. A frequent, reliable bigram like *want to* keeps only 39% of its count, and *chinese food* keeps only 10%, because the context *chinese* is rare (158 occurrences), so adding $V$ (about 1,400) to its denominator swamps it. The equivalent view in probabilities: $P(\text{to} \mid \text{want})$ falls from 0.66 to 0.26.

This is why add-one is not used for N-gram LMs, and why methods that discount less (interpolation, backoff) are preferred."""),

dict(kind="explanation", topic="Zero Probabilities and Sparsity", group="lm/eval/shakespeare-sparsity",
     pages="49",
     q="The slides say 99.96% of possible bigrams never appear in Shakespeare. What does that tell us about N-gram models?",
     a=r"""**The numbers:** the Shakespeare corpus has $N = 884{,}647$ tokens and a vocabulary of $V = 29{,}066$ word types. The number of **possible** bigrams is $V^2 \approx 844$ million, yet Shakespeare used only about **300,000** distinct bigram types. So

$$1 - \frac{300{,}000}{844{,}000{,}000} \approx 99.96\%$$

of the possible bigrams have a **zero** count.

**What it tells us:**

1. **Sparsity is the central problem of N-gram language modeling.** Most cells of the bigram table are 0, and many of those zeros are perfectly plausible word pairs that just did not happen to occur. With maximum likelihood estimates, they all get probability 0.
2. **It gets worse with N.** There are $V^3$ possible trigrams and $V^4$ possible 4-grams, while the corpus stays the same size. Almost every 4-gram context occurs once, with a single continuation.
3. **That is why high-order samples look like real Shakespeare.** Because each 4-gram context has only one continuation it has ever seen, sampling just walks through the original text. The model is **memorizing**, not generalizing.

**Consequence:** MLE N-gram tables must be combined with methods that generalize to unseen events: **smoothing**, **backoff** and **interpolation**. Later, neural models do this by sharing information between similar words through embeddings."""),

dict(kind="comparison", topic="Unknown Words", group="lm/eval/open-vs-closed-vocabulary",
     pages="74",
     q="What is the difference between closed-vocabulary and open-vocabulary language modeling, and how does the <UNK> token help?",
     a=r"""**Closed vocabulary:** we know all the words in advance. The vocabulary $V$ is fixed and the test set contains no new words. This is rare outside controlled tasks.

**Open vocabulary:** the test set can contain **out-of-vocabulary (OOV)** words never seen in training: new names, typos, rare words. This is the realistic case. An MLE model would give every OOV word probability 0, so any sentence containing one gets probability 0 and perplexity becomes undefined.

| | Closed vocabulary | Open vocabulary |
|---|---|---|
| Vocabulary | fixed, known in advance | new words can appear |
| OOV words at test time | none | yes |
| Needs special handling | no | yes: `<UNK>` |

**The `<UNK>` solution** treats "unknown word" as a word of its own:

1. **Fix a lexicon** $L$ of size $V$, for example the most frequent words in training.
2. **During text normalization,** replace every training word not in $L$ with `<UNK>`.
3. **Train normally:** `<UNK>` gets counts and N-gram probabilities like any other word, e.g. $P(\texttt{<UNK>} \mid \text{the})$.
4. **At test time,** map any word not in the training vocabulary to `<UNK>` and use its probabilities.

Now no test word has a zero unigram probability.

**Note:** perplexities are only comparable between models that use the same vocabulary, since mapping more words to `<UNK>` makes text artificially easier to predict."""),
]

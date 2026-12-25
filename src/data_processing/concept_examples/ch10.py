"""Chapter 10 (Large language models) concept examples."""

CHAPTER = 10
PREFIX = "CONCEPT-LLM"
SOURCE = "Chapter 10_Large Language Models (slides)"

TRAIN = [
("e", "What a large language model is", "llm/what-is-llm", "3-5",
 "What exactly is a large language model, and how does it relate to the N-gram language models we saw earlier?",
 r"""A **large language model (LLM)** is a language model **pretrained** on vast amounts of text, so that it learns knowledge about language and the world.

**Similar to an N-gram LM:**
- it assigns **probabilities to sequences** of words,
- it **generates text by sampling** possible next words.

**Different from an N-gram LM:**
- an N-gram LM is trained on **counts** computed from text,
- an LLM is trained by **learning to guess the next word** (gradient descent on a neural network, usually a transformer),
- it uses a very long context and represents words with embeddings, so it generalises to contexts it never saw.

**Why it matters:** even though it is pretrained **only to predict words**, training on a *lot* of text makes it learn a great deal of useful knowledge: grammar, word meaning, facts, and patterns of reasoning.

LLMs have been transformative for tasks that require generating text: machine translation, summarisation, question answering, chatbots. Together with code and image generation, this is the area called **generative AI**."""),

("e", "Tasks as word prediction", "llm/tasks-as-prediction", "7, 10-11",
 "How can tasks like sentiment analysis or question answering be turned into next-word prediction?",
 r"""**The big idea:** many tasks can be cast as **predicting words**. Write the task as a text prefix (a **prompt**) and look at what the model predicts next.

**Sentiment analysis.** Give the model:

> The sentiment of the sentence "I like Jackie Chan" is:

and compare
$P(\text{positive} \mid \text{prompt})$ with $P(\text{negative} \mid \text{prompt})$. The more probable word is the answer.

**Question answering.** Give the model:

> Q: Who wrote the book "The Origin of Species"? A:

The token *A:* signals that an answer comes next. Take the most probable next word, e.g. *Charles*, then **iterate**: compute $P(w \mid \text{prompt} + \text{Charles})$, giving *Darwin*, and so on.

**Why it works:** during pretraining the model has seen countless texts where such patterns are followed by the right kind of continuation. So the same model, with no task-specific training, can perform many tasks just by choosing the right prompt."""),

("e", "Conditional generation", "llm/conditional-generation", "8-9",
 "What is conditional generation and why are transformers so good at it?",
 r"""**Conditional generation** is the task of generating text **conditioned on an input piece of text**. The LLM receives a **prompt**, then continues generating **token by token**, each token conditioned on the prompt and everything generated so far.

**Example: text completion.** Given the prefix "So long and thanks for", the model generates a plausible continuation, e.g. "all the fish".

**What the model can see at each step:**
- the **priming context** (the prompt), and
- **all of its own previously generated outputs**,

as far as they fit in its context window.

**Why transformers are powerful here:** they have **long contexts**, many thousands of tokens, and self-attention lets each new token look **directly** at any earlier token. So the model can use the entire prompt (a long document, instructions, examples) plus its own output at every step. An RNN would have to squeeze all of this into one hidden state.

Almost every LLM application (chat, translation, summarisation, QA) is conditional generation with a different prompt."""),

("e", "Summarisation with tl;dr", "llm/tldr", "12-14",
 "How can an LLM summarise a text just by adding 'tl;dr' to the prompt?",
 r"""**tl;dr** means "too long; didn't read". People often write it, for example in informal emails or forum posts, just before giving a short summary.

**Method:**
1. Give the LLM the full text.
2. Append the token `tl;dr`.
3. Let the model generate the following words one by one (conditional generation).
4. Take the generated response as the summary.

**Why it works:** the token is frequent enough in the pretraining data that the model has seen many texts in which `tl;dr` is followed by a summary of what came before. So it interprets the token as an **implicit instruction**: "now summarise". Nobody trained it explicitly for summarisation.

**Example from the slides:** a long news article about Kyle Waring selling Boston snow online becomes: "Kyle Waring will ship you 6 pounds of Boston-area snow in an insulated Styrofoam box – enough for 10 to 15 snowballs, he says. But not if you live in New England or surrounding states."

This is an early example of **prompting**: steering a pretrained model by the form of its input."""),

("e", "Left-to-right (causal) generation", "llm/causal-generation", "15",
 "What do causal, autoregressive and left-to-right generation mean?",
 r"""They are three names for the same thing: generating text **one token at a time, each conditioned only on the tokens before it**.

- **Left-to-right:** the order of writing. For English this is left to right; for Arabic, the model predicts in reading order, right to left on the page.
- **Causal:** the prediction at position $t$ depends only on the **past** ($w_{<t}$), never on future tokens. In a transformer this is enforced by the causal attention mask.
- **Autoregressive:** each generated token is **fed back as input** for predicting the next one.

$$P(w_{1:n}) = \prod_{t=1}^{n} P(w_t \mid w_{<t})$$

**The alternative:** **masked language models** (like BERT, Chapter 11) are **non-causal**. They predict a word from both its past **and** future context. That is good for understanding a given text, but they cannot generate text left to right in the same natural way.

GPT-style LLMs are causal models, which is why they are used for generation."""),

("e", "Decoding", "llm/decoding", "18",
 "What is decoding in LLM generation?",
 r"""**Decoding** is the task of **choosing the next word to generate**, based on the context and the probabilities the model assigns to the possible words.

At each step the model outputs a distribution $P(w \mid w_{<t})$ over the whole vocabulary. Decoding decides which token to actually emit. The chosen token is appended to the context, and the process repeats until an end-of-sequence token or a length limit.

**Main decoding methods:**
- **Greedy decoding:** always pick the most probable word.
- **Beam search:** keep several candidate sequences and pick the best overall; works well for machine translation.
- **Sampling:** pick a random word **according to its probability**, conditioned on the previous choices. This is the **most common** method for LLMs.
- **Variants of sampling** that control the trade-off between quality and diversity: **top-k**, **top-p (nucleus)** and **temperature** sampling.

The same model can produce very different text depending on the decoding method, so it is as much part of the system as the model's weights."""),

("c", "Greedy decoding vs sampling", "llm/greedy-vs-sampling", "17-19",
 "Why aren't LLMs used with greedy decoding? How does sampling differ?",
 r"""**Greedy decoding** always generates the single most likely word:

$$\hat{w}_t = \operatorname{argmax}_{w \in V} P(w \mid w_{<t})$$

It makes a **locally optimal** choice at each step.

**Problems:**
- The chosen words are extremely predictable, so the text is **generic and often repetitive** (models can get stuck in loops).
- It is **deterministic**: the same prompt always gives exactly the same string.
- Locally best choices don't guarantee the best sequence overall.

**Random sampling** picks the next word **at random according to its probability**:

```
i <- 1
w_i ~ p(w)
while w_i != EOS:
    i <- i + 1
    w_i ~ p(w_i | w_<i)
```

($x \sim p(x)$ means "choose $x$ by sampling from $p(x)$").

| | Greedy | Sampling |
|---|---|---|
| Output | deterministic | varies between runs |
| Text | safe but bland, repetitive | more diverse and natural |
| Risk | loops | occasional odd words |

In practice, LLMs use **sampling** (with refinements). **Beam search**, an extension of greedy decoding, is still used where one correct output is expected, as in MT."""),

("e", "The problem with pure random sampling", "llm/random-sampling-tail", "20",
 "If random sampling mostly picks sensible words, why does it sometimes produce weird sentences?",
 r"""Random sampling picks each word with exactly the probability the model assigns to it. Mostly, that means **sensible, high-probability words**.

**The problem is the long tail.** The vocabulary has tens of thousands of tokens. Most of them have **tiny probabilities** in any given context, but there are **so many** of them that, **added up**, they form a **large portion** of the distribution.

**Example:** suppose the 10 sensible continuations share 80% of the probability, and 49,990 odd tokens share the remaining 20%, each with a negligible probability. At every step there is a 20% chance of picking *some* odd token. Over a 50-token generation, odd words are almost certain to appear.

Once an odd word is generated, it becomes part of the context, and the rest of the text may go off track.

**The fix:** **truncate or reshape** the distribution before sampling, so that the tail can't be picked:
- **top-k:** keep only the $k$ most probable words,
- **top-p:** keep the smallest set covering probability $p$,
- **temperature:** make the distribution sharper."""),

("c", "Quality vs diversity in sampling", "llm/quality-vs-diversity", "21",
 "In LLM sampling, what is the trade-off between quality and diversity?",
 r"""Sampling methods differ in which part of the distribution they favour.

**Emphasising high-probability words:**
- **more quality:** more accurate, coherent and factual text,
- **less diversity:** boring, repetitive, predictable.

**Emphasising middle-probability words:**
- **more diversity:** more creative and varied text,
- **less quality:** less factual, possibly incoherent.

| Setting | Quality | Diversity | Good for |
|---|---|---|---|
| Greedy / low temperature / small $k$ or $p$ | high | low | factual QA, code, extraction |
| Moderate settings | balanced | balanced | general chat |
| High temperature / large $k$ or $p$ | lower | high | brainstorming, fiction |

Top-k, top-p and temperature sampling are all ways to **move along this trade-off**: they remove or down-weight the long tail of unlikely words (which hurts quality) while still allowing some randomness (which gives diversity).

There is no single best setting: it depends on the task."""),

("e", "Top-k sampling", "llm/top-k", "22",
 "How does top-k sampling work?",
 r"""**Top-k sampling** is a simple generalisation of greedy decoding.

1. Choose the number of words $k$.
2. For each word in the vocabulary, use the LM to compute its probability given the context, $p(w_t \mid w_{<t})$.
3. **Sort** the words by probability and **keep only the top $k$**.
4. **Renormalise** the probabilities of these $k$ words so they sum to 1.
5. **Randomly sample** a word from these $k$ words according to the renormalised probabilities.

**Special case:** $k = 1$ is **greedy decoding**.

**Example:** with $k = 3$ and top probabilities *the* 0.4, *a* 0.3, *his* 0.1 (total 0.8), renormalising gives 0.5, 0.375 and 0.125. Every other word gets probability 0.

**Effect:** the long tail of unlikely words is cut off, so the text stays sensible, while sampling among the top $k$ keeps some diversity.

**Weakness:** $k$ is **fixed**. When the distribution is very flat, $k$ words may cover only a little of the probability mass; when it is very peaked, $k$ may include implausible words. Top-p sampling addresses this."""),

("c", "Top-k vs top-p (nucleus) sampling", "llm/top-k-vs-top-p", "22-23",
 "What is the difference between top-k sampling and top-p (nucleus) sampling?",
 r"""**Top-k:** keep a **fixed number** of words, the $k$ most probable, then renormalise and sample.

**Top-p (nucleus):** keep a **fixed share of the probability mass**. The top-p vocabulary $V^{(p)}$ is the **smallest set of words** such that

$$\sum_{w \in V^{(p)}} P(w \mid w_{<t}) \ge p$$

then renormalise and sample from it.

**Why top-p:** with a fixed $k$, the amount of probability covered varies a lot between contexts.

- **Peaked distribution** ("The capital of France is ..."): one word has 0.95. Top-k with $k = 10$ still lets 9 poor candidates in. Top-p with $p = 0.9$ keeps only the one good word.
- **Flat distribution** ("My favourite food is ..."): many words are plausible. Top-k with $k = 10$ cuts off good options. Top-p keeps as many words as needed to reach 90%.

| | Top-k | Top-p |
|---|---|---|
| Kept set size | always $k$ | adapts to the context |
| Parameter | number of words | probability mass |
| Typical values | 40-50 | 0.9-0.95 |

Top-p usually gives better results, and is often combined with temperature."""),

("e", "Temperature sampling", "llm/temperature", "24-27",
 "How does temperature sampling work, and why does a low temperature make the output more predictable?",
 r"""Instead of truncating the distribution, **reshape** it: divide the logits $\mathbf{u}$ by a temperature $\tau$ before the softmax.

$$\mathbf{y} = \text{softmax}(\mathbf{u} / \tau)$$

**Why it works (low temperature, $\tau < 1$):**
- Dividing by $\tau < 1$ makes the scores **larger** and the differences between them bigger.
- Softmax pushes high values towards 1 and low values towards 0, so larger inputs make the distribution **more peaked**: high-probability words get higher, rare words lower.
- As $\tau \to 0$, the probability of the most likely word approaches 1: sampling becomes **greedy**.
- At $\tau = 1$, the distribution is unchanged.

**Example:** logits $[2, 1, 0]$. With $\tau = 1$: probabilities $[0.67, 0.24, 0.09]$. With $\tau = 0.5$ (logits $[4, 2, 0]$): $[0.87, 0.12, 0.02]$.

**High temperature** ($\tau > 1$) does the opposite: it flattens the distribution and increases diversity.

**Name:** from thermodynamics: a hot system explores many states, a cold one settles into the low-energy (better) states.

**In practice:** $\tau$ is a single fixed value applied to all logits, chosen by tuning for the desired level of diversity and creativity."""),

("e", "Pretraining", "llm/pretraining", "29-30",
 "What does pretraining mean for an LLM, and why is it called self-supervised?",
 r"""**The big idea** behind LLM performance:
1. First **pretrain** a transformer on **enormous amounts of text**.
2. Then **apply it to new tasks** (by prompting or further training).

**The pretraining algorithm is simply next-word prediction:**
1. Take a corpus of text.
2. At each time step $t$:
   - ask the model to **predict the next word**,
   - train it with **gradient descent** to minimise the error in this prediction.

**Self-supervised:** no special gold labels need to be added. The **natural sequence of words is its own supervision**: the correct answer at position $t$ is simply the word at $t+1$. So any raw text can be used, and the amount of training data is limited only by how much text exists.

**Loss:** **cross-entropy**, i.e. the model is trained to minimise the error in predicting the true next word.

**What it learns:** to predict text well, the model must learn grammar, word meaning, facts about the world, and some reasoning patterns. That knowledge is then reused for downstream tasks."""),

("e", "Cross-entropy loss for language modelling", "llm/lm-cross-entropy", "31",
 "What is the cross-entropy loss used to train language models, and why does it reduce to minus the log probability of the correct word?",
 r"""Cross-entropy measures the difference between the **correct** distribution $\mathbf{y}_t$ and the **predicted** distribution $\hat{\mathbf{y}}_t$ over the vocabulary:

$$L_{CE} = -\sum_{w \in V} \mathbf{y}_t[w] \log \hat{\mathbf{y}}_t[w]$$

(The slide writes $\hat{\mathbf{y}}_t[w]$ in both places; the first factor must be the **true** distribution $\mathbf{y}_t$, otherwise the formula would be the entropy of the prediction, which ignores the correct word.)

**The correct distribution is one-hot:** it "knows" the next word, so it is 1 for the actual next word $w_{t+1}$ and 0 for all others.

So every term of the sum is multiplied by 0 except one, and

$$L_{CE}(\hat{\mathbf{y}}_t, \mathbf{y}_t) = -\log \hat{\mathbf{y}}_t[w_{t+1}]$$

the **negative log probability** the model assigns to the correct next word.

**Examples:** probability 0.9 for the right word gives loss 0.105; probability 0.01 gives 4.6.

The loss for a sequence is the **average** of these per-token losses. Minimising it maximises the probability of the training text."""),

("e", "Teacher forcing in transformer LM training", "llm/teacher-forcing", "32-33",
 "How is a transformer language model trained on a sequence, step by step?",
 r"""**Teacher forcing:**
- At each token position $t$, the model sees the **correct** tokens $w_{1:t}$ and computes the loss $-\log P(w_{t+1})$ for the true next token.
- At position $t+1$, we **ignore what the model predicted** for $w_{t+1}$. We add the **correct** word $w_{t+1}$ to the context and move on.

**Loss for a sequence:** the probability assigned to the correct word at each position gives a cross-entropy loss per item; the loss for the whole training sequence is the **average** over all positions.

**Update:** the network weights are adjusted by gradient descent to minimise this average loss.

**Transformers make this efficient:** thanks to the **causal mask**, the predictions for **all positions** of a sequence are computed **in parallel** in one forward pass. Position $t$ only sees $w_{1:t}$, so this is equivalent to processing the sequence left to right, but far faster than an RNN, which must go step by step.

At generation time there is no gold text, so the model's own outputs are fed back instead."""),

("e", "Filling the context window during LLM training", "llm/training-setup", "34-35",
 "How are long documents and batches handled when training large language models?",
 r"""**Filling the context window:** large models are generally trained with the **full context window filled with text**, e.g. 4,096 tokens or 8,192 tokens (Llama 3).

**Packing:** if documents are **shorter** than the window, **several documents are packed** into one window, separated by a special **end-of-text** token. No positions are wasted on padding.

**Very large batches:** the batch size for gradient descent is usually huge. The largest GPT-3 model used a batch of **3.2 million tokens**. Large batches give stable gradient estimates and use hardware efficiently.

**Parallel and distributed computation:**
- **Within sequences** (intra-sequence): e.g. attention heads and all positions computed in parallel.
- **Across sequences** (inter-sequence): different sequences of the batch processed in parallel on many GPUs or TPUs.
- Resources take turns processing different parts of the batch (time-sharing).

Parallelism and distributed processing are what make training such large models on such large datasets possible at all."""),

("e", "Pretraining data for LLMs", "llm/pretraining-data", "37-38",
 "What data are LLMs pretrained on?",
 r"""LLMs are mainly trained on **text scraped from the web**, augmented with **more carefully curated** data.

**Common Crawl:** snapshots of the entire web, produced by the non-profit Common Crawl, with **billions of pages**. Various cleaned versions exist:
- **C4 (Colossal Clean Crawled Corpus):** 156 billion tokens of English, **filtered**: deduplicated, with non-natural language such as code removed, and sentences with words from an offensive blocklist removed. Its content is largely patent documents, Wikipedia and news sites.

**Curated corpora:**
- **The Pile:** a pretraining corpus combining many sources (academic, web, books, code, dialogue...).
- **Dolma:** a larger **open** English corpus built with public tools: **three trillion tokens** of web text, academic papers, code, books, encyclopedic material and social media.

**Why the mix matters:** what the model learns depends directly on what it reads. Code makes it better at programming, academic papers at technical writing, and so on. The composition also determines whose language and views are represented, which links to issues of bias, copyright and privacy."""),

("e", "Filtering pretraining data for quality and safety", "llm/data-filtering", "39",
 "How is pretraining data filtered for quality and safety, and what can go wrong?",
 r"""**Quality filtering** (quality is subjective):
- **Quality classifiers** assign a score to each document; low-scoring documents are removed.
- Remove unwanted material such as **personally identifiable information (PII)** and adult content.
- **Deduplicate** at many levels: URLs, documents, even individual lines.
- Quality filtering usually **improves** LM performance.

**Safety filtering** (safety is also subjective):
- **Toxicity detection** is used to remove toxic text, with **mixed results**.

**What can go wrong:**
- Toxicity classifiers can **mistakenly flag text written in dialects** such as African American English, so those varieties end up **under-represented** in the training data, and the model handles them worse.
- **LMs trained on toxicity-filtered content are worse at detecting toxicity**, because they have seen less of it.
- "Quality" classifiers trained on, say, Wikipedia-like text may favour one style or community's writing over others.

So filtering involves trade-offs: cleaner data can mean a less representative model."""),

("e", "Legal and ethical problems with web-scraped data", "llm/scraping-problems", "40",
 "What are the problems with scraping training data from the web?",
 r"""**Copyright:**
- Much of the text in these datasets is **copyrighted**, e.g. fiction and non-fiction books and news articles.
- It is unclear whether the US **fair use** doctrine (which allows copyrighted content to be used for *transformative* purposes) covers LLM training.
- An open legal question: LLMs can generate text that **competes with the market** for the very texts they were trained on. Several lawsuits by authors and newspapers address this.

**Data consent:**
- Website owners can indicate that they **don't want their site crawled**, and recently more sites do so. Respecting this reduces available data; ignoring it raises ethical issues.

**Privacy:**
- Web pages can contain **private information**: addresses, phone numbers, IP addresses.
- Filters usually try to remove sites with lots of private data, but some always remains, and models can memorise and **leak** it.

These issues affect what data can legitimately be used and are why documentation of training data (like corpus datasheets) matters."""),

("e", "Finetuning and post-training", "llm/finetuning", "42-44",
 "What is finetuning, and what is continued pretraining?",
 r"""**Problem:** what if the LLM must work well on a **domain it didn't see much in pretraining**: a specific medical or legal domain, or a language that was rare in the pretraining data?

**Finetuning:** take a **fully pretrained** model and run **additional training passes on new data**.

**Type 1: continued pretraining.**
- Further train **all the parameters** of the model on the new data,
- with the **same method** (next-word prediction) and the **same loss** (cross-entropy) as pretraining,
- as if the new data were simply the **tail end** of the pretraining data.

The course covers four kinds of finetuning: continued pretraining and parameter-efficient finetuning (this chapter), and two more in later chapters (task-specific finetuning of masked LMs, and instruction tuning / alignment).

**Post-training:** everything that happens **after** pretraining is often lumped together under this name.

**Practical access:** finetuning needs the **pretrained weights**. Libraries such as **Hugging Face Transformers** let you load models like BERT or GPT-2 with one call and continue training them on your own data."""),

("e", "Perplexity for evaluating LLMs", "llm/perplexity", "48-49",
 "How is perplexity used to evaluate large language models, and what is its main caveat?",
 r"""**Perplexity** measures how well the LM predicts **unseen text**, exactly as for N-gram models. For a test set of $n$ tokens:

$$\text{Perplexity}_\theta(w_{1:n}) = P_\theta(w_{1:n})^{-\frac{1}{n}} = \sqrt[n]{\frac{1}{P_\theta(w_{1:n})}}$$

It is the **inverse probability** of the test set, **normalised by its length**.

**Interpretation:**
- the higher the probability of the word sequence, the **lower** the perplexity,
- so **lower perplexity = better model**,
- minimising perplexity is the same as maximising probability (and as minimising average cross-entropy: perplexity $= e^{\text{average CE}}$ with natural logs).

**Caveat:** perplexity is **sensitive to length and tokenisation**. A model that splits text into more, smaller tokens has a different $n$ and different per-token probabilities. So perplexity is best used to compare LMs that use the **same tokenizer**.

It measures language-modelling quality only; performance on downstream tasks (MT, summarisation, QA) needs task-specific metrics."""),

("e", "Other factors in evaluating LLMs", "llm/other-evaluation", "50",
 "Besides perplexity and task accuracy, what other factors should be considered when evaluating LLMs?",
 r"""**Task performance:** perplexity is useful, but we also need accuracy metrics for the **downstream tasks** the model is applied to: machine translation, summarisation, question answering, speech recognition, dialogue.

**Other factors:**

- **Size:** big models need many GPUs and a lot of time to train, and lots of memory to store and run. A smaller model that is nearly as good may be the better choice in practice (cost, latency, running on a laptop or phone).
- **Energy usage:** training and running models consumes energy, measurable in kWh or **kilograms of CO₂ emitted**. This is an environmental cost to report and weigh.
- **Fairness:** benchmarks measure **gendered and racial stereotypes** in model outputs, and **decreased performance** on language from or about particular groups.

So evaluating an LLM is not only "how accurate is it?" but also "what does it cost to build and run?" and "who does it work well for, and who might it harm?"."""),

("e", "Scaling laws", "llm/scaling-laws", "52-54",
 "What are scaling laws for large language models?",
 r"""LLM performance depends mainly on **three factors**:

1. **Model size $N$:** number of parameters, not counting embeddings.
2. **Dataset size $D$:** amount of training data (e.g. Llama 3.1 405B: over 15 trillion tokens).
3. **Compute $C$:** amount of computation for training, in FLOPs (often expressed in petaflop-days).

A model can be improved by adding parameters, more data, or more training. **Scaling laws** (Kaplan et al., 2020) state that the loss follows a **power law** in each factor when the other two are not limiting:

$$L(N) = \left(\frac{N_c}{N}\right)^{\alpha_N}, \qquad L(D) = \left(\frac{D_c}{D}\right)^{\alpha_D}, \qquad L(C) = \left(\frac{C_c}{C}\right)^{\alpha_C}$$

In the initial experiments, $\alpha_N = 0.076$, $\alpha_D = 0.095$ and $\alpha_C = 0.050$. The constants depend on the architecture, tokenisation and vocabulary.

**Use:** scaling laws let developers **predict** early in training what loss they would reach with more data or a bigger model, and so decide how to spend a compute budget.

**Implication:** a power law means **diminishing returns**: each constant improvement in loss needs a multiplicative increase in size, data or compute."""),

("e", "Estimating the number of parameters", "llm/parameter-estimate", "55",
 "How can we estimate the number of non-embedding parameters of a transformer, for example GPT-3?",
 r"""Ignoring biases:

$$N \approx 2\, d\, n_{layer}\, (2 d_{attn} + d_{ff})$$

where $d$ is the model dimension, $d_{attn}$ the size of the self-attention layer, $d_{ff}$ the size of the feedforward layer, and $n_{layer}$ the number of layers.

**Where it comes from (per layer):**
- attention: $W^Q, W^K, W^V, W^O$, each $d \times d_{attn}$: $4 d\, d_{attn}$,
- feedforward: $W_1$ and $W_2$: $2 d\, d_{ff}$.

**With the usual choice** $d_{attn} = d$ and $d_{ff} = 4d$:

$$N \approx 2 d\, n_{layer}(2d + 4d) = 12\, n_{layer}\, d^2$$

**GPT-3:** $n_{layer} = 96$, $d = 12{,}288$:

$$N \approx 12 \times 96 \times 12{,}288^2 \approx 1.74 \times 10^{11} \approx 175 \text{ billion}$$

which matches its official size.

**Note:** embeddings are excluded because the scaling laws are stated in terms of non-embedding parameters. Doubling $d$ quadruples $N$; doubling the number of layers only doubles it."""),

("e", "Parameter-efficient finetuning", "llm/peft", "56",
 "Why is ordinary finetuning a problem for huge LLMs, and what is parameter-efficient finetuning?",
 r"""**The problem with full finetuning of huge LLMs:**
- an **enormous number of parameters** to update (billions),
- each gradient step must **backpropagate through many huge layers**,
- it is **expensive in processing power, memory and time**: gradients and optimiser state must be stored for every parameter, often several times the model's own size.

**Parameter-efficient finetuning (PEFT):** efficiently select a **subset of parameters** to update when finetuning:
- **freeze** most of the parameters (don't change them),
- update only a **particular small subset**, or a small number of **new** parameters added to the model.

**Benefits:**
- much less memory and compute, so large models can be adapted on modest hardware,
- the frozen base model can be **shared**, with a small set of task-specific parameters stored per task,
- less risk of overwriting the general knowledge learned in pretraining.

The best-known PEFT method is **LoRA** (low-rank adaptation). QLoRA, which combines LoRA with a quantised base model, is what makes finetuning multi-billion-parameter models feasible on a single GPU."""),

("e", "LoRA", "llm/lora", "57-59",
 "How does LoRA (low-rank adaptation) work?",
 r"""**Intuition:** transformers contain many large dense matrices used in multiplications, like $W^Q$, $W^K$, $W^V$, $W^O$. Instead of updating them during finetuning, **freeze them** and **train a low-rank update** with far fewer parameters.

**Setup:** a matrix $W$ of shape $[d \times d_k]$. Full finetuning would learn an update $\Delta W$ of the same shape.

**LoRA:** keep $W$ **frozen** and represent the update as a product of two small matrices:
- $A$ of shape $[d \times r]$,
- $B$ of shape $[r \times d_k]$,
- with a very small rank $r$ (e.g. 1, 2, 4, 8, 16).

During finetuning, **only $A$ and $B$ are trained**. The adapted weight is $W + AB$. (The slide writes $W + BA$, but with these shapes only $AB$ has shape $[d \times d_k]$, matching its forward-pass formula.)

**Forward pass:** instead of $\mathbf{h} = \mathbf{x}W$,

$$\mathbf{h} = \mathbf{x}W + \mathbf{x}AB$$

**Why it works:** the change needed to adapt a model to a new task tends to be **low-rank**: it lies in a few directions.

**Result:** much lower compute and memory cost. After training, $AB$ can be merged into $W$, so there is no extra cost at inference."""),

("c", "Full finetuning vs LoRA", "llm/full-vs-lora", "56-60",
 "Compare full finetuning and LoRA, with the numbers from the slides' example.",
 r"""**Example:** $d_{model} = 512$, $d_k = d_v = 64$, rank $r = 8$.

**Full finetuning of $W^Q$** (shape $512 \times 64$): $512 \times 64 = 32{,}768$ trainable parameters.

**LoRA for $W^Q$:**
- $A_Q$: $512 \times 8 = 4{,}096$
- $B_Q$: $8 \times 64 = 512$
- total $4{,}608$ trainable parameters, about **14%** of the full matrix.

The same applies to $W^K$ and $W^V$. For larger models the savings are much bigger: for a $4096 \times 4096$ matrix with $r = 8$, LoRA trains $65{,}536$ parameters instead of about 16.8 million (0.4%).

| | Full finetuning | LoRA |
|---|---|---|
| Trainable parameters | all | only $A$ and $B$ |
| Pretrained weights | changed | **frozen** |
| Memory for gradients and optimiser | for the whole model | for the small matrices |
| Storage per task | a full copy of the model | a few MB of adapters |
| Inference cost | normal | normal (after merging $AB$ into $W$) |
| Quality | the reference | usually close to it |

This is the approach used in our project's QLoRA training pipeline."""),

("e", "Hallucination", "llm/hallucination", "62",
 "What is hallucination in LLMs and why does it happen?",
 r"""**Hallucination:** an LLM produces text that is **fluent and confident but false**: invented facts, citations, quotes or policies.

**Examples from the slides:**
- **Air Canada** lost a court case after its chatbot **invented a refund policy** for a customer. The airline argued the chatbot itself was liable; the court disagreed.
- People have little protection when an AI **creates and spreads falsehoods about them**.

**Why it happens:** an LLM is trained to produce **probable continuations** of text, not **true** ones. It has no built-in check against a source of facts:
- when it lacks the information, the most "plausible-sounding" continuation may be made up,
- its knowledge is frozen at training time and may be outdated,
- decoding with sampling can pick a wrong but plausible token, after which the model keeps going consistently with it.

**Mitigation:** **retrieval-augmented generation (RAG)**, covered later in the course: retrieve relevant documents and condition the answer on them, so the model can ground its claims and cite sources. Our project's tutor uses this approach."""),

("e", "Toxicity and bias in LLMs", "llm/toxicity-bias", "63-64",
 "What harms related to toxicity and bias can LLMs cause?",
 r"""**Toxicity and abuse:**
- LLMs can generate **toxic language even from completely non-toxic prompts** (e.g. early Bing chat threatening users).
- They can produce **stereotypes and negative attitudes** about demographic groups.
- Cleaning this up has a human cost: contractors in Kenya reported being **traumatised** by screening descriptions of violence and abuse for ChatGPT's development.
- Developers are now much more careful, but the problem is not solved.

**Bias:**
- Training data is **disproportionately written by authors from the US and developed countries**, so other cultures, languages and viewpoints are under-represented.
- LLMs can **amplify** demographic and other biases in their training data:
  - **gender bias** (e.g. associating professions with genders),
  - **bias against ethnic groups**.

**Why it matters:** LLMs are deployed widely, in education, hiring, customer service. Biased or toxic outputs at that scale can reinforce stereotypes and treat groups unfairly. This is why fairness benchmarks are part of LLM evaluation."""),

("c", "Continued pretraining vs parameter-efficient finetuning", "llm/continued-pretraining-vs-peft", "43-44, 56-59",
 "What is the difference between continued pretraining and parameter-efficient finetuning such as LoRA?",
 r"""Both adapt a pretrained LLM to new data. They differ in **which parameters change** and what it costs.

**Continued pretraining**
- Further trains **all the parameters** of the model.
- Uses the **same objective** as pretraining: next-word prediction with cross-entropy, as if the new data were the tail end of the pretraining corpus.
- Good for teaching the model a **new domain or language** in depth (medical or legal text, a language rare in pretraining).
- **Expensive:** gradients and optimiser states for billions of parameters, many GPUs; each adapted model is a full copy.
- Risk of **forgetting** some general knowledge.

**Parameter-efficient finetuning (PEFT), e.g. LoRA**
- **Freezes** almost all parameters; trains only a **small subset** or a few **new** parameters.
- LoRA: for a weight matrix $W$ ($d \times d_k$), learn $A$ ($d \times r$) and $B$ ($r \times d_k$) with small $r$; the adapted weight is $W + AB$.
- Can use any objective, often task data (e.g. instruction-answer pairs).
- **Cheap:** a tiny fraction of the trainable parameters; feasible on one GPU (especially with QLoRA); small adapters stored per task.
- Changes are low-rank, so it is less suited to absorbing very large amounts of new knowledge.

| | Continued pretraining | LoRA / PEFT |
|---|---|---|
| Trainable parameters | all | a small fraction |
| Memory and compute | very high | low |
| Storage per adaptation | full model | small adapter |
| Typical use | new domain / language | task or style adaptation |"""),

("c", "Perplexity vs downstream evaluation", "llm/perplexity-vs-task-eval", "48-50",
 "Why isn't perplexity enough to evaluate an LLM, and how does it compare with task-based evaluation?",
 r"""**Perplexity**
- Measures how well the model **predicts held-out text**: $PP = P(w_{1:n})^{-1/n}$, lower is better.
- **Intrinsic:** needs only raw text, no labels; cheap to compute; useful during training and for comparing language models.
- **Limits:**
  - depends on the **tokeniser** and length normalisation, so it is only comparable between models with the **same tokeniser**;
  - it says nothing directly about whether the model can **translate, summarise, answer questions** or follow instructions;
  - a model can predict typical web text well and still hallucinate facts or behave unhelpfully.

**Downstream (task-based) evaluation**
- Measures performance on the **tasks the model is used for**: MT, summarisation, question answering (exact match, F1, MMLU accuracy), dialogue.
- **Extrinsic:** closer to what users care about; comparable across models with different tokenisers.
- Needs **labelled benchmarks**; scores can be inflated if test items leaked into pretraining data.

| | Perplexity | Task metrics |
|---|---|---|
| Type | intrinsic | extrinsic |
| Needs labels | no | yes |
| Comparable across tokenisers | no | yes |
| Reflects usefulness | indirectly | directly |

**Beyond accuracy:** the slides add **size**, **energy use** (kWh, kg of CO₂) and **fairness** (stereotypes, performance gaps between groups) as factors for judging an LLM."""),

]

EVAL = [
("e", "LLMs and privacy", "llm/privacy-leakage", "65",
 "How can a large language model leak private information?",
 r"""**LLMs can memorise and reproduce parts of their training data.** An adversary can craft prompts that make the model **extract training text**, including a person's **name, phone number, email address or home address**. One news report was titled "How Strangers Got My Email Address From ChatGPT's Model".

**Why it happens:**
- web-scraped pretraining data contains personal information despite filtering,
- large models can memorise rare sequences they saw, especially ones that appear several times,
- generation can reproduce those sequences verbatim when prompted with the right prefix.

**Even more serious:** when an LLM is trained or finetuned on **extremely sensitive private datasets**, such as **electronic health records**, leaked text could reveal medical information about real patients.

**Mitigations:**
- filter PII from training data and **deduplicate** (memorisation is strongest for repeated text),
- techniques like differential privacy during training,
- output filters that block personal data,
- careful governance of what data is used for finetuning.

For our project, this is a reason to keep real student data (like the pilot study results) out of training data unless it is anonymised."""),

("e", "Copyright and misinformation risks", "llm/copyright-misinformation", "66-67",
 "What are the copyright and misinformation concerns around LLMs?",
 r"""**Copyright:**
- LLMs are trained on large amounts of **copyrighted text**: novels, non-fiction books, newspaper articles.
- **Lawsuits:** authors sued OpenAI claiming mass infringement of hundreds of thousands of novels; **The New York Times** sued OpenAI and Microsoft, arguing that millions of its articles were used to train chatbots that **now compete with it**. Courts have so far dismissed some claims and allowed others to continue.
- The key open question is whether training is a **transformative fair use**, and what happens when a model can reproduce or substitute for the original works.

**Misinformation:**
- LLMs can be used by **malicious actors** to generate text for:
  - **misinformation** (e.g. false and misleading information about elections),
  - **phishing**,
  - other socially harmful activities such as **extremist propaganda**.
- LLMs make such text **cheap, fluent and produced at scale**, and also personalised.
- Even without malicious users, chatbots have generated **false information** on topics like elections (a hallucination problem).

Both issues show that LLM harms come not only from model errors but also from **how the models are built** (data) and **how they are used**."""),

("c", "Continued pretraining vs prompting", "llm/finetune-vs-prompt", "10-13, 44",
 "When should I adapt an LLM with continued pretraining instead of just prompting it?",
 r"""**Prompting** (no training)
- Frame the task as a text prefix: "The sentiment of ... is:", "Q: ... A:", or text + "tl;dr".
- **No weights change**; works immediately with any pretrained model.
- Limited by what the model already knows and by the context window.
- Best when the task is general and the model already handles the domain well.

**Continued pretraining** (finetuning type 1)
- Further train **all parameters** on new domain text with the **same next-word objective** and cross-entropy loss.
- Teaches the model **new knowledge or language**: a specialised medical or legal domain, or a language that was rare in pretraining.
- Costs compute and memory, needs a good amount of in-domain text, and risks **forgetting** some general knowledge.

| | Prompting | Continued pretraining |
|---|---|---|
| Changes weights | no | yes, all of them |
| Needs | a good prompt | a domain corpus and GPUs |
| Adds new knowledge | no (only what fits in the prompt) | yes |
| Cost | inference only | training |

**Middle ground:** **parameter-efficient finetuning** such as LoRA, which adapts the model with a small fraction of trainable parameters, and **retrieval** (RAG), which adds knowledge through the prompt at inference time."""),

("e", "Temperature: a numeric example", "llm/temperature-example", "25-26",
 "Given logits [3, 1, 0], what are the probabilities at temperature 1, 0.5 and 2?",
 r"""$$\mathbf{y} = \text{softmax}(\mathbf{u}/\tau)$$

**$\tau = 1$:** logits $[3, 1, 0]$.
$e^3 = 20.09$, $e^1 = 2.72$, $e^0 = 1$, sum $= 23.81$.
Probabilities $\approx [0.84, 0.11, 0.04]$.

**$\tau = 0.5$:** logits become $[6, 2, 0]$.
$e^6 = 403.4$, $e^2 = 7.39$, $e^0 = 1$, sum $= 411.8$.
Probabilities $\approx [0.98, 0.018, 0.002]$.

**$\tau = 2$:** logits become $[1.5, 0.5, 0]$.
$e^{1.5} = 4.48$, $e^{0.5} = 1.65$, $e^0 = 1$, sum $= 7.13$.
Probabilities $\approx [0.63, 0.23, 0.14]$.

| $\tau$ | top word | second | third |
|---|---|---|---|
| 0.5 | 0.98 | 0.018 | 0.002 |
| 1 | 0.84 | 0.11 | 0.04 |
| 2 | 0.63 | 0.23 | 0.14 |

**Observations:**
- Lower temperature makes the distribution **sharper**, approaching greedy decoding.
- Higher temperature makes it **flatter**, so less likely words are sampled more often: more diverse, but riskier.
- The **ranking never changes**; only the gaps between the probabilities do."""),

("c", "Scaling model size vs scaling data", "llm/size-vs-data", "52-55",
 "With a fixed compute budget, should we train a bigger model or train on more data?",
 r"""**The scaling laws** say loss falls as a **power law** in model size $N$, data size $D$ and compute $C$. With a fixed compute budget, roughly $C \propto N \times D$ (each training token costs work proportional to the number of parameters), so **making the model bigger means training it on fewer tokens**, and vice versa.

**Bigger model, less data**
- More capacity to store knowledge and patterns.
- But an under-trained large model wastes its capacity: it hasn't seen enough text to fill it.

**Smaller model, more data**
- Each parameter is better trained.
- Cheaper and faster to **run** afterwards, which matters because inference is paid for every query.
- But a model that is too small hits a capacity ceiling.

**What practice has shown:** the early scaling-law work (Kaplan et al., 2020) favoured growing models faster than data. Later work found that many large models were **under-trained**, and that compute-optimal training uses **many more tokens per parameter**. Recent models follow this: Llama 3.1 405B was trained on over 15 trillion tokens, and smaller Llama models were trained on similarly huge amounts of data.

**Rule of thumb:** balance both, and lean towards more data if the model will be used heavily, since a smaller model is cheaper to serve."""),
]

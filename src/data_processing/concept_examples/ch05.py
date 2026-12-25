"""Chapter 5 (Logistic regression) concept examples."""

CHAPTER = 5
PREFIX = "CONCEPT-LR"
SOURCE = "Chapter 05_Logistic Regression (slides)"

TRAIN = [
("c", "Generative vs discriminative classifiers", "lr/generative-vs-discriminative", "4-8",
 "What's the difference between a generative classifier like Naive Bayes and a discriminative one like logistic regression?",
 r"""The slides use the example of telling **cat images from dog images**.

**Generative classifier (Naive Bayes):**
- Builds a **model of what each class looks like**: a cat model that knows about whiskers, ears, eyes, and assigns any image a probability ("how cat-y is this?"). Then a separate dog model.
- To classify, **run both models** and see which one fits the new image better.
- Formally: $\hat{c} = \operatorname{argmax}_c P(d \mid c)\, P(c)$, likelihood times prior.

**Discriminative classifier (logistic regression):**
- Doesn't model what cats or dogs look like. It **just tries to distinguish them**.
- If all dog images happen to have collars, it may learn "collar means dog" and ignore everything else.
- Formally: $\hat{c} = \operatorname{argmax}_c P(c \mid d)$, computed directly.

| | Generative | Discriminative |
|---|---|---|
| Models | how the data is produced | the boundary between classes |
| Correlated features | double-counts them (independence assumption) | handles them: weights adjust |
| Small data | often better | needs more data |

Logistic regression is a baseline tool for classification and the **foundation of neural networks**."""),

("e", "Components of a probabilistic classifier", "lr/four-components", "9-10",
 "What are the components of a probabilistic machine learning classifier like logistic regression?",
 r"""Given $m$ training pairs $(x^{(i)}, y^{(i)})$, there are **four components**:

1. **A feature representation of the input.** Each observation $x^{(i)}$ becomes a vector of features $[x_1, x_2, \dots, x_n]$ (feature $i$ of input $j$ is $x_i^{(j)}$, sometimes written $f_i(x)$).
2. **A classification function** that computes $\hat{y}$, the estimated class, via $p(y \mid x)$. Logistic regression uses the **sigmoid** (two classes) or the **softmax** (several classes).
3. **An objective function for learning**: the **cross-entropy loss**, which measures how far predictions are from the true labels.
4. **An algorithm for optimising the objective**: **stochastic gradient descent**.

**Two phases:**
- **Training:** learn the weights $w$ and bias $b$ with SGD and cross-entropy loss.
- **Test:** given a new $x$, compute $p(y \mid x)$ with the learned $w$ and $b$, and return the label ($y = 1$ or $y = 0$) with higher probability.

The same four components describe neural networks (Chapter 7): only the classification function becomes more complex."""),

("e", "Feature weights in logistic regression", "lr/weights", "16-18",
 "In logistic regression, what does a feature weight mean, and how is the score z computed?",
 r"""Each feature $x_i$ has a **weight $w_i$** that says **how important the feature is, and in which direction**:

- $x_i$ = "review contains *awesome*": $w_i = +10$, strong evidence for positive.
- $x_j$ = "review contains *abysmal*": $w_j = -10$, strong evidence for negative.
- $x_k$ = "review contains *mediocre*": $w_k = -2$, weak evidence for negative.

The sign gives the direction, the magnitude gives the strength. Weights are sometimes written $\theta = [\theta_1, \dots, \theta_n]$.

**The score** is a weighted sum of the features plus a **bias** $b$ (intercept):

$$z = \left(\sum_{i=1}^{n} w_i x_i\right) + b = \mathbf{w} \cdot \mathbf{x} + b$$

High $z$ means evidence for class 1, low $z$ means evidence for class 0.

**Problem:** $z$ is not a probability. It can be any real number, from $-\infty$ to $+\infty$. To get a probability between 0 and 1, logistic regression passes $z$ through the **sigmoid** function."""),

("e", "The sigmoid function", "lr/sigmoid", "18-19",
 "Why does logistic regression use the sigmoid function, and what are its properties?",
 r"""The score $z = \mathbf{w} \cdot \mathbf{x} + b$ is an arbitrary real number. We need a function that maps it into $[0, 1]$ so it can be a **probability**. The **sigmoid** (or **logistic**) function does this:

$$\sigma(z) = \frac{1}{1 + e^{-z}} = \frac{1}{1 + \exp(-z)}$$

**Properties:**
- Output is always strictly **between 0 and 1**.
- $\sigma(0) = 0.5$: no evidence either way.
- Large positive $z$ gives values close to 1; large negative $z$ gives values close to 0.
- **S-shaped**: nearly linear around 0, then it squashes outliers towards 0 or 1.
- Differentiable everywhere, which gradient descent needs.
- $1 - \sigma(z) = \sigma(-z)$, so the two class probabilities sum to 1:

$$P(y=1 \mid x) = \sigma(\mathbf{w} \cdot \mathbf{x} + b), \qquad P(y=0 \mid x) = 1 - \sigma(\mathbf{w} \cdot \mathbf{x} + b)$$

The name *logistic regression* comes from this function. The same sigmoid reappears as an activation function in neural networks."""),

("e", "Decision boundary", "lr/decision-boundary", "20-22",
 "How does logistic regression turn a probability into a class decision?",
 r"""It uses a **decision boundary** of 0.5:

$$\hat{y} = \begin{cases} 1 & \text{if } P(y=1 \mid x) > 0.5 \\ 0 & \text{otherwise} \end{cases}$$

**The same rule in terms of the score:** since $\sigma(z) > 0.5$ exactly when $z > 0$,

$$\hat{y} = \begin{cases} 1 & \text{if } \mathbf{w} \cdot \mathbf{x} + b > 0 \\ 0 & \text{if } \mathbf{w} \cdot \mathbf{x} + b \le 0 \end{cases}$$

**Consequences:**
- At test time we don't even need to compute the sigmoid to get the label: the **sign of $z$** is enough. The probability is useful when we want a confidence.
- The boundary $\mathbf{w} \cdot \mathbf{x} + b = 0$ is a **hyperplane** in feature space (a line in 2D). Logistic regression is therefore a **linear classifier**, like Naive Bayes in log space.
- The threshold 0.5 can be changed. Raising it gives higher precision and lower recall, which is useful when false positives are costly."""),

("e", "Logistic regression sentiment example", "lr/sentiment-example", "24-28",
 "Can you walk through the logistic regression sentiment example with the 6 features and compute p(+|x)?",
 r"""The review ("It's hokey. There are virtually no surprises... the cast is great... It sucked me in...") is represented by **6 features**:

| Feature | Definition | Value |
|---|---|---|
| $x_1$ | count of positive-lexicon words | 3 |
| $x_2$ | count of negative-lexicon words | 2 |
| $x_3$ | 1 if *no* is in the doc | 1 |
| $x_4$ | count of 1st and 2nd person pronouns | 3 |
| $x_5$ | 1 if "!" is in the doc | 0 |
| $x_6$ | log(word count) | $\ln 66 = 4.19$ |

Learned weights: $\mathbf{w} = [2.5, -5.0, -1.2, 0.5, 2.0, 0.7]$ and $b = 0.1$.

**Score:**

$$z = 2.5(3) - 5.0(2) - 1.2(1) + 0.5(3) + 2.0(0) + 0.7(4.19) + 0.1 = 7.5 - 10 - 1.2 + 1.5 + 0 + 2.93 + 0.1 = 0.833$$

**Probabilities:**

$$P(+ \mid x) = \sigma(0.833) = 0.70, \qquad P(- \mid x) = 1 - 0.70 = 0.30$$

So the review is classified as **positive**. The negative words weigh heavily ($-5.0$ each), but three positive words, the pronouns and the length outweigh them."""),

("e", "Designing features for logistic regression", "lr/period-features", "29",
 "How would I design logistic regression features for a task other than sentiment, like period disambiguation?",
 r"""Features can encode **any property you think is useful**. Logistic regression then learns how much each one matters. For **period disambiguation** (end of sentence or not?), with $w_i$ the word before the period:

$$x_1 = \begin{cases} 1 & \text{if } Case(w_i) = \text{Lower} \\ 0 & \text{otherwise} \end{cases}$$

A lower-case word before the period ("...ends in a period.") suggests a sentence end: probably a **positive** weight.

$$x_2 = \begin{cases} 1 & \text{if } w_i \in AcronymDict \\ 0 & \text{otherwise} \end{cases}$$

Known abbreviations like *Inc.* or *Dr.* suggest the period belongs to the word: probably a **negative** weight.

$$x_3 = \begin{cases} 1 & \text{if } w_i = \text{St.} \text{ and } Case(w_{i-1}) = \text{Cap} \\ 0 & \text{otherwise} \end{cases}$$

"465 Main St." is a street, not a sentence end. This one is a **conjunction** of conditions.

**Key point:** we only guess the signs. The actual weights are **learned from data**. Unlike Naive Bayes, logistic regression handles overlapping or correlated features well, so you can add many such hand-designed cues."""),

("e", "Cross-entropy loss derivation", "lr/cross-entropy-derivation", "34-36",
 "How is the cross-entropy loss for logistic regression derived?",
 r"""**Goal:** choose $w, b$ that **maximise the probability of the correct label** $p(y \mid x)$.

**Step 1: write $p(y \mid x)$ for both labels in one formula.** With $\hat{y} = \sigma(\mathbf{w} \cdot \mathbf{x} + b)$:

$$p(y \mid x) = \hat{y}^{\,y}\, (1 - \hat{y})^{1-y}$$

If $y = 1$ this is $\hat{y}$; if $y = 0$ it is $1 - \hat{y}$.

**Step 2: take the log.** It is mathematically handier, and whatever maximises $\log p$ also maximises $p$:

$$\log p(y \mid x) = y \log \hat{y} + (1 - y) \log(1 - \hat{y})$$

**Step 3: flip the sign** to get something to **minimise**, a loss:

$$L_{CE}(\hat{y}, y) = -\log p(y \mid x) = -\left[y \log \hat{y} + (1 - y)\log(1 - \hat{y})\right]$$

Substituting $\hat{y}$:

$$L_{CE} = -\left[y \log \sigma(\mathbf{w} \cdot \mathbf{x} + b) + (1 - y)\log\left(1 - \sigma(\mathbf{w} \cdot \mathbf{x} + b)\right)\right]$$

This is the **negative log likelihood** of the correct label. It is near 0 when the model gives the correct label a probability near 1, and grows without bound as that probability approaches 0."""),

("e", "Cross-entropy loss on the sentiment example", "lr/loss-example", "37-40",
 "Using the sentiment example where p(+|x) = 0.70, what is the cross-entropy loss if the true label is positive, and if it is negative?",
 r"""We want the loss to be **small when the model is close to correct** and **large when it is confused**.

The model gives $P(+ \mid x) = \sigma(0.833) = 0.70$.

**Case 1: true label $y = 1$ (positive).** The second term of the loss vanishes:

$$L_{CE} = -\log \sigma(\mathbf{w} \cdot \mathbf{x} + b) = -\log(0.70) = 0.36$$

**Case 2: true label $y = 0$ (negative).** The first term vanishes:

$$L_{CE} = -\log\left(1 - \sigma(\mathbf{w} \cdot \mathbf{x} + b)\right) = -\log(0.30) = 1.2$$

**Comparison:** the loss is **0.36 when the model was right** and **1.2 when it was wrong**. Sure enough, the loss is bigger when the model is wrong.

Two more points (natural logs):
- If the model had said 0.99 for the correct class, the loss would be $-\log 0.99 \approx 0.01$.
- If it had said 0.01 for the correct class, the loss would be $-\log 0.01 \approx 4.6$.

Cross-entropy penalises **confident mistakes** especially heavily, which pushes the model to be well calibrated."""),

("e", "Gradient descent intuition", "lr/gradient-descent", "42-47",
 "What is the intuition behind gradient descent, and what does the learning rate do?",
 r"""**Goal:** find the weights $\theta = (w, b)$ that minimise the average loss over the training set:

$$\hat{\theta} = \operatorname{argmin}_{\theta} \frac{1}{m} \sum_{i=1}^{m} L_{CE}\left(f(x^{(i)}; \theta), y^{(i)}\right)$$

**Intuition:** you are on a hillside in fog and want to reach the bottom. Look around 360°, find the **direction of steepest slope** downward, take a step that way, and repeat.

**For a single weight $w$:** if the slope $\frac{d}{dw}L$ is positive, increasing $w$ increases the loss, so make $w$ smaller. If the slope is negative, make $w$ bigger. Always **move in the opposite direction from the slope**.

**How far to move:** the slope weighted by a **learning rate** $\eta$:

$$w^{t+1} = w^{t} - \eta \frac{d}{dw} L(f(x; w), y)$$

A higher learning rate moves $w$ faster.

**Why it works for logistic regression:** the cross-entropy loss is **convex**. It has a single minimum, so gradient descent from any starting point is guaranteed to find it. (The loss of multi-layer neural networks is **non-convex**, so there is no such guarantee.)"""),

("e", "Gradient vector", "lr/gradient-vector", "48-51",
 "With many weights, what exactly is the gradient and how is the update rule written?",
 r"""With $N$ parameters, we must decide where to move in an **$N$-dimensional space**. The **gradient** is the vector that tells us.

- The gradient of a function of many variables **points in the direction of greatest increase** of the function.
- Its component $i$ is the **partial derivative** of the loss with respect to $w_i$: "how much would a small change in $w_i$ change the total loss?"

Writing $\hat{y} = f(x; \theta)$:

$$\nabla L(f(x;\theta), y) = \begin{bmatrix} \frac{\partial}{\partial w_1} L(f(x;\theta), y) \\ \vdots \\ \frac{\partial}{\partial w_n} L(f(x;\theta), y) \\ \frac{\partial}{\partial b} L(f(x;\theta), y) \end{bmatrix}$$

**Gradient descent** moves in the **opposite** direction:

$$\theta^{t+1} = \theta^{t} - \eta \nabla L(f(x;\theta), y)$$

With two parameters ($w$ and $b$), the loss is a surface and the gradient is a 2D arrow on the $w$-$b$ plane. Real models have thousands or millions of weights, so the gradient is a very long vector, but the update rule is the same."""),

("e", "Gradient of the cross-entropy loss", "lr/ce-gradient", "52",
 "What is the derivative of the logistic regression cross-entropy loss with respect to a weight, and how do we interpret it?",
 r"""The loss is

$$L_{CE} = -\left[y \log \sigma(\mathbf{w} \cdot \mathbf{x} + b) + (1 - y)\log\left(1 - \sigma(\mathbf{w} \cdot \mathbf{x} + b)\right)\right]$$

and its derivative has a remarkably simple form:

$$\frac{\partial L_{CE}}{\partial w_j} = \left[\sigma(\mathbf{w} \cdot \mathbf{x} + b) - y\right] x_j = (\hat{y} - y)\, x_j$$

For the bias, $x_j$ is replaced by 1: $\frac{\partial L_{CE}}{\partial b} = \hat{y} - y$.

**Interpretation:**
- $(\hat{y} - y)$ is the **prediction error**: how far the predicted probability is from the true label.
- Multiplying by $x_j$ makes the update proportional to **how active feature $j$ was**. A feature that is 0 in this example gets no update.

**Sign check:** if $y = 1$ and $\hat{y} = 0.7$, the error is $-0.3$. The gradient is negative for positive features, so gradient descent **increases** their weights, pushing $\hat{y}$ up towards 1. That is the right direction.

The derivation uses the chain rule and the sigmoid's derivative $\sigma'(z) = \sigma(z)(1 - \sigma(z))$."""),

("e", "Stochastic gradient descent algorithm", "lr/sgd-algorithm", "53",
 "How does the stochastic gradient descent algorithm work, step by step?",
 r"""**Inputs:** a loss function $L$, a model $f(\cdot; \theta)$, training inputs $x^{(1)}, \dots, x^{(m)}$ and labels $y^{(1)}, \dots, y^{(m)}$.

```
theta <- 0
repeat until done:
    for each training pair (x(i), y(i)), in random order:
        1. (optional, for reporting)
           compute y_hat = f(x(i); theta)       # our estimate
           compute loss L(y_hat, y(i))          # how far off are we?
        2. g <- gradient of L w.r.t. theta      # direction that INCREASES loss
        3. theta <- theta - eta * g             # so go the other way
return theta
```

**Why "stochastic":** it updates the parameters after **each single example**, chosen in **random order**, instead of after computing the gradient over the whole training set. Each step uses a noisy estimate of the true gradient, but steps are cheap and frequent.

**"Until done"** usually means until the loss stops improving on a held-out set, or for a fixed number of passes (epochs) over the data.

Step 1 is optional because the update in steps 2 and 3 doesn't need the loss value itself, only its gradient."""),

("e", "One step of gradient descent: worked example", "lr/sgd-worked-step", "56-58",
 "Can you compute one step of gradient descent for the mini sentiment example with x1 = 3, x2 = 2?",
 r"""**Setup:** true label $y = 1$. Features $x_1 = 3$ (positive-lexicon count) and $x_2 = 2$ (negative-lexicon count). Initial parameters $w_1 = w_2 = b = 0$. Learning rate $\eta = 0.1$.

**1. Prediction:** $z = 0 \cdot 3 + 0 \cdot 2 + 0 = 0$, so $\hat{y} = \sigma(0) = 0.5$.

**2. Gradient** using $\frac{\partial L}{\partial w_j} = (\hat{y} - y)\, x_j$ and $\frac{\partial L}{\partial b} = \hat{y} - y$:

$$\nabla = \begin{bmatrix} (0.5 - 1) \cdot 3 \\ (0.5 - 1) \cdot 2 \\ 0.5 - 1 \end{bmatrix} = \begin{bmatrix} -1.5 \\ -1.0 \\ -0.5 \end{bmatrix}$$

**3. Update:** move opposite to the gradient:

$$\theta^1 = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix} - 0.1 \begin{bmatrix} -1.5 \\ -1.0 \\ -0.5 \end{bmatrix} = \begin{bmatrix} 0.15 \\ 0.10 \\ 0.05 \end{bmatrix}$$

**Observation:** $w_2$, the weight for *negative*-lexicon words, went **up** after this example, because the example was positive and contained negative words. Seeing enough negative examples would eventually make $w_2$ negative. One example gives a noisy signal; the average over many examples gives the right direction."""),

("c", "Stochastic vs batch vs mini-batch training", "lr/minibatch", "59",
 "What is the difference between stochastic, batch and mini-batch gradient descent?",
 r"""They differ in **how many examples are used to compute each gradient** before updating the parameters.

| | Examples per update | Pros | Cons |
|---|---|---|---|
| **Stochastic (SGD)** | 1, chosen at random | cheap, frequent updates | **choppy**, noisy movements |
| **Batch** | the **entire** training set | exact gradient, smooth | one update per pass; slow and memory-hungry on big data |
| **Mini-batch** | $m$ examples (e.g. 512 or 1024) | stable and efficient | batch size is one more choice |

**Why mini-batch is the most common:**
- Averaging over $m$ examples gives a **less noisy** gradient than a single example.
- The examples in a mini-batch can be **vectorised**: stacked into a matrix and **processed in parallel** on the hardware, then the loss is accumulated. That isn't possible with single examples, and the full dataset usually doesn't fit in memory.
- The size is chosen according to the **computational resources** (e.g. GPU memory).

The update rule stays $\theta \leftarrow \theta - \eta g$; only $g$ changes, becoming the **average gradient over the mini-batch**."""),

("e", "Hyperparameters and the learning rate", "lr/hyperparameters", "54",
 "What is a hyperparameter, and what happens if the learning rate is too high or too low?",
 r"""**Hyperparameters** are settings that are **not learned** by the training algorithm from the data, like the weights are. They are **chosen by the designer**, often by trying several values (e.g. grid search) and keeping the one that does best on a development set.

**The learning rate $\eta$** is the classic example. It scales every step:

$$\theta^{t+1} = \theta^{t} - \eta \nabla L$$

- **Too high:** the learner takes big steps and **overshoots** the minimum. The loss oscillates, or even diverges.
- **Too low:** the steps are tiny and training **takes too long** to reach the minimum.

Other hyperparameters in this chapter:
- the **regularisation strength** $\alpha$,
- the **mini-batch size**,
- the number of epochs.

In Naive Bayes, the smoothing constant $\alpha$ played the same role. Neural networks (Chapter 7) add many more: number of layers, hidden sizes, dropout rate and so on."""),

("e", "Overfitting", "lr/overfitting", "61-63",
 "What is overfitting and how can it happen in logistic regression for text?",
 r"""**Overfitting** happens when a model fits the training data **so exactly** that it models the noise and **fails to generalise** to unseen test data.

**How it happens with text:**
- A **random word that perfectly predicts the label**, because it happens to occur only in one class in the training set, gets a **very high weight**. On test data without that word, or where it appears in the other class, the model fails.
- **Overly specific features** memorise the training set. From the slides' two reviews:
  - Useful features: *this*, *movie*, *hated*, *drew me in*.
  - Memorising 4-gram features: *the same to you*, *tell you how much*.

A **4-gram model on tiny data** simply memorises it, giving **100% training accuracy**. But it is surprised by the new 4-grams in the test data, giving **low test accuracy**.

**General rule:** models that are too powerful for the amount of data overfit.

**Remedies:**
- **regularisation** in logistic regression,
- **dropout** in neural networks,
- more training data, or simpler features."""),

("e", "Regularisation", "lr/regularisation", "64",
 "How does regularisation prevent overfitting in logistic regression?",
 r"""**Idea:** add a penalty term $R(\theta)$ to the objective that **penalises large weights**. Written as maximising log probability:

$$\hat{\theta} = \operatorname{argmax}_{\theta} \sum_{i=1}^{m} \log P(y^{(i)} \mid x^{(i)}) - \alpha R(\theta)$$

- The first term rewards **fitting the training data**.
- The second term **punishes big weights**.
- $\alpha$ is a **hyperparameter** that sets the balance. $\alpha = 0$ means no regularisation; a large $\alpha$ forces the weights towards zero.

**Why it helps:** overfitting shows up as a few **huge weights** on features that happen to predict the training labels perfectly. Regularisation encodes a preference: fitting the data well with lots of big weights is **worse** than fitting it a little less well with small weights.

The model then relies on **many moderately useful features** rather than a few memorised ones, which generalises better.

The two standard choices of $R(\theta)$ are **L2** (the sum of squared weights) and **L1** (the sum of absolute weights)."""),

("c", "L1 vs L2 regularisation", "lr/l1-vs-l2", "65-67",
 "What's the difference between L1 and L2 regularization?",
 r"""**L2 regularisation (ridge regression):** penalise the **sum of squared weights**, the squared L2 norm (Euclidean distance of $\theta$ from the origin):

$$R(\theta) = \|\theta\|_2^2 = \sum_{j=1}^{n} \theta_j^2$$

**L1 regularisation (lasso regression):** penalise the **sum of absolute weights**, the L1 norm (Manhattan distance):

$$R(\theta) = \|\theta\|_1 = \sum_{j=1}^{n} |\theta_j|$$

| | L2 | L1 |
|---|---|---|
| Optimisation | **easier**: the derivative of $\theta^2$ is just $2\theta$ | harder: the derivative of $|\theta|$ is discontinuous at 0 |
| Preferred solution | **many small weights** | **sparse**: some larger weights, many exactly 0 |
| Effect on features | keeps all features, shrinks them | **selects features**: far fewer active ones |

**Why the difference:** L2's penalty becomes tiny near zero ($0.01^2 = 0.0001$), so there is little pressure to reach exactly 0. L1's penalty keeps a constant slope all the way to 0, so small weights are pushed to exactly zero.

Both are commonly used in language processing. Choose L1 when you want a smaller, more interpretable model."""),

("e", "Multinomial logistic regression", "lr/multinomial", "69, 76",
 "How does logistic regression handle more than two classes?",
 r"""Many tasks have more than two classes:
- sentiment: positive, negative, neutral,
- parts of speech: noun, verb, adjective, adverb, preposition...,
- routing emergency SMS messages into different actionable classes.

For these we use **multinomial logistic regression**, also called **softmax regression** (or multinomial logit in economics). "Logistic regression" alone then means the binary case.

**What changes:**
- Each class $c$ gets its **own weight vector $\mathbf{w}_c$ and bias $b_c$**, so there are $K$ scores: $z_c = \mathbf{w}_c \cdot \mathbf{x} + b_c$.
- The sigmoid is replaced by the **softmax**, which turns the $K$ scores into a probability distribution:

$$p(y = c \mid x) = \frac{\exp(\mathbf{w}_c \cdot \mathbf{x} + b_c)}{\sum_{j=1}^{K} \exp(\mathbf{w}_j \cdot \mathbf{x} + b_j)}$$

- The prediction is the class with the highest probability.

The input is still a dot product between a weight vector and the feature vector, and training still uses cross-entropy loss and gradient descent."""),

("e", "The softmax function", "lr/softmax", "73-75",
 "What does the softmax function do? Can you show it on an example vector?",
 r"""**Softmax** generalises the sigmoid to $k$ classes. It takes a vector $z = [z_1, \dots, z_k]$ of **arbitrary real values** and returns a **probability distribution**: every value in $[0, 1]$, all summing to 1.

$$\operatorname{softmax}(z_i) = \frac{\exp(z_i)}{\sum_{j=1}^{k} \exp(z_j)}, \quad 1 \le i \le k$$

The exponential makes every value positive; the denominator **normalises** them so they sum to 1.

**The slides' example:** $z = [0.6, 1.1, -1.5, 1.2, 3.2, -1.1]$.

- Exponentials: $[1.82, 3.00, 0.22, 3.32, 24.5, 0.33]$, summing to about 33.2.
- Softmax: $[0.055, 0.090, 0.0067, 0.10, 0.74, 0.010]$.

**Observations:**
- The **order is preserved**: the largest score (3.2) gets the largest probability.
- The exponential **exaggerates differences**. A score 2 points above the next one gets 0.74 vs 0.10. That is why it is called a "soft" max: it is a smooth version of picking the maximum.
- With $P(\text{positive}) + P(\text{negative}) + P(\text{neutral}) = 1$, the classes compete for the probability mass."""),

("e", "Cross-entropy loss for multinomial logistic regression", "lr/multiclass-ce", "70-72",
 "How does the cross-entropy loss generalise to K classes, and what is its gradient?",
 r"""**Labels become vectors.** The true label $\mathbf{y}$ is a **one-hot vector** of $K$ elements: $y_c = 1$ for the correct class $c$, 0 elsewhere. The model outputs $\hat{\mathbf{y}}$, with $\hat{y}_k = p(y_k = 1 \mid x)$ from the softmax.

**Loss:**

$$L_{CE}(\hat{\mathbf{y}}, \mathbf{y}) = -\sum_{k=1}^{K} y_k \log \hat{y}_k = -\log \hat{y}_c$$

All terms except the correct class are multiplied by 0. So the loss is simply **minus the log of the probability assigned to the correct class**:

$$L_{CE} = -\log \frac{\exp(\mathbf{w}_c \cdot \mathbf{x} + b_c)}{\sum_{j=1}^{K} \exp(\mathbf{w}_j \cdot \mathbf{x} + b_j)}$$

That is why it is also called the **negative log likelihood loss**. With $K = 2$ it reduces to the binary formula.

**Gradient** for the weight of feature $i$ in class $k$:

$$\frac{\partial L_{CE}}{\partial w_{k,i}} = -(y_k - \hat{y}_k)\, x_i$$

This has the same form as the binary case: **(prediction − truth) × feature value**, now computed for every class."""),

("c", "Feature weights in binary vs multinomial logistic regression", "lr/binary-vs-multinomial-weights", "77",
 "How do feature weights differ between binary and multinomial logistic regression?",
 r"""**Binary logistic regression:** **one weight per feature**.
- A positive weight pushes towards $y = 1$; a negative weight pushes towards $y = 0$.
- Example: $x_5 = 1$ if "!" is in the doc, with $w_5 = 3.0$: an exclamation mark is evidence for positive.

**Multinomial logistic regression:** **one weight per feature per class**.
- Each class has its own weight vector, so each feature has $K$ weights.
- Example with classes $+$, $-$, $0$ (neutral):

| Feature | $w_{5,+}$ | $w_{5,-}$ | $w_{5,0}$ |
|---|---|---|---|
| $f_5(x)$ = 1 if "!" in doc | 3.5 | 3.1 | −5.3 |

**Interpretation:** an exclamation mark is evidence for **both** positive and negative, since strong emotion goes either way, and strong evidence **against neutral**. A single binary weight couldn't express "emotional, but either polarity".

| | Binary | Multinomial |
|---|---|---|
| Weights per feature | 1 | $K$ |
| Output function | sigmoid | softmax |
| Meaning of a weight | evidence for class 1 vs class 0 | evidence for each class separately |"""),

("c", "Logistic regression vs Naive Bayes", "lr/lr-vs-nb", "4, 8, 61",
 "When would I choose logistic regression over Naive Bayes for text classification?",
 r"""**Naive Bayes:**
- Generative: $\operatorname{argmax}_c P(d \mid c) P(c)$.
- Assumes features are **conditionally independent** given the class.
- Training is just counting: very fast, and works with **very little data**.

**Logistic regression:**
- Discriminative: models $P(c \mid d)$ directly.
- Learns weights with cross-entropy loss and gradient descent.
- **Handles correlated features**: if two features carry the same evidence, it splits the weight between them. Naive Bayes counts the evidence twice and becomes overconfident.
- Accepts **arbitrary, overlapping features** such as lexicon counts, pronoun counts, log length or conjunctions of conditions.
- Can be **regularised** to control overfitting.

| | Naive Bayes | Logistic regression |
|---|---|---|
| Tiny datasets | often better | may overfit |
| Larger datasets | plateaus | usually **more accurate** |
| Correlated features | double-counts | handles well |
| Training cost | one counting pass | iterative optimisation |

**Rule of thumb:** use Naive Bayes as a fast, reliable baseline, especially with little data. Use logistic regression as the default when you have a reasonable amount of data and rich features. It is also the building block of neural networks."""),
]

EVAL = [
("e", "Logistic regression as the basis of neural networks", "lr/foundation-of-nn", "3, 44",
 "The slides say logistic regression is the foundation of neural networks. In what sense?",
 r"""A logistic regression classifier is essentially **a single neural unit**:

- it computes a **weighted sum** of its inputs plus a bias: $z = \mathbf{w} \cdot \mathbf{x} + b$,
- applies a **non-linear activation**, the sigmoid $\sigma(z)$,
- and outputs a value between 0 and 1.

That is exactly what one neuron in a neural network does (Chapter 7). The multinomial version, with one weight vector per class and a **softmax** on top, is exactly the **output layer** of most neural classifiers and language models.

**The training machinery is also the same:**
- the **cross-entropy loss**,
- **gradient descent**, usually stochastic or mini-batch,
- **regularisation** to fight overfitting (L2, or dropout in neural nets).

**What neural networks add:** several layers of such units stacked together. The hidden layers **learn the features** automatically instead of having them designed by hand (lexicon counts, pronoun counts...).

**One important difference:** logistic regression's loss is **convex**, so gradient descent finds the global minimum. A multi-layer network's loss is **non-convex**, so training can end in a local minimum."""),

("e", "Convexity of the logistic regression loss", "lr/convexity", "44",
 "Why does it matter that the logistic regression loss is convex?",
 r"""A **convex function** has the shape of a bowl: **only one minimum**, and no local dips where an algorithm could get stuck.

**For logistic regression:**
- the cross-entropy loss, as a function of $w$ and $b$, is convex,
- so **gradient descent from any starting point is guaranteed to find the minimum**, given a suitable learning rate,
- that is why the weights can simply be initialised to 0, as in the worked example.

**Practical consequences:**
- Training is **reliable and reproducible**: different initialisations reach the same solution.
- If results are poor, the cause is the features, the data or the hyperparameters, not bad luck in optimisation.

**Contrast with neural networks:** the loss of a multi-layer network is **non-convex**. It has many local minima and saddle points, so:
- the starting point matters, and weights must be initialised **randomly** (with zeros, all units would learn the same thing),
- different runs can end at different solutions,
- extra techniques are needed to train well (learning-rate schedules, careful initialisation).

Adding L2 regularisation keeps the logistic regression objective convex."""),

("e", "Softmax with two classes equals the sigmoid", "lr/softmax-two-classes", "73-76",
 "Is binary logistic regression just a special case of softmax regression? How does softmax with two classes relate to the sigmoid?",
 r"""Yes. With $K = 2$ classes, softmax reduces to the sigmoid.

Take two classes with scores $z_1 = \mathbf{w}_1 \cdot \mathbf{x} + b_1$ and $z_0 = \mathbf{w}_0 \cdot \mathbf{x} + b_0$. Softmax gives

$$p(y = 1 \mid x) = \frac{e^{z_1}}{e^{z_1} + e^{z_0}}$$

Divide the numerator and denominator by $e^{z_1}$:

$$p(y = 1 \mid x) = \frac{1}{1 + e^{-(z_1 - z_0)}} = \sigma(z_1 - z_0)$$

and

$$z_1 - z_0 = (\mathbf{w}_1 - \mathbf{w}_0) \cdot \mathbf{x} + (b_1 - b_0)$$

So a two-class softmax model is **exactly** a binary logistic regression with weights $\mathbf{w} = \mathbf{w}_1 - \mathbf{w}_0$ and bias $b = b_1 - b_0$.

**Consequences:**
- Only the **difference** between class scores matters. Adding the same constant to every class score doesn't change the softmax.
- Binary logistic regression needs only **one** weight vector instead of two: the second would be redundant.
- The multiclass cross-entropy $-\log \hat{y}_c$ reduces to the binary $-[y\log\hat{y} + (1-y)\log(1-\hat{y})]$, and the gradients match the binary $(\hat{y} - y)\,x$."""),

("e", "Why cross-entropy is called that", "lr/why-cross-entropy", "34-36, 71",
 "Why is the logistic regression loss called cross-entropy, and why do we maximise log probability?",
 r"""**Maximum likelihood.** Training chooses the parameters that **maximise the log probability of the true labels** in the training data, given the observations. For one example this is $\log p(y \mid x)$. Flipping the sign gives a loss to minimise: $-\log p(y \mid x)$, the **negative log likelihood**.

**Why "cross-entropy".** In information theory, the cross-entropy between a true distribution $p$ and a model distribution $q$ is

$$H(p, q) = -\sum_k p_k \log q_k$$

Here the **true distribution** is the gold label as a one-hot vector $\mathbf{y}$, and the **model distribution** is the prediction $\hat{\mathbf{y}}$. So

$$H(\mathbf{y}, \hat{\mathbf{y}}) = -\sum_k y_k \log \hat{y}_k = -\log \hat{y}_c$$

which is exactly our loss. With two classes it becomes $-[y \log \hat{y} + (1-y)\log(1-\hat{y})]$.

**Why logs:**
- the log is monotonic, so maximising $\log p$ also maximises $p$,
- products over training examples become **sums**, which are easier to differentiate and numerically stable,
- the resulting gradient has the simple form $(\hat{y} - y)\,x$.

The same loss trains neural language models, where it is directly related to **perplexity**."""),

("e", "Why use log of word count as a feature", "lr/feature-scaling", "25-26",
 "In the sentiment features, why is x6 the log of the word count rather than the raw word count?",
 r"""In the example, $x_6 = \ln(66) = 4.19$ for a 66-word review. Using the **log** instead of the raw count has several advantages:

- **Comparable scale.** The other features are small counts (3, 2, 3) or binary values (0/1). Raw lengths can be in the hundreds or thousands, so a raw length feature would dominate $z = \mathbf{w} \cdot \mathbf{x} + b$ unless its weight were tiny. The log brings it to a similar range: $\ln 66 = 4.19$, $\ln 1000 = 6.9$.
- **Diminishing effect.** The difference between a 50-word and a 100-word review is probably more meaningful than the difference between 1,050 and 1,100 words. The log captures this: equal **ratios** of length give equal changes in the feature.
- **Easier optimisation.** Features on very different scales make gradient descent zig-zag, since one learning rate doesn't suit all weights. Similar scales help it converge.

**General lesson:** in logistic regression, the feature designer chooses not only *which* properties to include but also *how to scale* them. Common choices are binary indicators, counts, logs of counts, and normalising features to zero mean and unit variance."""),
]

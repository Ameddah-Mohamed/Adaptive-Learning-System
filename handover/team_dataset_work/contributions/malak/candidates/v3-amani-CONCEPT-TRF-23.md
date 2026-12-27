id: v3-amani-CONCEPT-TRF-23
answer_sha256: 595deba727f72c2bf1fab74168df3f10d2e3489e493eae8f3ca8761cbd12e657
reviewer: malak
date: 2026-12-27
decision: fix
checked_pages: ch09 p62,63,64,65
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Visible prefix now includes the current token, and the target is the following token, at training time too.

# Question and answer: shown/v3-amani-CONCEPT-TRF-23.txt

=== corrected_answer ===
**Job:** take the output of the **final transformer layer** at the last position N and predict the **following** token, at position N + 1. That output, $\mathbf{h}^L_N$, was computed from the visible prefix: tokens 1 to N, including the current token N itself. The target, token N + 1, is not part of it.

**1. Unembedding.** A linear layer projects $\mathbf{h}^L_N$, of shape $[1 \times d]$, to a **logit vector** $\mathbf{u}$ with one score per vocabulary entry, of shape $[1 \times |V|]$. With weight tying, this layer is the transpose of the embedding matrix:

$$\mathbf{u} = \mathbf{h}^L_N\, E^{\top}$$

For example, with d = 512 and |V| = 50,000: $[1 \times 512] \times [512 \times 50{,}000]$ gives $[1 \times 50{,}000]$, one logit per word.

**2. Softmax** turns the logits into a probability distribution over the vocabulary:

$$\mathbf{y} = \text{softmax}(\mathbf{u})$$

$\mathbf{y}[k]$ is the probability that the next token is vocabulary item k.

**The context:** for a transformer LM, the conditioning context is everything in the **context window**, which can be large: 2K, 4K, or even 32K tokens for very large models. Compare the N − 1 previous words of an N-gram model.

**During training,** the head is applied at **every** position i: $\mathbf{h}^L_i$, computed from tokens 1 to i including token i, is used to predict token i + 1. All positions are trained in parallel. Causal masking guarantees that each position sees itself and the earlier tokens, but never the token it has to predict.

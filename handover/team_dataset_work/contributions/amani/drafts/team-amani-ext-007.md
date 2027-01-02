id: team-amani-ext-007
slot: AMA-E07
record_type: extension
task_type: multi_step_exercise
chapter: 8
lo_ids: ["8.5"]
topic: LSTM gates and cell state; vanishing gradients (GRU only in Lab 7, not slides)
structure: pre-activations, gates, cell state, hidden state, role of each gate
difficulty: advanced
request_style: none
answer_key.type: number
answer_key.value: 0.6106
provenance.author: amani
provenance.created: 2027-01-01
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [31, 32, 33]}]
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: One complete LSTM step with small numbers: forget, input and output gate, candidate, cell state, hidden state.

=== user ===
Compute one LSTM step with scalar states: $x_t = 1$, $h_{t-1} = 0.5$, $c_{t-1} = 0.8$. The gates compute $\sigma(U h_{t-1} + W x_t + b)$ and the candidate $\tanh$ of the same form, with:

- forget $f$: $U = 1$, $W = 0.5$, $b = 0$
- input $i$: $U = -2$, $W = 1$, $b = 0$
- candidate $g$: $U = 1$, $W = 1$, $b = -0.5$
- output $o$: $U = 1$, $W = 1$, $b = 0$

Compute $f$, $i$, $g$ and $o$, then $c_t = f c_{t-1} + i g$ and $h_t = o \tanh(c_t)$, to four decimals.

=== assistant ===
**Why.** Gates are soft masks in $(0, 1)$, hence $\sigma$; the candidate is signed new content, hence tanh.

**Pre-activations** $U h_{t-1} + W x_t + b$. With $x_t = 1$, $W x_t = W$; $U h_{t-1} = 1 \cdot 0.5 = 0.5$, or $-2 \cdot 0.5 = -1$ for $i$.

$f$: $0.5 + 0.5 + 0 = 1$; $i$: $-1 + 1 + 0 = 0$; $g$: $0.5 + 1 + (-0.5) = 1$; $o$: $0.5 + 1 + 0 = 1.5$

**Gates.** $\sigma(z) = 1 / (1 + e^{-z})$.

$e^{-1} \approx 0.36788$, $1 + 0.36788 = 1.36788$, $f \approx 1 / 1.36788 \approx 0.73106$

$e^{0} = 1$, so $i = 1 / (1 + 1) = 0.5$

$g = \tanh(1) \approx 0.76159$

$e^{-1.5} \approx 0.22313$, $1 + 0.22313 = 1.22313$, $o \approx 1 / 1.22313 \approx 0.81757$

**Cell and hidden state.**

$f c_{t-1} \approx 0.73106 \cdot 0.8 \approx 0.58485$

$i g \approx 0.5 \cdot 0.76159 \approx 0.38080$

$c_t \approx 0.58485 + 0.38080 = 0.96565$

$\tanh(0.96565) \approx 0.74679$

$h_t \approx 0.81757 \cdot 0.74679 \approx 0.61055$

**Check.** Forget dropped $0.8 - 0.58485 = 0.21515$, input added 0.38080, so $c_t > 0.8$.

**Result:** $f \approx 0.7311$, $i = 0.5$, $g \approx 0.7616$, $o \approx 0.8176$, $c_t \approx 0.9656$, $h_t \approx 0.6106$.

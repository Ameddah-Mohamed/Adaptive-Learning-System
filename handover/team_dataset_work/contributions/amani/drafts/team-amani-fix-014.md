id: team-amani-fix-014
slot: AMA-C14
record_type: correction
task_type: calculation
chapter: 8
lo_ids: ["8.1"]
topic: Recurrent Neural Networks
structure: one block per step (two products, sum, tanh), then what the recurrent weight changed
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: h1 ≈ tanh(-0.1) ≈ -0.0997 and h2 ≈ tanh(0.4 - 0.0897 + 0.1) ≈ tanh(0.4103) ≈ 0.3887
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [5, 6, 7]}]
original.id: v3-calc-rnn_step-1f2d17e9
original.defects: ["packed_step"]
original.change: Wrote both products, the sum and the tanh of each step separately, and showed with a number how the recurrent weight carries the first input into the second step.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: Author check covers 84f8fb7. Codex edits await independent review.

# TASK: Write the values between packed operations (family rnn_step).
# The question and the V3.1 answer are in shown/team-amani-fix-014.txt. The build step adds the question.

=== assistant ===
At each step the RNN multiplies the new input by $w$, the previous state by $u$, adds the bias $b$, and applies $\tanh$. The same $w = -0.4$, $u = 0.9$ and $b = 0.1$ are used at both steps.

**Step 1** ($x_1 = 0.5$, $h_0 = 0$).

$w x_1 = -0.4 \cdot 0.5 = -0.2$

$u h_0 = 0.9 \cdot 0 = 0$

$a_1 = -0.2 + 0 + 0.1 = -0.1$

$h_1 = \tanh(-0.1) \approx -0.099668$

**Step 2** ($x_2 = -1.0$).

$w x_2 = -0.4 \cdot (-1) = 0.4$

$u h_1 \approx 0.9 \cdot (-0.099668) \approx -0.089701$

$a_2 \approx 0.4 + (-0.089701) + 0.1 \approx 0.41030$

$h_2 \approx \tanh(0.41030) \approx 0.38873$

**What the recurrent weight did.** The term $u h_1 \approx -0.089701$ carries the first input into step 2. Without it, step 2 would only see $0.4 + 0.1 = 0.5$ and give $\tanh(0.5) \approx 0.46212$. The memory of the first input lowers $h_2$ to about 0.3887.

**Result:** $h_1 \approx -0.0997$, $h_2 \approx 0.3887$

id: team-malak-ext-053
slot: MAL-E53
record_type: extension
task_type: tutoring_dialogue
chapter: 7
lo_ids: ["7.1"]
topic: Neural unit: weighted sum, bias, activations (sigmoid, tanh, ReLU)
structure: tutoring_dialogue:changed_question, bias interval for a ReLU unit, then a changed input, then a sigmoid threshold
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: with sums 1 for A and -0.5 for B, A is active and B silent exactly when -1 < b <= 0.5; with B = [2, 0.5] B's sum is 2, so b <= -2 contradicts b > -1 and no bias works; with a sigmoid and threshold 0.5 the interval is the same, and at b = 0 the outputs are 0.731 and 0.378
provenance.author: malak
provenance.created: 2026-12-27
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch07", "pdf_pages": [4, 5, 6, 7, 9]}]
dialogue.student_state: changed_question
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Answer 2 keeps the weights and A's condition from answer 1 and redoes only B's; answer 3 returns to the B of answer 1 and replaces ReLU by a sigmoid with a 0.5 threshold.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: Checked in Python: sums 1 and -0.5, then 2 for the new B; sigmoid(1) = 0.731, sigmoid(-0.5) = 0.378.

=== user ===
A ReLU unit has weights w = [1.5, −2] and a bias b. Input A = [2, 1] and input B = [1, 1]. Which values of b make the unit active for A (output above 0) but silent for B (output 0)?

=== assistant ===
The unit computes $z = w \cdot x + b$ and outputs $\text{ReLU}(z) = \max(z, 0)$. So the output is above 0 exactly when z > 0, and it is 0 when z ≤ 0.

**Weighted sums without the bias:**

- A: $1.5 \times 2 = 3$ and $-2 \times 1 = -2$, so $3 - 2 = 1$
- B: $1.5 \times 1 = 1.5$ and $-2 \times 1 = -2$, so $1.5 - 2 = -0.5$

**Conditions:**

- A active: $1 + b > 0$, so $b > -1$
- B silent: $-0.5 + b \le 0$, so $b \le 0.5$

Both hold for $-1 < b \le 0.5$.

**Check inside the interval**, with b = 0: $z_A = 1 + 0 = 1$, so the output is 1; $z_B = -0.5 + 0 = -0.5$, so the output is 0.

**Edges:** b = −1 gives $z_A = 0$, so A is silent and −1 is excluded; b = 0.5 gives $z_B = 0$, so B is still silent and 0.5 is included.

=== user ===
what if B changes to [2, 0.5]?

=== assistant ===
The weights and A's sum of 1 stay the same, so A's condition $b > -1$ still holds. Only B's condition has to be redone:

- B: $1.5 \times 2 = 3$ and $-2 \times 0.5 = -1$, so $3 - 1 = 2$
- B silent: $2 + b \le 0$, so $b \le -2$

Now b would have to be greater than −1 and at most −2 at the same time. No number is both, so **no bias works**.

Why: the bias adds the same amount to both sums, so it can only separate them if A's sum is the larger one. Before, A had 1 and B had −0.5. Now B has 2, so $z_B$ is always 1 more than $z_A$, whatever b is, and B is active whenever A is. Only new weights could fix that.

=== user ===
and with a sigmoid instead, if active means output above 0.5? back to the first B

=== assistant ===
Back to B = [1, 1], so the sums are again 1 for A and −0.5 for B.

The sigmoid $\sigma(z) = 1 / (1 + e^{-z})$ is increasing and $\sigma(0) = 0.5$, so its output is above 0.5 exactly when z > 0, and at most 0.5 when z ≤ 0. The conditions are therefore the same as for ReLU:

- A: $1 + b > 0$, so $b > -1$
- B: $-0.5 + b \le 0$, so $b \le 0.5$

Same interval: $-1 < b \le 0.5$.

What changes is the outputs. With b = 0:

- A: $e^{-1} \approx 0.368$, so $\sigma(1) = 1 / 1.368 \approx 0.731$
- B: $e^{0.5} \approx 1.649$, so $\sigma(-0.5) = 1 / 2.649 \approx 0.378$

So B is below the threshold but not silent in the ReLU sense: a sigmoid never outputs exactly 0.

id: team-yacine-fix-007
slot: YAC-C07
record_type: correction
task_type: code_review
chapter: 2
lo_ids: ["2.7"]
topic: Layer Normalisation
structure: already-correct
difficulty: intermediate
request_style: none
answer_key.type: code
provenance.author: yacine
provenance.created: 2026-12-25
provenance.method: human_written
provenance.ai_tool: null
provenance.sources: [{"doc": "ch02", "pdf_pages": [57, 58, 59, 60, 61, 62, 63, 64]}]
original.id: v3-review-DEBUG-LAYERNORM-DIM
original.defects: ["canned_text"]
original.change: Say why the code is right: the line that matters, the shape or count it fixes, and the bug it avoids.
verification.status: author_checked
verification.author_check: I ran the program and the test locally and checked every stated reason against the executed output.
verification.notes: The test was executed locally (torch 2.16.0+cpu, numpy 2.1.3) and gives the expected output. Slide pages are the ranges named in the original row's sources.

# TASK: Say why the code is right, line by line where it matters, and which typical bug it avoids. (The objective 2.7 of V3.1 looks wrong; proposed: 9.4. Not confirmed yet, so keep 2.7.)
# The question and the V3.1 answer are in shown/team-yacine-fix-007.txt. The build step adds the question.

=== assistant ===
For per-token normalisation this is correct, and the test prints [-1.342, -0.447, 0.447, 1.342].

The line that matters is `x.var(dim=-1, keepdim=True, unbiased=False)`: `dim=-1` computes one mean and one variance over each token's 4 features (not over the batch or the sequence), `unbiased=False` divides by N rather than N-1 so the estimator matches the formula on the slides, and `keepdim=True` keeps a (1, 1) shape so it broadcasts against `x` without an extra squeeze.

`eps` sits inside the square root, so a constant vector (variance 0) cannot make the denominator zero.

The typical bug this avoids is normalising along `dim=0` or `dim=1`, which would mix statistics across examples or positions - every token would be scaled by numbers computed from other tokens. Here each token is standardised to mean 0 and variance 1 on its own: for [1, 2, 3, 4] the mean is 2.5 and the biased variance is 1.25, giving exactly +-1.342 and +-0.447.

```text
[-1.342, -0.447, 0.447, 1.342]
```


=== program ===
@v31_program
=== expected_stdout ===
[-1.342, -0.447, 0.447, 1.342]

id: team-amani-fix-037
slot: AMA-C37
record_type: correction
task_type: calculation_mcq
chapter: 15
lo_ids: ["15.1"]
topic: Distributed Deep Learning & Ring-AllReduce
structure: fraction (N-1)/N first, one phase, both phases, check by counting chunk sends, every option checked
difficulty: advanced
request_style: none
answer_key.type: choice
answer_key.choice: B
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch15", "pdf_pages": [2]}]
original.id: v3-bank-EX-DIST-02
original.defects: ["packed_step"]
original.change: Computed the fraction (N-1)/N, the data of one phase and of both phases as separate steps, checked the total by counting chunk sends, and ruled out each option with its own computation.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Write the values between packed operations (family EX-DIST). Use another layout or route than in the first correction of this family.
# The question and the V3.1 answer are in shown/team-amani-fix-037.txt. The build step adds the question.

=== assistant ===
In each of the two phases of Ring-AllReduce, Scatter-Reduce and All-Gather, a worker passes $N - 1$ of the $N$ chunks of the gradient to its neighbour. So each phase sends the fraction $\frac{N - 1}{N}$ of the gradient size $M$, and the two phases send twice that.

**Step 1: the fraction sent per phase.**

$\frac{8 - 1}{8} = \frac{7}{8} = 0.875$

**Step 2: one phase.**

$0.875 \times 500 = 437.5$ MB

**Step 3: both phases.**

$2 \times 437.5 = 875$ MB

**Check by counting chunk sends.**

One chunk: $\frac{500}{8} = 62.5$ MB

Steps in the two phases: $2 \times (8 - 1) = 2 \times 7 = 14$

$14 \times 62.5 = 875$ MB

As $N$ grows, $\frac{N - 1}{N}$ approaches 1, so each worker sends a little under $2M$ however many workers there are. Here it is $2 \times 0.875 = 1.75$ times the gradient.

**Why the other options are wrong:**
- A, 1000.00 MB: $2 \times 500 = 1000$ sends the whole gradient in each phase, but one chunk of the eight is never sent by a given worker in a phase.
- C, 437.50 MB: this is one phase only. Without All-Gather the summed chunks never reach the other workers.
- D, 3500.00 MB: $7 \times 500 = 3500$ sends the whole 500 MB at each of the 7 steps, instead of one 62.5 MB chunk.

**Correct Answer:** B. 875.00 MB

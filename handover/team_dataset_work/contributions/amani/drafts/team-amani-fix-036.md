id: team-amani-fix-036
slot: AMA-C36
record_type: correction
task_type: calculation_mcq
chapter: 15
lo_ids: ["15.1"]
topic: Distributed Deep Learning & Ring-AllReduce
structure: size of one chunk, data sent in each phase, total, check with the closed formula, every option checked
difficulty: advanced
request_style: none
answer_key.type: choice
answer_key.choice: C
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch15", "pdf_pages": [2]}]
original.id: v3-bank-EX-DIST-01
original.defects: ["packed_step"]
original.change: Wrote the chunk size, the data sent in each of the two phases and the total as separate steps, checked the total with the closed formula, and ruled out each option with its own computation.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Write the values between packed operations (family EX-DIST).
# The question and the V3.1 answer are in shown/team-amani-fix-036.txt. The build step adds the question.

=== assistant ===
In Ring-AllReduce the $N$ workers form a ring, and each worker sends only to its next neighbour. The gradient of size $M$ is cut into $N$ equal chunks. In the Scatter-Reduce phase each worker sends one chunk per step for $N - 1$ steps; at the end every worker holds one fully summed chunk. In the All-Gather phase the summed chunks travel around the ring for another $N - 1$ steps, again one chunk per step.

**Step 1: the size of one chunk.**

$\frac{100}{4} = 25$ MB

**Step 2: Scatter-Reduce**, $N - 1$ steps of one chunk.

$(4 - 1) \times 25 = 3 \times 25 = 75$ MB

**Step 3: All-Gather**, again $N - 1$ steps of one chunk.

$3 \times 25 = 75$ MB

**Step 4: the total sent by one worker.**

$75 + 75 = 150$ MB

**Check with the closed formula** $2 \cdot \frac{N - 1}{N} \cdot M$:

$2 \times \frac{4 - 1}{4} \times 100 = 2 \times \frac{3}{4} \times 100 = 2 \times 0.75 \times 100 = 1.5 \times 100 = 150$

**Why the other options are wrong:**
- A, 200.00 MB: $2 \times 100 = 200$ sends the whole gradient in each phase. Each worker sends only $N - 1$ of the $N$ chunks per phase.
- B, 75.00 MB: this counts Scatter-Reduce only. After it each worker holds just one summed chunk, so All-Gather must send another 75 MB.
- D, 300.00 MB: $3 \times 100 = 300$ sends the whole 100 MB at each of the 3 steps of one phase, instead of one 25 MB chunk.

**Correct Answer:** C. 150.00 MB

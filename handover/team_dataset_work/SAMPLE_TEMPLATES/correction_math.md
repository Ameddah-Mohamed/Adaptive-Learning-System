id: sample-correction_math
slot: SAMPLE
record_type: correction
task_type: calculation
chapter: 3
lo_ids: ["3.2"]
topic: Bigram maximum likelihood
structure: count table then formula then substitution
difficulty: beginner
request_style: none
answer_key.type: number
answer_key.value: 0.5
provenance.author: lead
provenance.created: 2026-12-25
provenance.method: program_generated
provenance.ai_tool: ChatGPT
provenance.sources: [{"doc": "ch03", "pdf_pages": [16, 17]}]
original.id: v3-sample
original.defects: ["packed_step"]
original.change: Separate the counts and substitution before evaluating.
verification.status: draft
verification.author_check: 
verification.notes: AI-authored illustrative draft; source page extraction checked by AI, pending lead verification and independent human review.

=== user ===
An event log is tokenized into one sequence: mist fern mist reed mist reed mist clay. Estimate the unsmoothed bigram probability of reed immediately after mist. Count only transitions with an observed successor.

=== assistant ===
For a bigram MLE, divide the number of matching transitions by the total number of transitions from the given preceding token.

List the successors of mist:

| Successor | Count |
|---|---:|
| fern | 1 |
| reed | 2 |
| clay | 1 |

There are $1+2=3$ transitions to fern or reed, and $3+1=4$ transitions from mist altogether.

Use $P(w\mid h)=\frac{C(h,w)}{C(h)}$.

Substitute the counts: $P(\text{reed}\mid\text{mist})=\frac{2}{4}$.

Evaluate $2/4=0.5$. This is the fraction of observed transitions from mist that go to reed.

**Result:** 0.5


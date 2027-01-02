id: team-mohammed-ext-001
slot: MOH-E01
record_type: extension
task_type: multi_step_exercise
chapter: 2
lo_ids: ["2.6"]
topic: Byte-pair encoding: token learner and segmenter
structure: multi_step_exercise
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 56
provenance.author: mohammed
provenance.created: 2027-01-02
provenance.method: ai_draft_human_edited
provenance.ai_tool: Gemini (Google)
provenance.sources: [{"doc": "ch02", "pdf_pages": [47, 48, 49, 50, 51, 52, 55]}]
verification.status: author_checked
verification.author_check: Reviewed the BPE merge counts, test segmentation, and total weighted tokens against the cited Ch02 slides.
verification.notes: 

# TASK: Learn three BPE merges from a five-word corpus with counts. Recount the pairs after every merge.

=== user ===
Corpus with counts: `play` (7), `plays` (5), `stay` (4), `clay` (2), `stop` (1).
1. Append `_`, split into characters, and learn 3 BPE merges (recount pairs after each merge).
2. Segment `plays`, and find the total weighted tokens remaining.

=== assistant ===
**1. Initial split:** `p l a y _` (7), `p l a y s _` (5), `s t a y _` (4), `c l a y _` (2), `s t o p _` (1).

**Merge 1.** Pair counts: `(a, y)`: $7+5=12$, $12+4=16$, $16+2=18$; `(l, a)`: $7+5=12$, $12+2=14$; `(y, _)`: $7+4=11$, $11+2=13$; `(p, l)`: $7+5=12$; `(y, s)`, `(s, _)`, `(s, t)`: 5 each.
Merge `(a, y) -> ay` (18): `p l ay _` (7), `p l ay s _` (5), `s t ay _` (4), `c l ay _` (2), `s t o p _` (1).

**Merge 2.** Recount: `(l, ay)`: $7+5=12$, $12+2=14$; `(ay, _)`: $7+4=11$, $11+2=13$; `(p, l)`: $7+5=12$; `(ay, s)`, `(s, _)`, `(s, t)`: 5 each.
Merge `(l, ay) -> lay` (14): `p lay _` (7), `p lay s _` (5), `s t ay _` (4), `c lay _` (2), `s t o p _` (1).

**Merge 3.** Recount: `(p, lay)`: $7+5=12$; `(lay, _)`: $7+2=9$; `(lay, s)`, `(s, _)`, `(s, t)`: 5 each; `(t, ay)`: 4.
Merge `(p, lay) -> play` (12): `play _` (7), `play s _` (5), `s t ay _` (4), `c lay _` (2), `s t o p _` (1).

**2. Segment `plays`:** `p l a y s _` $\to$ `p l ay s _` $\to$ `p lay s _` $\to$ `play s _` (3 tokens: `play`, `s`, `_`).

**3. Weighted tokens:** `play _` ($2\times 7=14$), `play s _` ($3\times 5=15$), `s t ay _` ($4\times 4=16$), `c lay _` ($3\times 2=6$), `s t o p _` ($5\times 1=5$).
Total: $14+15=29$, $29+16=45$, $45+6=51$, $51+5=56$.
Check: initial $35+30=65$, $65+20=85$, $85+10=95$, $95+5=100$; merges removed $18+14=32$, $32+12=44$, and $100-44=56$.

**Result:** 56

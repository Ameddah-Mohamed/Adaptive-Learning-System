id: team-mohammed-ext-002
slot: MOH-E02
record_type: extension
task_type: multi_step_exercise
chapter: 2
lo_ids: ["2.8"]
topic: Minimum edit distance: DP table, backtrace, alignment, complexity, weighted variant
structure: multi_step_exercise
difficulty: advanced
request_style: none
answer_key.type: number
answer_key.value: 4
provenance.author: mohammed
provenance.created: 2027-01-02
provenance.method: ai_draft_human_edited
provenance.ai_tool: Gemini (Google)
provenance.sources: [{"doc": "ch02", "pdf_pages": [74, 75, 76, 80, 81, 82, 83, 84]}]
verification.status: author_checked
verification.author_check: Reviewed the DP recurrence, full distance table, and alignment backtrace against the cited Ch02 slides.
verification.notes: 

# TASK: Fill the complete edit-distance table for two words (insert 1, delete 1, substitute 2), then trace back one alignment.

=== user ===
Compute the Levenshtein minimum edit distance between `DRIVE` ($n=5$) and `BRIEF` ($m=5$) with insert cost 1, delete cost 1, substitute cost 2 (match 0).
1. Fill the $(n+1) \times (m+1)$ DP table $D(i, j)$.
2. Trace back one optimal alignment and state the complexity.

=== assistant ===
Base cases: $D(i, 0) = i$, $D(0, j) = j$. For $i,j \ge 1$, $D(i,j)$ takes the minimum of delete $D(i-1,j)+1$, insert $D(i,j-1)+1$, and diagonal $D(i-1,j-1) + \text{sub}$ ($0$ if $X_i=Y_j$, else $2$).

Key cell checks:
- $D(1,1)$ (`D`$\ne$`B`): delete $1+1=2$, insert $1+1=2$, sub $0+2=2 \Rightarrow 2$.
- $D(2,2)$ (`R`=`R`): match $2+0=2 < 3+1=4$.
- $D(3,3)$ (`I`=`I`): match $2+0=2 < 3+1=4$.
- $D(4,3)$ (`V`$\ne$`I`): delete $2+1=3 < 4+1=5$.
- $D(5,4)$ (`E`=`E`): match $3+0=3 < 4+1=5$.
- $D(5,5)$ (`E`$\ne$`F`): insert $3+1=4 < 5+1=6$.

| $i \backslash j$ | `#` | `B` | `R` | `I` | `E` | `F` |
|---|---|---|---|---|---|---|
| `#` | 0 | 1 | 2 | 3 | 4 | 5 |
| `D` | 1 | 2 | 3 | 4 | 5 | 6 |
| `R` | 2 | 3 | 2 | 3 | 4 | 5 |
| `I` | 3 | 4 | 3 | 2 | 3 | 4 |
| `V` | 4 | 5 | 4 | 3 | 4 | 5 |
| `E` | 5 | 6 | 5 | 4 | 3 | 4 |

**Backtrace** from $(5,5)$ to $(0,0)$: $(5,5)\leftarrow(5,4)$ ins `F` ($+1$), $(5,4)\leftarrow(4,3)$ match `E`, $(4,3)\leftarrow(3,3)$ del `V` ($+1$), $(3,3)\leftarrow(2,2)$ match `I`, $(2,2)\leftarrow(1,1)$ match `R`, $(1,1)\leftarrow(0,0)$ sub `D`$\to$`B` ($+2$).
```text
Source: D R I V E -
Target: B R I - E F
Ops:    S M M D M I
```
Check: $2+1=3$, $3+1=4$. Complexity: $O(n \cdot m)$ time and $O(n \cdot m)$ space.

**Result:** 4

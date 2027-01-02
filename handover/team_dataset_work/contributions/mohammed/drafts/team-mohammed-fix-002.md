id: team-mohammed-fix-002
slot: MOH-C02
record_type: correction
task_type: calculation_mcq
chapter: 2
lo_ids: ["2.8"]
topic: Levenshtein Distance with Uniform Costs
structure: default
difficulty: intermediate
request_style: none
answer_key.type: choice
answer_key.choice: C
provenance.author: mohammed
provenance.created: 2027-01-02
provenance.method: human_written
provenance.ai_tool: null
provenance.sources: [{"doc": "ch02", "pdf_pages": [74, 75, 76, 80, 82]}]
original.id: v3-bank-EX-ED-02
original.defects: ["no_computed_step", "table_not_shown"]
original.change: Added row-by-row DP step calculations with uniform substitution cost 1, the complete 7x8 table, the optimal edit sequence, and elimination of wrong choices.
verification.status: author_checked
verification.author_check: Recomputed all 56 cells of the kitten-to-sitting DP table under uniform cost 1 and verified the 3-edit alignment.
verification.notes: Full 7x8 DP table and row-by-row step computations are required by the correction task.

# TASK: Show every computation; show the table (family EX-ED). Use another layout or route than in the first correction of this family.
# The question and the V3.1 answer are in shown/team-mohammed-fix-002.txt. The build step adds the question.

=== assistant ===
With uniform costs (Insertion $= 1$, Deletion $= 1$, Substitution $= 1$, Match $= 0$), let $X = \text{kitten}$ ($n=6$) and $Y = \text{sitting}$ ($m=7$). Starting from $D(i,0)=i$ and $D(0,j)=j$, each cell is $D(i,j) = \min(D(i-1,j)+1,\; D(i,j-1)+1,\; D(i-1,j-1)+c)$, where $c=0$ if $X[i]=Y[j]$ else $1$.

**Row-by-row computation:**
- **Row 1 (`k`):** No character in `sitting` matches `k`. For $D(1,1)$, delete $1+1=2$, insert $1+1=2$, sub $0+1=1$, giving $\min(2,2,1)=1$; each following column increments by 1 via insertion: $[1, 1, 2, 3, 4, 5, 6, 7]$.
- **Row 2 (`i`):** At $j=2$ (`i` $=$ `i`), delete $2+1=3$, insert $2+1=3$, match $1+0=1$, giving $\min(3,3,1)=1$. At $j=3$, insert $1+1=2$ wins over delete $3+1=4$ and sub $2+1=3$, giving $[2, 2, 1, 2, 3, 4, 5, 6]$.
- **Row 3 (`t`):** At $j=3$ (`t` $=$ `t`), match $1+0=1$ beats delete $2+1=3$ and insert $2+1=3$, giving $1$. At $j=4$, insert $1+1=2$ ties match $2+0=2$, giving $[3, 3, 2, 1, 2, 3, 4, 5]$.
- **Row 4 (`t`):** At $j=4$ (`t` $=$ `t`), match $1+0=1$ beats $2+1=3$, giving $[4, 4, 3, 2, 1, 2, 3, 4]$.
- **Row 5 (`e`):** At $j=5$ (`e` $\ne$ `i`), sub $1+1=2$ beats delete $2+1=3$ and insert $2+1=3$, giving $[5, 5, 4, 3, 2, 2, 3, 4]$.
- **Row 6 (`n`):** At $j=6$ (`n` $=$ `n`), match $2+0=2$ beats $3+1=4$. At $j=7$ (`n` $\ne$ `g`), insert $2+1=3$ beats delete $4+1=5$ and sub $3+1=4$, giving $D(6,7) = 3$.

**Complete DP table:**

```text
    # s i t t i n g
#   0 1 2 3 4 5 6 7
k   1 1 2 3 4 5 6 7
i   2 2 1 2 3 4 5 6
t   3 3 2 1 2 3 4 5
t   4 4 3 2 1 2 3 4
e   5 5 4 3 2 2 3 4
n   6 6 5 4 3 3 2 3
```

**Edit sequence:** substitute `k`$\to$`s` ($+1$), match `itt`, substitute `e`$\to$`i` ($+1$), match `n`, insert `g` ($+1$): $1+1=2$, $2+1=3$.

**Eliminating wrong choices:**
- **B (2):** Impossible because `sitting` is 1 character longer than `kitten` (at least 1 insertion) and differs at both `k`/`s` and `e`/`i`.
- **A (4) and D (5):** Occur if substitutions are weighted at cost 2 instead of 1 (which would give $2+2=4$, $4+1=5$) or if a substitution is split into deletion plus insertion.

**Correct Answer:** C. 3


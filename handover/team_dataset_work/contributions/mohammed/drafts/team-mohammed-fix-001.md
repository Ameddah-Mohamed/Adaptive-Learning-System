id: team-mohammed-fix-001
slot: MOH-C01
record_type: correction
task_type: calculation_mcq
chapter: 2
lo_ids: ["2.8"]
topic: Minimum Edit Distance (Levenshtein)
structure: default
difficulty: intermediate
request_style: none
answer_key.type: choice
answer_key.choice: C
provenance.author: mohammed
provenance.created: 2027-01-02
provenance.method: human_written
provenance.ai_tool: null
provenance.sources: [{"doc": "ch02", "pdf_pages": [74, 75, 76, 77, 78, 79, 80, 81, 82, 83]}]
original.id: v3-bank-EX-ED-01
original.defects: ["no_computed_step", "table_not_shown"]
original.change: Added the full Levenshtein DP recurrence, complete 10x10 distance table, key cell calculations, backtrace alignment, and distraction analysis.
verification.status: author_checked
verification.author_check: Recomputed the full 10x10 edit distance matrix and backtrace path against Chapter 02 slides 74 to 83.
verification.notes: Full 10x10 DP table and key cell steps are required by the correction task.

# TASK: Show every computation; show the table (family EX-ED).
# The question and the V3.1 answer are in shown/team-mohammed-fix-001.txt. The build step adds the question.

=== assistant ===
**1. Dynamic programming recurrence.** Let $X = \text{intention}$ ($n=9$) be rows and $Y = \text{execution}$ ($m=9$) be columns. Initialize $D(i,0) = i$ and $D(0,j) = j$. For $1 \le i \le 9$ and $1 \le j \le 9$, compute:
$D(i,j) = \min(D(i-1,j)+1,\; D(i,j-1)+1,\; D(i-1,j-1) + c_{\text{sub}})$,
where $c_{\text{sub}} = 0$ if $X[i] = Y[j]$ and $c_{\text{sub}} = 2$ if $X[i] \ne Y[j]$.

**2. Complete DP table $D(i,j)$:**

```text
    #  e  x  e  c  u  t  i  o  n
#   0  1  2  3  4  5  6  7  8  9
i   1  2  3  4  5  6  7  6  7  8
n   2  3  4  5  6  7  8  7  8  7
t   3  4  5  6  7  8  7  8  9  8
e   4  3  4  5  6  7  8  9 10  9
n   5  4  5  6  7  8  9 10 11 10
t   6  5  6  7  8  9  8  9 10 11
i   7  6  7  8  9 10  9  8  9 10
o   8  7  8  9 10 11 10  9  8  9
n   9  8  9 10 11 12 11 10  9  8
```

**3. Key cell and backtrace calculations.**
- $D(1,1)$ (`i` $\ne$ `e`): delete $1+1=2$, insert $1+1=2$, sub $0+2=2$; $\min(2,2,2)=2$.
- $D(4,1)$ (`e` $=$ `e`): delete $3+1=4$, insert $4+1=5$, match $3+0=3$; $\min(4,5,3)=3$.
- $D(4,3)$ (`e` $=$ `e`): delete $6+1=7$, insert $4+1=5$, match $5+0=5$; $\min(7,5,5)=5$.
- $D(6,6)$ (`t` $=$ `t`): delete $9+1=10$, insert $9+1=10$, match $8+0=8$; $\min(10,10,8)=8$.
- $D(7,7)$ (`i` $=$ `i`): delete $9+1=10$, insert $9+1=10$, match $8+0=8$; $\min(10,10,8)=8$.
- $D(8,8)$ (`o` $=$ `o`): delete $9+1=10$, insert $9+1=10$, match $8+0=8$; $\min(10,10,8)=8$.
- $D(9,9)$ (`n` $=$ `n`): delete $9+1=10$, insert $9+1=10$, match $8+0=8$; $\min(10,10,8)=8$.

Optimal alignment from backtrace: delete `i` ($+1$), sub `n`$\to$`e` ($+2$), sub `t`$\to$`x` ($+2$), match `e`, insert `c` ($+1$), sub `n`$\to$`u` ($+2$), match `tion`. Total: $1+2=3$, $3+2=5$, $5+1=6$, $6+2=8$.

**4. Why the other options are wrong.**
- **A (7):** Underestimates the cost by omitting one required insertion or deletion (since `'inte'` to `'execu'` needs 1 deletion, 1 insertion, and 3 substitutions).
- **B (9) and D (10):** Overcount the edits (for example, deleting and inserting instead of aligning the shared `'e'` and `'tion'` suffix optimally gives 9 or 10).

**Correct Answer:** C. 8


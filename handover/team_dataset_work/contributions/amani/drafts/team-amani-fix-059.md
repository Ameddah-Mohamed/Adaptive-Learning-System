id: team-amani-fix-059
slot: AMA-C59
record_type: correction
task_type: misconception_correction
chapter: 12
lo_ids: ["12.5", "12.7"]
topic: Retrieval Evaluation
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: Precision@10 only counts the relevant documents among the top 10, in any order; average precision depends on their positions.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch12", "pdf_pages": [22, 23, 30, 31]}]
original.id: v3-concept-ir-metrics-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right about Precision@10, why it ignores the order inside the top 10, a counterexample with average precision, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-059.txt. The build step adds the question.

=== assistant ===
You are right that Precision@10 looks at the top of the ranking: a relevant document at rank 11 does not count, and one at rank 3 does. But inside the top 10, the order makes no difference.

Precision@10 is the number of relevant documents among the first 10 results, divided by 10. A relevant document at rank 1 and one at rank 10 add exactly the same amount. The slides point out this weakness: precision and recall alone do not prefer a system that ranks the relevant documents higher.

**Average precision** does. It measures the precision at each rank where a relevant document appears, and averages these values. A relevant document found late lowers the precision measured at its rank.

**A counterexample.** Two systems each return 3 relevant documents in their top 10, so both have Precision@10 $= 3/10 = 0.3$.

- System A puts them at ranks 1, 2 and 3. The precisions at these ranks are $1/1 = 1$, $2/2 = 1$ and $3/3 = 1$, so $AP = (1 + 1 + 1)/3 = 3/3 = 1$.
- System B puts them at ranks 8, 9 and 10. The precisions are $1/8 = 0.125$, $2/9 \approx 0.222$ and $3/10 = 0.3$, so $AP = (0.125 + 0.222 + 0.3)/3 \approx 0.647/3 \approx 0.216$.

Precision@10 cannot tell the two systems apart; average precision can.

**Check yourself:** system C returns its 2 relevant documents at ranks 1 and 10, and system D at ranks 5 and 6. What is Precision@10 for each, and which one has the higher average precision?

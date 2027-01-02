id: team-amani-ext-022
slot: AMA-E22
record_type: extension
task_type: tutoring_dialogue
chapter: 4
lo_ids: ["4.7"]
topic: Evaluation: confusion matrix, precision, recall, F1, micro vs macro averaging
structure: tutoring_dialogue:wrong_method
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: Macro-averaged precision = (0.9 + 0.667 + 0.25)/3 ≈ 0.606; the student's 0.75 is the micro average.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch04", "pdf_pages": [65, 66]}]
dialogue.student_state: wrong_method
dialogue.misconception: Pools the counts of all classes and calls the result the macro average; pooling gives the micro average.
dialogue.depends_on_earlier_turn: The tutor's last answer compares the student's pooled value 0.75 from turn 1 with the macro average and the changed values from turn 2.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student shows work with a wrong idea. Name the idea, ask a question that exposes it, let the student repair the work, then confirm.

=== user ===
3 classes. sports: TP 90, FP 10. politics: TP 40, FP 20. science: TP 5, FP 15. macro precision: i added everything, TP = 135 and FP = 45, so 135/180 = 0.75. is that ok?

=== assistant ===
Your sums and your division are right, but $\frac{135}{180}$ is the **micro** average: pooling the counts of all classes and computing one precision. The macro average works the other way round.

Before you fix it, a test of what your number measures. Suppose the science classifier got even worse: TP 0 and FP 20. Recompute your pooled value. Then look at the precision of science alone. Does your number show how bad science has become?

=== user ===
pooled: TP 130, FP 50, so 130/180 = 0.722, barely moved. but science alone went from 5/20 = 0.25 to 0. so the pooled one hides science because it's small

=== assistant ===
Exactly. Sports has 100 predictions and science only 20, so the pooled number is dominated by the big class. The slides make the same point: the micro average is dominated by the more frequent class.

The macro average gives every class the same weight: compute the precision of each class first, then take their plain mean. Do it for the original counts.

=== user ===
sports 90/100 = 0.9, politics 40/60 = 0.667, science 0.25. mean is (0.9 + 0.667 + 0.25)/3 = 0.606

=== assistant ===
That is the macro average:

$\frac{0.9 + 0.667 + 0.25}{3} = \frac{1.817}{3} \approx 0.606$

It is lower than the micro average 0.75 because the weak science class now counts as much as sports. Use the macro average when every class matters equally, for example when the rare class is the one you care about; the micro average tells you how good the predictions are overall.

**Result:** macro-averaged precision $\approx 0.606$; the pooled $0.75$ is the micro average

id: sample-extension_grading
slot: SAMPLE
record_type: extension
task_type: submission_assessment
chapter: 4
lo_ids: ["4.7"]
topic: Precision rubric with partial credit
structure: criterion-level JSON
difficulty: beginner
request_style: format
answer_key.type: number
answer_key.value: 3
provenance.author: lead
provenance.created: 2026-12-25
provenance.method: program_generated
provenance.ai_tool: ChatGPT
provenance.sources: [{"doc": "ch04", "pdf_pages": [58, 61]}]
verification.status: draft
verification.author_check: 
verification.notes: AI-authored illustrative draft; source page extraction checked by AI, pending lead verification and independent human review.

=== user ===
Grade this submission out of five: TP count 1 point, FP count 1 point, precision setup 2 points (1 for identifying TP as numerator, 1 for correct denominator), final numeric precision 1 point. Gold labels [P,P,P,P,N,N], predictions [P,P,N,N,P,N]. Student: "TP is 2, FP is 1. Precision is TP/(TP+FN), so 2/(2+2)=0.5." Return the grading JSON.

=== assistant ===
{
  "earned_score": 3,
  "total_score": 5,
  "criteria_breakdown": [
    {
      "criterion": "Count true positives",
      "max_points": 1,
      "points_awarded": 1,
      "status": "passed",
      "comment": "Correctly counts two true positives."
    },
    {
      "criterion": "Compute false positives",
      "max_points": 1,
      "points_awarded": 1,
      "status": "passed",
      "comment": "Correctly counts one false positive."
    },
    {
      "criterion": "Set up precision",
      "max_points": 2,
      "points_awarded": 1,
      "status": "partial",
      "comment": "Names precision but uses the false-negative count instead of false positives in the denominator."
    },
    {
      "criterion": "Final numerical precision",
      "max_points": 1,
      "points_awarded": 0,
      "status": "failed",
      "comment": "Reports one half rather than the correct two thirds from the predicted-positive count."
    }
  ],
  "strengths": [
    "Correct true-positive and false-positive counts."
  ],
  "weaknesses": [
    "Confuses the precision denominator with the recall denominator."
  ],
  "actionable_feedback": [
    "Add the true positives and false positives, then divide two by that sum."
  ]
}


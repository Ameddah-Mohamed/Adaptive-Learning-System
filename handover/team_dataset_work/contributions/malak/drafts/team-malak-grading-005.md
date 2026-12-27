id: team-malak-grading-005
slot: MAL-G05
record_type: extension
task_type: submission_assessment
chapter: 12
lo_ids: ["12.4"]
topic: Stop words and the inverted index
structure: submission_assessment
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 2
provenance.author: malak
provenance.created: 2026-12-27
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch12", "pdf_pages": [10, 20, 21]}]
verification.status: author_checked
verification.author_check: Checked the submission against the three documents, recounted the postings and confirmed each criterion and the total.
verification.notes: Postings right, df equated with the total and justified that way, as FEEDBACK_PILOT.md specifies for 2/4.

# TASK: Write a short 2/4 attempt and specific feedback. See FEEDBACK_PILOT.md.

=== user ===
### Problem Statement:
After lowercasing, D1 is 'rain rain falls', D2 is 'snow falls', D3 is 'rain stops'. Give the postings of rain with counts, its document frequency, and explain how document frequency differs from occurrences.

### Marking Scheme:
One point each for the correct document set, per-document counts, document frequency, and the distinction between documents and occurrences. Grade each criterion independently.

### Student Submission:
rain → D1 [2], D3 [1]
df = 3, because df is the total number of times rain occurs (2 + 1).

### Instructions:
Grade the submission and return the required JSON.

=== assistant ===
{
  "earned_score": 2,
  "total_score": 4,
  "criteria_breakdown": [
    {
      "criterion": "Document set",
      "max_points": 1,
      "points_awarded": 1,
      "status": "passed",
      "comment": "Only D1 and D3 are listed, and rain occurs in exactly those two."
    },
    {
      "criterion": "Per-document counts",
      "max_points": 1,
      "points_awarded": 1,
      "status": "passed",
      "comment": "Two in D1 and one in D3, both right."
    },
    {
      "criterion": "Document frequency",
      "max_points": 1,
      "points_awarded": 0,
      "status": "failed",
      "comment": "Gives df = 3; the postings list has two documents, so df = 2."
    },
    {
      "criterion": "Documents vs occurrences",
      "max_points": 1,
      "points_awarded": 0,
      "status": "failed",
      "comment": "Justifies df as the total number of occurrences, so the explanation itself states the wrong distinction."
    }
  ],
  "strengths": [
    "The postings list and its counts are fully correct."
  ],
  "weaknesses": [
    "Document frequency is computed as the total number of occurrences."
  ],
  "actionable_feedback": "Your postings already hold the answer: count the entries, D1 and D3, to get df = 2, and keep 2 + 1 = 3 as the number of occurrences. The two lost points are for separate criteria: one for the wrong df value, one for the explanation, which states that df is the total."
}

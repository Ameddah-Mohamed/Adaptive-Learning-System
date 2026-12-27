id: team-malak-grading-001
slot: MAL-G01
record_type: extension
task_type: submission_assessment
chapter: 12
lo_ids: ["12.4"]
topic: Stop words and the inverted index
structure: submission_assessment
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 4
provenance.author: malak
provenance.created: 2026-12-27
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch12", "pdf_pages": [10, 20, 21]}]
verification.status: author_checked
verification.author_check: Checked the submission against the three documents, recounted the postings and confirmed each criterion and the total.
verification.notes: Expected: postings D1 [2], D3 [1]; df 2; 3 occurrences.

# TASK: Write a short 4/4 attempt and specific feedback. See FEEDBACK_PILOT.md.

=== user ===
### Problem Statement:
After lowercasing, D1 is 'rain rain falls', D2 is 'snow falls', D3 is 'rain stops'. Give the postings of rain with counts, its document frequency, and explain how document frequency differs from occurrences.

### Marking Scheme:
One point each for the correct document set, per-document counts, document frequency, and the distinction between documents and occurrences. Grade each criterion independently.

### Student Submission:
rain → D1: 2, D3: 1
df(rain) = 2
df counts the documents that contain rain (2); occurrences count every time it appears (2 + 1 = 3).

### Instructions:
Grade the submission and return the required JSON.

=== assistant ===
{
  "earned_score": 4,
  "total_score": 4,
  "criteria_breakdown": [
    {
      "criterion": "Document set",
      "max_points": 1,
      "points_awarded": 1,
      "status": "passed",
      "comment": "D1 and D3 are exactly the documents that contain rain."
    },
    {
      "criterion": "Per-document counts",
      "max_points": 1,
      "points_awarded": 1,
      "status": "passed",
      "comment": "Two in D1 and one in D3 match the texts."
    },
    {
      "criterion": "Document frequency",
      "max_points": 1,
      "points_awarded": 1,
      "status": "passed",
      "comment": "df = 2, the number of documents containing rain."
    },
    {
      "criterion": "Documents vs occurrences",
      "max_points": 1,
      "points_awarded": 1,
      "status": "passed",
      "comment": "Contrasts 2 documents with 3 occurrences, which is the distinction asked for."
    }
  ],
  "strengths": [
    "Correct postings with counts.",
    "A short, precise contrast between documents and occurrences."
  ],
  "weaknesses": [],
  "actionable_feedback": "Nothing is missing. As a next step, use df = 2 to compute the inverse document frequency of rain, log10(3/2)."
}

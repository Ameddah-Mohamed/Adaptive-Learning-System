id: team-malak-grading-006
slot: MAL-G06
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
verification.notes: Same postings and same df error as G05, explained in detail.

# TASK: Write a long 2/4 attempt and specific feedback. See FEEDBACK_PILOT.md.

=== user ===
### Problem Statement:
After lowercasing, D1 is 'rain rain falls', D2 is 'snow falls', D3 is 'rain stops'. Give the postings of rain with counts, its document frequency, and explain how document frequency differs from occurrences.

### Marking Scheme:
One point each for the correct document set, per-document counts, document frequency, and the distinction between documents and occurrences. Grade each criterion independently.

### Student Submission:
First the postings. After lowercasing:
- D1 'rain rain falls' has rain twice.
- D2 'snow falls' has no rain.
- D3 'rain stops' has rain once.
So rain → D1 [2] → D3 [1].
Now the document frequency. The document frequency of a term is how many times it occurs in the document collection, so I add the counts from the postings: 2 + 1 = 3, and df(rain) = 3.
Occurrences are the same idea: they are the individual appearances of the term, and df is just their total over all the documents.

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
      "comment": "The answer checks all three texts and keeps D1 and D3, leaving out D2."
    },
    {
      "criterion": "Per-document counts",
      "max_points": 1,
      "points_awarded": 1,
      "status": "passed",
      "comment": "The counts are right: rain appears twice in D1 and once in D3."
    },
    {
      "criterion": "Document frequency",
      "max_points": 1,
      "points_awarded": 0,
      "status": "failed",
      "comment": "Adds the counts to get df = 3; df counts the two documents, so df = 2."
    },
    {
      "criterion": "Documents vs occurrences",
      "max_points": 1,
      "points_awarded": 0,
      "status": "failed",
      "comment": "Defines df as the total of the occurrences, so the explanation states the wrong distinction."
    }
  ],
  "strengths": [
    "Checks every document and builds the postings with correct counts."
  ],
  "weaknesses": [
    "Document frequency is defined and computed as the total number of occurrences."
  ],
  "actionable_feedback": "Everything up to the postings is right. For df, count the documents in the postings list, D1 and D3, which gives 2; the sum 2 + 1 = 3 is the number of occurrences. Losing the df value and the explanation are two separate criteria, each judged on its own."
}

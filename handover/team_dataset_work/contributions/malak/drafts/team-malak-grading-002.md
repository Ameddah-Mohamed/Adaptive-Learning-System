id: team-malak-grading-002
slot: MAL-G02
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

# TASK: Write a long 4/4 attempt and specific feedback. See FEEDBACK_PILOT.md.

=== user ===
### Problem Statement:
After lowercasing, D1 is 'rain rain falls', D2 is 'snow falls', D3 is 'rain stops'. Give the postings of rain with counts, its document frequency, and explain how document frequency differs from occurrences.

### Marking Scheme:
One point each for the correct document set, per-document counts, document frequency, and the distinction between documents and occurrences. Grade each criterion independently.

### Student Submission:
I go through each document after lowercasing:
- D1 'rain rain falls' contains rain twice.
- D2 'snow falls' doesn't contain it.
- D3 'rain stops' contains it once.
So the postings list is rain → D1 [2] → D3 [1].
The document frequency is the number of documents in the postings list, so df(rain) = 2.
This is different from the number of occurrences: rain occurs 2 + 1 = 3 times in total, but those occurrences are spread over only 2 documents. df counts each document once, however many times the word appears in it, which is why D1 counts as 1 for df even though rain appears in it twice.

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
      "comment": "D1 and D3 are listed and D2 is correctly left out."
    },
    {
      "criterion": "Per-document counts",
      "max_points": 1,
      "points_awarded": 1,
      "status": "passed",
      "comment": "Two occurrences in D1 and one in D3, both right."
    },
    {
      "criterion": "Document frequency",
      "max_points": 1,
      "points_awarded": 1,
      "status": "passed",
      "comment": "df = 2, taken from the length of the postings list."
    },
    {
      "criterion": "Documents vs occurrences",
      "max_points": 1,
      "points_awarded": 1,
      "status": "passed",
      "comment": "Explains that 3 occurrences fall in 2 documents and that D1 counts once for df."
    }
  ],
  "strengths": [
    "Checks every document, including the one without rain.",
    "Uses D1 as a concrete example of why df and occurrences differ."
  ],
  "weaknesses": [],
  "actionable_feedback": "Nothing is missing. As a next step, compute the inverse document frequency of rain, log10(3/2), and compare it with that of falls, which also has df = 2."
}

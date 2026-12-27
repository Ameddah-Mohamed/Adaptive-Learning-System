id: team-malak-grading-004
slot: MAL-G04
record_type: extension
task_type: submission_assessment
chapter: 12
lo_ids: ["12.4"]
topic: Stop words and the inverted index
structure: submission_assessment
difficulty: intermediate
request_style: none
answer_key.type: number
answer_key.value: 0
provenance.author: malak
provenance.created: 2026-12-27
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch12", "pdf_pages": [10, 20, 21]}]
verification.status: author_checked
verification.author_check: Checked the submission against the three documents, recounted the postings and confirmed each criterion and the total.
verification.notes: Same four independent errors as G03, argued at length.

# TASK: Write a long 0/4 attempt and specific feedback. See FEEDBACK_PILOT.md.

=== user ===
### Problem Statement:
After lowercasing, D1 is 'rain rain falls', D2 is 'snow falls', D3 is 'rain stops'. Give the postings of rain with counts, its document frequency, and explain how document frequency differs from occurrences.

### Marking Scheme:
One point each for the correct document set, per-document counts, document frequency, and the distinction between documents and occurrences. Grade each criterion independently.

### Student Submission:
I went through the three documents to build the postings for rain.
Rain appears once in D1 and twice in D2, and not in D3, so the postings list is rain → D1 [1] → D2 [2].
For the document frequency I add up all the times the term appears in the collection, because that is what document frequency measures: 1 + 2 = 3, so df(rain) = 3.
So document frequency and occurrences are really the same number. df tells you how often a term is used across the documents, and here that is 3. That is why a word that appears many times in one document still has a high df.

### Instructions:
Grade the submission and return the required JSON.

=== assistant ===
{
  "earned_score": 0,
  "total_score": 4,
  "criteria_breakdown": [
    {
      "criterion": "Document set",
      "max_points": 1,
      "points_awarded": 0,
      "status": "failed",
      "comment": "The postings name D2, which reads 'snow falls' and has no rain, and miss D3."
    },
    {
      "criterion": "Per-document counts",
      "max_points": 1,
      "points_awarded": 0,
      "status": "failed",
      "comment": "One occurrence is given for D1, whose text 'rain rain falls' holds two."
    },
    {
      "criterion": "Document frequency",
      "max_points": 1,
      "points_awarded": 0,
      "status": "failed",
      "comment": "Gives df = 3 by adding occurrences; only D1 and D3 contain rain, so df = 2."
    },
    {
      "criterion": "Documents vs occurrences",
      "max_points": 1,
      "points_awarded": 0,
      "status": "failed",
      "comment": "Claims df and occurrences are the same number; df counts documents, so many uses inside one document do not raise it."
    }
  ],
  "strengths": [],
  "weaknesses": [
    "The postings list names the wrong documents.",
    "The count for D1 is wrong.",
    "The explanation reverses the distinction the question asks for."
  ],
  "actionable_feedback": "Rebuild the postings by checking each document for rain: D1 [2] and D3 [1]. Then df is the number of documents in that list, 2, while the occurrences are 2 + 1 = 3. Note your last sentence: a word used many times in one document raises its occurrences, not its df. The df criterion was judged on its own: the value 3 comes from adding occurrences, not from the document set."
}

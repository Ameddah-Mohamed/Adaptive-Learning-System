# DRAFT synthetic example; no real waiting row is quoted.
# Fictional question: Does a term occurring twice in one document have document frequency two?
# Fictional old answer: Yes, because the term appears twice.
# A human must verify the cited page, fill the decision and date, and tick only their actual checks.
id: sample-candidate
answer_sha256:
reviewer: lead
date:
decision:
checked_pages: ch12 PDF pages 10 and 20 (proposed; verify)
checks.facts_match_cited_pages: false
checks.question_is_unambiguous: false
checks.level_and_tone_fit_a_student: false
checks.judged_by_me_not_by_an_ai: false
notes: Proposed fix: distinguish the number of documents from the number of occurrences within a document.
=== corrected_answer ===
No. Document frequency counts the documents that contain a term, not the total count of occurrences. If a term appears twice in one document and nowhere else in the collection, its document frequency is one. Its term frequency in that document is two.

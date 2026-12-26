# Malak’s Wave 1 pilot, PR #14

AI-assisted technical verification of d9efb13 on 26 December 2026. This supports opening Wave 2. Yacine still needs to solve and review the current rows independently. Reviewers should complete their own solutions before reading these notes.

| Slot | Verdict | Finding and next edit |
|---|---|---|
| MAL-E01 | ACCEPT | One booking request links all six levels. The sound ambiguity and reference to the earlier restaurant show why information crosses levels. |
| MAL-E02 | MINOR REVISION | Both walks are correct. Change “has to search” to “may need to search”. In this machine the next input character determines the arrow even when two leave a state. |
| MAL-E03 | MINOR REVISION | Good partial answer. Label edit-based candidate search as one possible application. Passage [2] lists general methods. It specifies neither edit operations nor a distance. Distinguish likely intent from closest spelling. |
| MAL-E42 | MINOR REVISION | The Dr. Smith example makes the follow-up concrete. Say the folded token alone loses case, while context can help. Present retaining mid-sentence capitals as a heuristic. Qualify the claims about sentence starts and case-sensitive retrieval in the answer and key. |
| MAL-E43 | MINOR REVISION | All three snippets print the stated lists. Explain the first match before the list. In Python, dot normally excludes newline and dollar also matches before a final newline. Explain how multiline mode extends the anchors to internal lines. |

The five drafts rebuild to the submitted JSONL. The cited lecture pages support the objectives. The automaton agreed with one or more “ha” pairs followed by “!” on all strings over its alphabet through length eight. Local overlap checks found no flags. These checks cannot exclude semantic paraphrases.

Update affected drafts, recheck their answer keys and author notes, rebuild and submit with the first Wave 2 batch.

# Work distribution

<!-- table distribution -->
| member | corrections | new rows | decisions | reviews (of whom) | follow-up readings | writing (h) | reviewing (h) | reading (h) | total (h) |
|---|---|---|---|---|---|---|---|---|---|
| Mohammed | 61 | 40 | – | 105 (Amani), 14 (Yacine) | 113 | 24.1 | 11.1 | 8.9 | **44.1** |
| Amani | 63 | 42 | – | 101 (Mohammed), 12 (Yacine), 12 (Malak) | 88 | 27.0 | 11.3 | 6.5 | **44.9** |
| Yacine | 46 | 57 | – | 67 (Malak) | 88 | 26.9 | 6.2 | 7.3 | **40.4** |
| Malak | 0 | 79 | 59 | – | 0 | 29.0 | 0.0 | 0.0 | **29.0** |
| Lead | 0 | 0 | – | 77 (Yacine) | 0 | 0.0 | 7.5 | 0.0 | **7.5** |
| **Together** | 170 | 218 | 59 | 388 | 289 | 107.0 | 36.1 | 22.7 | **165.9** |
<!-- end -->

The revised estimates include transferred work. Lead hours cover only these reviews. See TEAM_UPDATE.md. A dialogue takes about five times as long as a review of a short piece of code. The times are assumptions, not measurements, and the pilot exists to correct them. Each of the 289 follow-up rows has one named reader (`assignments/readings.csv`), who never wrote the model that the row follows.

## What each person covers

<!-- table coverage -->
| member | chapters | subjects | special task |
|---|---|---|---|
| Amani | 5 (softmax), 7 to 10, 13, 15; beliefs and dialogues in 2 to 14 | neural models, decoding, parser evaluation | patient help for students who are stuck or wrong |
| Yacine | 2 to 15 | tracing, implementing, repairing code; CKY, parsing, All-Reduce | marking work that is partly right |
| Mohammed | 2 to 6 and 12 | language models, Naive Bayes, logistic regression, vectors, retrieval | solutions that can be followed line by line |
| Malak | 1 to 15 | concepts, sources, decisions on waiting rows | conversations that continue or change |
<!-- end -->

## Three waves

| wave | what | condition to go on |
|---|---|---|
| 1. Pilot | 5 slots per person, one or two of each kind of work, and their reviews | We compare real and planned times, repair unclear rules, and rebalance. **Wait for the go of the dataset lead.** |
| 2. Main work | corrections, concepts, dialogues, code, grading; then the follow-up readings | Hand in packages of 10 to 20 rows. A family can be read once its model correction is accepted. |
| 3. New exercises | the remaining 42 new mathematics and algorithm exercises | Amani’s 15 are open. After these exercises she reviews Malak’s 12 pilot rows. The other 27 exercises stay closed. |

The tools refuse a slot of a closed wave. Also closed, because their questions come from past exams or quizzes: MOH-C08, C14, C17, C39 and AMA-C19. The dataset lead opens them separately; `git pull` brings you the change.

**There are no deadlines yet.** We set them together after the pilot. Work from the top of your worklist to the bottom; finished and reviewed rows are worth more than many started ones.

## Who decides what

| question | who |
|---|---|
| Is this row right? | your reviewer. If you disagree, the dataset lead |
| May I change the topic or level of a slot? | dataset lead, before you write |
| Is a V3.1 row left out? | you propose, the dataset lead decides |
| What goes into V3.2, and when? | dataset lead, after the investigation is finished |

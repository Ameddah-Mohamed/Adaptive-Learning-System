# Project overview

## What we are building

The Adaptive Learning System is a tutor for the NLP course at ENSIA. A language model answers students' questions, explains, gives hints, checks work and grades exercises. We adapt open language models to this job by **fine-tuning**: the model sees many examples of a student's question together with a good tutor's answer, and learns to answer in that way. The quality of these examples decides what it learns.

Our example collection is called **V3.1**. It holds 2,005 examples, which we call **rows**. V3.1 is frozen: nobody changes it any more, so that earlier experiments stay comparable. Your work becomes separate files that build on it, and may later form version 3.2.

## Where everything is

You need this handbook, the ZIP that was sent with it, Git, Python and the branch below. Nothing else will be sent to you.

| | |
|---|---|
| repository | `https://github.com/Ameddah-Mohamed/Adaptive-Learning-System` |
| branch | `feat/dataset-v3.2-collaboration` |
| private ZIP with V3.1 | `nlp_team_private_v31.zip`, not on GitHub |
| set up, step by step | chapter 9 |

| on the branch | path |
|---|---|
| lecture slides | `data/raw/lectures/` |
| worklists, one per person | `handover/team_dataset_work/assignments/` |
| examples of finished rows | `handover/team_dataset_work/SAMPLE_TEMPLATES/` |
| your own folder | `handover/team_dataset_work/contributions/<you>/` |
| scripts | `handover/team_dataset_work/tools/` |

| from the ZIP, only on your computer | path |
|---|---|
| V3.1, all 2,005 rows (read only) | `handover/team_dataset_work/private_data/v31/train.jsonl` |
| the same rows in the form used for training | `nlp_sft_v3_train.jsonl` in the same folder |
| the waiting concept rows (Malak) | `handover/team_dataset_work/private_data/malak_candidates.jsonl` |
| rules for private files | `handover/team_dataset_work/private_data/READ_ME_FIRST.md` |

## Why V3.1 needs your help

We counted what V3.1 contains. These are facts about the data:

- **No row has been checked by a person**, as far as its records show. Programs and AI tools checked parts of it.
- **There are no dialogues.** Every row is one question and one answer, but a tutor has to talk with a student over several turns.
- **Many solutions skip steps.** Of 803 worked solutions, 313 press several operations into one, give a result straight after a formula, or show no computation.
- **All 108 answers about program output give the output first** and the reason afterwards.
- **Grading is black or white.** Only 16 of 141 gradings give between 35 % and 100 % of the points.
- **30 of 94 learning objectives have too few examples.** Only 10 % of the rows are for beginners.

The models that we trained on V3.1 answer fewer test questions correctly than the original models. We do **not** yet know why. The skipped steps are one possible reason among several; training settings and the format of the answers are others. The investigation is still running. These gaps are real whatever it shows, but please do not promise anyone that your work will repair the models.

## What you will do

| kind of work | meaning | rows |
|---|---|---|
| **Correction** | a better answer to a question that is already in V3.1 | 170 |
| **Extension** | a new row for something V3.1 lacks | 206 |
| **Decision** | accept, repair or reject a concept row that was written earlier | 59 |
| **Exclusion** | a proposal to leave out a bad V3.1 row, whenever you meet one | open |
| **Review** | solve a partner's row yourself, then judge it | 376 |
| **Follow-up reading** | solve and read a V3.1 row whose answer was rewritten after a model correction | 289 |

The 206 new rows are a **first extension, not the final size** of the dataset. What follows is decided after the pilot and the investigation. We ask for few rows, and good ones: new numbers in old exercises would teach little.

## Words used in this handbook

| word | meaning |
|---|---|
| row | one example: a question and its answer, or one dialogue |
| slot | one line in your worklist: exactly one row to write |
| exercise family | rows with the same question and different numbers |
| learning objective (LO) | one of 94 topics of the course, for example 4.3 *Training multinomial Naive Bayes* |
| validator; dataset lead | the script that checks form, arithmetic and code; the person who sent you this handbook |

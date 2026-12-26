# Contribution format

You write **drafts**: plain text files, one per row. A script turns them into the JSONL files that are reviewed and used. You never have to type JSON or double a LaTeX backslash.

## A draft

`pack.py start MOH-C01` creates the draft for a slot, for example `contributions/mohammed/drafts/team-mohammed-fix-001.md`. Everything the assignment fixes is already filled in. A draft has two parts:

1. **Fields**, one per line, written `key: value`. A value never continues on the next line. Lines that start with `#` are notes and are ignored.
2. **Sections**, each opened by a line such as `=== user ===`. Inside a section, write normal text, normal LaTeX (`$\frac{1}{2}$`) and normal code blocks.

For a correction, the script also writes the V3.1 question and the old answer to `shown/team-mohammed-fix-001.txt`. That file stays on your computer.

This example only shows the shape of a file. It is too simple to be a real contribution.

```text
id: team-malak-ext-000
slot: MAL-E00
record_type: extension
task_type: concept_explanation
chapter: 2
lo_ids: ["2.7"]
topic: Normalization
structure: concept_explanation
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: a stem is what rules leave over; a lemma is the dictionary form
provenance.author: malak
provenance.created: 2026-12-28
provenance.method: human_written
provenance.ai_tool: null
provenance.sources: [{"doc": "ch02", "pdf_pages": [59, 60]}]
verification.status: author_checked
verification.author_check: Compared both definitions with the slides named above.
verification.notes:

=== user ===
What is the difference between a stem and a lemma?

=== assistant ===
A **stem** is what is left after simple rules have cut or replaced word endings. It
need not be a word. A **lemma** is the dictionary form of a word ...
```

## Sections

| section | used in | content |
|---|---|---|
| `=== user ===` | all new rows | what the student writes. In a correction the script adds the question from V3.1, so leave this section out |
| `=== assistant ===` | all rows | what the tutor answers |
| `=== program ===` | code rows | a complete program that prints something. It contains the first Python block of the row exactly as shown. In a correction, the line `@v31_program` stands for the program of the V3.1 question |
| `=== expected_stdout ===` | code rows | what the program prints. Run it; do not guess |
| `=== buggy_program ===` | `code_debugging` | the same program with the student's bug. It must crash or print something else |

A `tutoring_dialogue` repeats `user` and `assistant` two to four times. All other rows have exactly one of each. The system message is added by the script.

## Fields

| field | meaning | allowed values |
|---|---|---|
| `id` | name of the row, equal to the file name | `team-<member>-fix-NNN` or `team-<member>-ext-NNN` |
| `slot` | the line of your worklist that this row fills | for example `MOH-C01` |
| `record_type` | does it replace a V3.1 answer or add a row? | `correction`, `extension` |
| `task_type` | kind of row | fixed by the slot |
| `chapter`, `lo_ids` | course chapter and learning objectives; the first objective belongs to the chapter | `1.1` to `15.1`; listed in the folder `audit/` |
| `topic` | short topic name | free text |
| `structure` | the layout in a few words, for example `table then formula` | free text |
| `difficulty` | see below | `beginner`, `intermediate`, `advanced` |
| `request_style` | does the student ask for a form of answer? | `none`, `detail` (asks for every step), `brief` (asks for a short answer), `format` (asks for a layout) |
| `answer_key.type` | what the final answer is. If it is a number, choose `number`, also in dialogues: only then can the tool see a hint that gives it away | `number`, `choice`, `text`, `code` |
| `answer_key.value` | the number, or the key idea in a few words | number or text |
| `answer_key.choice` | the correct letter, for multiple choice | `A` to `D` |
| `answer_key.tolerance` | accepted distance from a number (optional) | number |
| `provenance.author`, `.created` | you, and the date | |
| `provenance.method` | how it was written | `human_written`, `ai_draft_human_edited`, `program_generated` |
| `provenance.ai_tool` | name of the AI tool, if one was used | name or `null` |
| `provenance.sources` | pages that support the content; page number **of the PDF file** | `[{"doc": "ch04", "pdf_pages": [31, 32]}]` |
| `verification.status` | `author_checked` only when you would defend every line | `draft`, `author_checked` |
| `verification.author_check` | how you checked it | one sentence |
| `verification.notes` | reason for a warning you leave in place | free text |
| `dialogue.student_state` | role of the student in a dialogue | `stuck`, `wrong_method`, `follow_up`, `changed_question` |
| `dialogue.misconception` | the student's wrong idea; required for `wrong_method` | free text |
| `dialogue.depends_on_earlier_turn` | what a later answer has to remember | free text |
| `original.id`, `.defects` | corrections only: which V3.1 row, and what is wrong with it | filled in by the script |
| `original.change` | corrections only: what you changed | one sentence |
| `original.question_changed` | corrections only: reason, if the question itself had to change | free text; then write a `user` section |

**Difficulty.** *Beginner*: one idea, small numbers. *Intermediate*: several steps or two ideas. *Advanced*: the student has to choose the method, derive something, or join chapters.

## Rules for the answer text

- Numerical exercises end with a last line `**Result:** ...`. Multiple-choice questions end with `**Correct Answer:** B. <text of B>`, and their options stand on four lines `A.` to `D.`.
- Identify the method and explain why it fits. Show substitutions and intermediate values. Verify the result when useful, for example by checking that a distribution sums to one.
- Write each computation as `$expression = value$`. At most **two operations** lie between two written values. Put the numbers into a formula before you give its value.
- **Rounding.** Calculate with the unrounded values and round only what you write down. Never feed a rounded value into the next step as if it were exact. Show intermediate values with about four *significant* digits (0.04762, not 0.05), so that a student with a calculator gets the same final result. Write `\approx` where you rounded and `=` only where the value is exact. Round the final result as the question asks; if it does not say, three or four significant digits are enough. If the question itself tells the student to round in between, do that and say so.
- Code output questions trace the program first and end with a `text` code block: the exact output.
- Grading answers are one JSON object with the keys `earned_score`, `total_score`, `criteria_breakdown`, `strengths`, `weaknesses`, `actionable_feedback`. Each criterion has `criterion`, `max_points`, `points_awarded`, `status` (`passed`, `partial`, `failed`) and `comment`.
- Answers from course material: the question holds `### Course material (numbered):`, then passages that start with `[1]`, `[2]`, then `### Student question:`. The answer cites them as `[1]`. Write the passages **in your own words**. Do not paste slides.
- **Length.** There is no required length. The question and the level of the student decide: a definition may need two sentences, a full table a page. Leave no needed step out to be short, and add nothing to be long. Rows should differ in length, as real questions do. There is only one technical limit: the training program takes at most 1,152 tokens per row, question and answers together (roughly 500 words of plain text, fewer with formulas). The validator warns you; then split the exercise or ask the dataset lead.

## What the script produces

One JSON object per line, in the exact schema `team-1.0`. You do not edit it by hand.

```json
{"schema_version": "team-1.0",
 "id": "team-malak-ext-000", "slot": "MAL-E00", "record_type": "extension",
 "task_type": "concept_explanation", "chapter": 2, "lo_ids": ["2.7"],
 "topic": "Normalization", "structure": "concept_explanation", "difficulty": "beginner",
 "request_style": "none", "messages": [{"role": "system", "content": "@practice_tutor"},
              {"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}],
 "answer_key": {"type": "text", "value": "..."},
 "provenance": {"author": "malak", "created": "2026-12-28", "method": "human_written",
                "ai_tool": null, "sources": [{"doc": "ch02", "pdf_pages": [59, 60]}]},
 "original": null,
 "verification": {"status": "author_checked", "author_check": "...", "notes": ""}}
```

Added where needed: `dialogue`, `code_check`, and for corrections `original`, whose `answer_sha256` names the exact V3.1 answer. In a correction, `@v31_question` stands for the question, so that there is only one copy of it, the frozen one. The build script stops if you paste the text.

## Where files go

All paths start at `handover/team_dataset_work/`. The kinds stay separate, so that their effects can later be tested one by one. `SAMPLE_TEMPLATES/` shows one example of each kind of work. Its `README.md` says which file belongs to which task.

| what | where |
|---|---|
| your worklist (read only) | `assignments/<you>.csv` |
| your drafts | `contributions/<you>/drafts/*.md` |
| built from your drafts | `contributions/<you>/corrections/corrections.jsonl`, `.../extensions/extensions.jsonl` |
| your exclusion proposals | `contributions/<you>/exclusions/exclusions.jsonl` |
| your reviews; Malak's decisions | `contributions/<you>/reviews/*.md`; `contributions/malak/candidates/*.md` |
| only on your computer: texts to read | `shown/*.txt` |
| follow-up readings, from wave 2 on | `contributions/<you>/readings/` |

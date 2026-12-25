# Sample templates

The rows were first written by an AI (ChatGPT). **Follow only those that a person has checked.** Every file states its own status: `verification.status: draft` means unchecked, `author_checked` means that the dataset lead has checked every line. The review sheet and the decision sheet stay empty until a person fills them in.

`pack.py sample` checks all files. `waits` means that the tools find no fault, but a person still has to check and sign.

Samples are not training data. They count for nobody's worklist, and the export never reads this folder.

| file | shows | needed for the pilot |
|---|---|---|
| `correction_math.md` | a corrected solution with every step written | yes |
| `correction_belief.md` | a reply to a wrong belief | yes |
| `correction_trace.md` | a program traced before its output | yes |
| `correction_code_review.md` | why a correct piece of code is right | yes |
| `extension_exercise.md` | a new exercise from raw data to a decision | yes |
| `extension_concept.md` | a concept explanation with its pages | yes |
| `extension_grounded.md` | an answer that cites numbered passages | yes |
| `extension_dialogue.md` | a dialogue with a student who is stuck | yes |
| `extension_code.md` | an implementation with its test program | yes |
| `extension_debugging.md` | one realistic bug, its cause and its repair | yes |
| `review.md` | a review sheet | yes |
| `extension_grading.md` | a grading with partial credit | no, for wave 2 |
| `candidate_decision.md` | a repaired waiting row (Malak) | no, for wave 2 |

A sample shows the shape and the depth that we want. It is not a text to copy. If a sample is close to one of your exercises, choose another example and another angle.

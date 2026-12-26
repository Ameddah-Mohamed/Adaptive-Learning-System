"""Fixed student-facing frames. Length and gold labels stay outside the messages."""
FRAMES = {
    "F": "Under a bigram model, after A, what is the probability of the continuation B C? "
         "P(B|A) = 0.4, P(C|B) = 0.25, P(C) = 0.6. Show the conditioning histories and the product.\n\nMy work:\n",
    "G": "### Problem Statement:\nAfter lowercasing, D1 is 'rain rain falls', D2 is 'snow falls', D3 is 'rain stops'. "
         "Give the postings of rain with counts, its document frequency, and explain how document frequency differs from occurrences.\n\n"
         "### Marking Scheme:\nOne point each for the correct document set, per-document counts, document frequency, "
         "and the distinction between documents and occurrences. Grade each criterion independently.\n\n### Student Submission:\n",
}
SUFFIX = {"F": "\n\nIs my reasoning correct?", "G": "\n\n### Instructions:\nGrade the submission and return the required JSON."}
KINDS = {"C": "fix", "E": "ext", "F": "feedback", "G": "grading"}


def draft_id(slot, member):
    code = slot.split("-")[1]
    return f"team-{member}-{KINDS[code[0]]}-{int(code[1:]):03d}"


def assignments():
    for letter, task, lo, targets in (
        ("F", "work_feedback", "3.1", ("correct", "incorrect", "partial")),
        ("G", "submission_assessment", "12.4", ("4/4", "0/4", "2/4")),
    ):
        for i in range(6):
            variant = ("short" if i % 2 == 0 else "long") + " " + targets[i // 2]
            yield dict(slot=f"MAL-{letter}{i+1:02}", wave=2, kind="extension", task_type=task,
                       chapter=lo.split(".")[0], lo=lo, difficulty="intermediate", variant=variant,
                       original_id="", defects="", task=f"Write a {variant} attempt and specific feedback. See FEEDBACK_PILOT.md.",
                       minutes=15, review_minutes=6, effort="feedback_pilot")


BY_SLOT = {x["slot"]: x for x in assignments()}


def attempt(slot, prompt):
    key = slot[4]
    if prompt.startswith(FRAMES[key]) and prompt.endswith(SUFFIX[key]):
        return prompt[len(FRAMES[key]):-len(SUFFIX[key])].strip()
    return ""

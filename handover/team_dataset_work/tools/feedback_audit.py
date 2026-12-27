"""Training-only inventory and length diagnostics. Never edits or exports training text."""
import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
import validate as V

FEEDBACK = "work_feedback"
GRADE = "submission_assessment"


def measure(row):
    kind = row.get("task_type", row.get("category"))
    q, answer = V.question(row), row["messages"][-1]["content"].strip()
    if kind == FEEDBACK:
        if "My work:" not in q:
            raise ValueError("missing My work section")
        suffix = q.split("My work:")[-1]
        attempt = suffix.split("So my answer is")[0].removesuffix("Is my reasoning correct?").strip()
        label = row.get("verdict") or row.get("structure", "").split("/")[-1].removeprefix("feedback-")
        if label not in ("correct", "method", "slip", "incorrect", "partial"):
            label = str(row.get("answer_key", {}).get("value", "")).partition(":")[0]
        if label not in ("correct", "method", "slip", "incorrect", "partial"):
            raise ValueError("supply an independent verdict for each feedback row")
        full = label == "correct"
        opening = " ".join(V.words(answer)[:8])
    else:
        if "### Student Submission:" not in q:
            raise ValueError("missing student submission")
        attempt = suffix = q.split("### Student Submission:")[-1].split("### Instructions:")[0]
        g = json.loads(answer[answer.index("{"):answer.rindex("}")+1])
        full = g["earned_score"] == g["total_score"]
        label = f"{g['earned_score']}/{g['total_score']}"
        opening = ""
    if not attempt.strip():
        raise ValueError("empty attempt")
    return dict(id=row["id"], task=kind, label=label, full=int(full), words=len(attempt.split()),
                suffix_words=len(suffix.split()), characters=len(attempt.strip()),
                opening=V.sha(opening)[:16] if opening else "")


def best(rows, field):
    # Both orientations, including constant predictions. No cutoff is a writing target.
    return max((sum(((x[field] > cut) == bool(x["full"])) == positive for x in rows),
                ">" if positive else "<=", cut) for cut in {x[field] for x in rows} for positive in (True, False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mix", type=Path, help="private proposed training mix with independent verdict metadata")
    args = parser.parse_args()
    baseline = not args.mix
    source = V.load_v31().values() if baseline else map(json.loads, args.mix.read_text(encoding="utf-8-sig").splitlines())
    rows = [measure(x) for x in source if x.get("task_type", x.get("category")) in (FEEDBACK, GRADE)]
    if len({x["id"] for x in rows}) != len(rows):
        sys.exit("Repeated row ID")
    with (V.TEAM / "audit/v31_row_decisions.csv").open(encoding="utf-8") as f:
        audit = {x["id"]: x for x in csv.DictReader(f)}
    for kind, count, cut in [(FEEDBACK, 163, 24), (GRADE, 141, 36)]:
        part = [x for x in rows if x["task"] == kind]
        if not part or (baseline and len(part) != count):
            sys.exit(f"Unexpected inventory for {kind}")
        hits = sum((x["suffix_words"] > cut) == x["full"] for x in part)
        common = Counter(x["opening"] for x in part if x["opening"])
        print(kind, len(part), "majority", max(Counter(x["full"] for x in part).values()),
              "legacy rule hits", hits, "best word rule", best(part, "words"),
              "best character rule", best(part, "characters"), "largest opening group", max(common.values(), default=0))
    for row in rows:
        old = audit.get(row["id"], {})
        row.update(family=old.get("group", ""), prior=old.get("decision", ""), owner=old.get("worked_on_by", ""))
    V.SHOWN.mkdir(exist_ok=True)
    target = V.SHOWN / ("legacy-audit.csv" if baseline else "mix-audit.csv")
    with target.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print("Diagnostics only. No review or release decision recorded.")


if __name__ == "__main__":
    main()

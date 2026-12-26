"""Prepare private question-only files and technical diagnostics. No sign-offs."""
import argparse
import csv
import json
import sys

sys.dont_write_bytecode = True
import pack as P
import validate as V

GUIDE = {
    "trace_fix": "Trace each state and shape before stdout. Check the final block against execution.",
    "review_fix": "Check the invariant and edge cases. A passing example alone does not prove correctness.",
    "implement": "Run an independent boundary case and check the requested API, shapes and deterministic output.",
    "debug": "Reproduce the stated failure, isolate its cause, and rerun the fixed program on a second input.",
    "math_new": "Solve from givens, justify the method, substitute without early rounding and check the result.",
    "feedback_pilot": "Judge the student work before opening the key. Compare credit and the first error across the pair.",
}


def prepare(run=()):
    old = V.load_v31()
    pending = {s: V.SLOTS[s] for s, me in V.REVIEWER.items() if me == "lead"}
    if set(run) - pending.keys():
        raise SystemExit("Only lead-assigned slot IDs may be executed")
    data = {}
    for author in {x["member"] for x in pending.values()}:
        for kind in V.KINDS:
            for path in sorted((V.TEAM / "contributions" / author / kind).glob("*.jsonl")):
                for line in path.read_text(encoding="utf-8-sig").split("\n"):
                    if not line.strip():
                        continue
                    row = json.loads(line)
                    s = row["slot"]
                    if s not in pending:
                        continue
                    if s in data or not V.ID.fullmatch(row["id"]) or author != pending[s]["member"]:
                        raise ValueError(f"Check author, ID or repeated slot for {s}")
                    data[s] = V.resolve(row, old)
    folder = V.SHOWN / "lead"
    folder.mkdir(parents=True, exist_ok=True)
    models = {k for x in V.reading_rows for k in x["model_rows"].split()}
    queue = []
    for s, spec in pending.items():
        row = data.get(s)
        status = "locked" if V.refused(s) else "waiting"
        if row and not V.refused(s):
            status = "ready" if row["verification"]["status"] == "author_checked" else "draft"
        qfile, report = folder / f"{s}.txt", folder / f"{s}-technical.txt"
        for file in (qfile, report):
            file.unlink(missing_ok=True)
        checks, sheet = "", ""
        if status == "ready":
            r = V.Report()
            V.check_row(row, s, spec["member"], old, r)
            sheet = row["id"] + ".md"
            path = V.TEAM / "contributions/lead/reviews" / sheet
            prior = V.check_reviews([(s, row)], r).get(row["id"]) if path.exists() else None
            if prior:
                status = prior["decision"]
            qfile.write_text(V.question(row) + "\n", encoding="utf-8")
            code = row.get("code_check")
            execution = "not applicable"
            if code:
                execution = "not run"
                if s in run and not r.errors:
                    before = len(r.warnings)
                    V.check_code(row, s, r)
                    execution = "failed" if r.errors else "incomplete" if len(r.warnings) > before else "matched"
            checks = f"{len(r.errors)} errors / {len(r.warnings)} warnings / code {execution}"
            report.write_text("\n".join(["Technical checks only. Human judgement required.", V.row_sha(row),
                                          GUIDE[spec["effort"]], checks, *r.errors, *r.warnings,
                                          "Compare after solving: shown/" + row["id"] + ".txt"]), encoding="utf-8")
        rank = 0 if spec["wave"] == "1" else 1 if spec["original_id"] in models else 2
        queue.append((rank, s, status, spec["review_minutes"], sheet, checks))
    with (folder / "queue.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["priority", "slot", "state", "minutes", "sheet", "technical"])
        w.writerows(sorted(queue))
    return queue


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-code", nargs="+", default=[], metavar="SLOT", help="Only after inspecting each program")
    args = parser.parse_args()
    P.review("lead")
    rows = prepare(args.run_code)
    print(f"shown/lead/queue.csv — {len(rows)} assigned, {sum(x[2]=='ready' for x in rows)} ready for review")

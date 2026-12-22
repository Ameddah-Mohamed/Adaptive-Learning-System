"""Debug per-criterion fractions for eval-set entries."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.evaluator.grader import (
    SubmissionEvaluator, build_probes, _score_criterion, _submission_index,
    _hints_for,
)

evaluator = SubmissionEvaluator(use_llm=False)

ids = sys.argv[1:] or ["EVAL-SIM-ED-STRONG", "EVAL-PERP-STRONG", "EVAL-BPE-STRONG",
                       "EVAL-MHA-STRONG", "EVAL-SGNS-STRONG", "EVAL-FIN24-CKY-STRONG",
                       "EVAL-PERP-PARTIAL", "EVAL-BPE-PARTIAL", "EVAL-SIM-ED-PARTIAL"]

import json
entries = {}
with open("data/sft/grading_eval_set.jsonl", encoding="utf-8") as fh:
    for line in fh:
        e = json.loads(line)
        entries[e["id"]] = e

for eid in ids:
    e = entries[eid]
    rubric = evaluator.store.get(e["rubric_id"])
    index = _submission_index(e["student_submission"])
    print("=" * 90)
    print(f"{eid}  (instructor={e['instructor_score']})  rubric={e['rubric_id']}")
    for c in rubric["criteria"]:
        probes = build_probes(c["criterion"] + " " + c["description"],
                              extra_literals=_hints_for(rubric, c["criterion"]))
        fraction, matched, missing = _score_criterion(probes, index)
        print(f"  [{c['points']:>4}] {c['criterion'][:48]:<50} frac={fraction:.2f}")
        miss = list(dict.fromkeys(missing))[:10]
        print(f"        missing: {', '.join(miss)}")

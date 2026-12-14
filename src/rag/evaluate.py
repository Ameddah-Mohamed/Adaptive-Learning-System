"""
Retrieval evaluation & threshold calibration for the course RAG.

    python -m src.rag.evaluate                 # full report → reports/rag_evaluation.md (+ .json)
    python -m src.rag.evaluate --k 5 --no-rerank

Metrics (on data/eval/rag_eval_questions.json: 30 in-syllabus questions, 10 clearly off-syllabus
ones and 12 "near-miss" ones that sound technical but are outside the course):
    Hit@1 / Hit@3 / Hit@5   share of questions with a relevant chunk in the top-k
    MRR                     mean reciprocal rank of the first relevant chunk
    Answer rate             in-syllabus questions that pass the similarity gate
    Abstention accuracy     off-syllabus questions correctly rejected by the gate
    Near-miss abstention    the same, on the harder near-miss questions (CNNs, RL, SQL, ...)
    Latency                 mean retrieval time per question
It compares dense-only vs hybrid (dense + BM25) retrieval (and + re-ranker if available),
lists failure examples, and recommends a similarity threshold from the score distributions.
"""

from __future__ import annotations

import argparse
import json
import statistics
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from src.rag.config import PROJECT_ROOT, RAGConfig, get_config
from src.rag.retriever import CourseRetriever

DEFAULT_QUESTIONS = PROJECT_ROOT / "data" / "eval" / "rag_eval_questions.json"


def is_relevant(result: Dict[str, Any], expected: Dict[str, List[int]]) -> bool:
    m = result.get("metadata", {})
    if "course_chapter" in expected and m.get("course_chapter") in expected["course_chapter"]:
        return True
    if "lab" in expected and m.get("source_type") == "lab" and m.get("lab") in expected["lab"]:
        return True
    if "textbook_chapter" in expected and m.get("textbook_chapter") in expected["textbook_chapter"]:
        return True
    return False


def evaluate_mode(retriever: CourseRetriever, questions: List[Dict[str, Any]], ood: List[str],
                  mode: str, rerank: bool, k: int, threshold: float,
                  near_miss: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]:
    per_q, lat = [], []
    for q in questions:
        t0 = time.time()
        # ranking quality is measured without the gate (min_similarity=0)
        h = retriever.retrieve_hierarchical(q["question"], lecture_top_k=k, reference_top_k=k,
                                            min_similarity=0.0, mode=mode, rerank=rerank)
        lat.append((time.time() - t0) * 1000)
        ranked = sorted(h["all"], key=lambda r: (r.get("rerank_score") or r["rrf_score"]), reverse=True)
        ranks = [i + 1 for i, r in enumerate(ranked[:k]) if is_relevant(r, q["expected"])]
        top_sim = max((r["similarity_score"] for r in h["all"]), default=0.0)
        per_q.append(dict(id=q["id"], question=q["question"], expected=q["expected"],
                          first_rank=ranks[0] if ranks else None, top_similarity=top_sim,
                          answered=top_sim >= threshold,
                          top3=[f"{r['similarity_score']:.2f} {r['citation']}" for r in ranked[:3]]))
    ood_scores = []
    for q in ood:
        ood_scores.append(retriever.max_similarity(q))
    near = []
    for q in near_miss or []:
        h = retriever.retrieve_hierarchical(q["question"], lecture_top_k=3, reference_top_k=3,
                                            min_similarity=0.0, mode=mode, rerank=rerank)
        top = max(h["all"], key=lambda r: r["similarity_score"], default=None)
        sim = top["similarity_score"] if top else 0.0
        near.append(dict(id=q["id"], question=q["question"], topic=q.get("topic", ""),
                         top_similarity=sim, abstained=sim < threshold,
                         closest=top["citation"] if top else ""))
    near_scores = [x["top_similarity"] for x in near]
    n = len(per_q)
    hit = lambda kk: sum(1 for p in per_q if p["first_rank"] and p["first_rank"] <= kk) / n
    return dict(
        mode=mode + (" + rerank" if rerank else ""),
        n_questions=n,
        hit_at_1=hit(1), hit_at_3=hit(3), hit_at_k=hit(k), k=k,
        mrr=sum(1 / p["first_rank"] for p in per_q if p["first_rank"]) / n,
        answer_rate=sum(p["answered"] for p in per_q) / n,
        abstention_accuracy=sum(s < threshold for s in ood_scores) / max(len(ood_scores), 1),
        near_miss_abstention=(sum(x["abstained"] for x in near) / len(near)) if near else None,
        latency_ms=statistics.mean(lat) if lat else 0.0,
        in_domain_scores=[p["top_similarity"] for p in per_q],
        ood_scores=ood_scores,
        near_miss_scores=near_scores,
        near_miss=near,
        per_question=per_q,
    )


def calibrate(in_scores: List[float], ood_scores: List[float]) -> Dict[str, Any]:
    """Threshold maximising balanced accuracy (answer in-syllabus, abstain off-syllabus).

    Returns the lowest such threshold and the whole range of thresholds that reach the same
    accuracy (the safety margin between the two score distributions)."""
    scored = []
    for i in range(10, 91):
        t = i / 100
        tpr = sum(s >= t for s in in_scores) / max(len(in_scores), 1)
        tnr = sum(s < t for s in ood_scores) / max(len(ood_scores), 1)
        scored.append(((tpr + tnr) / 2, t))
    best_acc = max(a for a, _ in scored)
    best_ts = [t for a, t in scored if a >= best_acc - 1e-9]
    return dict(recommended_threshold=best_ts[0], balanced_accuracy=best_acc,
                safe_range=[best_ts[0], best_ts[-1]],
                in_domain_min=min(in_scores, default=0), in_domain_median=statistics.median(in_scores) if in_scores else 0,
                ood_max=max(ood_scores, default=0), ood_median=statistics.median(ood_scores) if ood_scores else 0)


def run(k: int = 5, rerank: Optional[bool] = None, questions_path: Path = DEFAULT_QUESTIONS,
        retriever: Optional[CourseRetriever] = None, cfg: Optional[RAGConfig] = None,
        write: bool = True) -> Dict[str, Any]:
    cfg = cfg or get_config()
    retriever = retriever or CourseRetriever(config=cfg)
    data = json.loads(Path(questions_path).read_text(encoding="utf-8"))
    qs, ood, near = data["in_domain"], data["out_of_domain"], data.get("near_miss", [])
    thr = retriever.min_similarity
    modes = [("dense", False), ("hybrid", False)]
    if rerank or (rerank is None and retriever.use_reranker):
        modes.append(("hybrid", True))
    results = [evaluate_mode(retriever, qs, ood, m, r, k, thr, near_miss=near) for m, r in modes]
    best = max(results, key=lambda r: (r["hit_at_k"], r["mrr"]))
    cal = calibrate(best["in_domain_scores"], best["ood_scores"] + best["near_miss_scores"])
    report = dict(date=datetime.now().isoformat(timespec="seconds"), stats=retriever.stats(),
                  threshold=thr, results=results, calibration=cal)
    md = to_markdown(report)
    print(md)
    if write:
        cfg.reports_dir.mkdir(parents=True, exist_ok=True)
        (cfg.reports_dir / "rag_evaluation.md").write_text(md, encoding="utf-8")
        (cfg.reports_dir / "rag_evaluation.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"\nSaved {cfg.reports_dir / 'rag_evaluation.md'}")
    return report


def to_markdown(rep: Dict[str, Any]) -> str:
    s = rep["stats"]
    lines = [f"# RAG retrieval evaluation ({rep['date']})", "",
             f"- Embeddings: `{s['embed_backend']}:{s['embed_model']}` (dim {s['vector_dimension']})",
             f"- Index: {s['collections']}",
             f"- Similarity threshold (gate): **{rep['threshold']:.2f}**", "",
             "| Retrieval | Hit@1 | Hit@3 | Hit@{k} | MRR | Answer rate (in-syllabus) | Abstention (off-syllabus) "
             "| Abstention (near-miss) | Latency |".format(k=rep["results"][0]["k"]),
             "|---|---|---|---|---|---|---|---|---|"]
    for r in rep["results"]:
        nm = r.get("near_miss_abstention")
        nm_txt = f"{nm:.0%}" if nm is not None else "n/a"
        lines.append(f"| {r['mode']} | {r['hit_at_1']:.0%} | {r['hit_at_3']:.0%} | {r['hit_at_k']:.0%} | "
                     f"{r['mrr']:.3f} | {r['answer_rate']:.0%} | {r['abstention_accuracy']:.0%} | "
                     f"{nm_txt} | {r['latency_ms']:.0f} ms |")
    c = rep["calibration"]
    lo, hi = c.get("safe_range", [c["recommended_threshold"]] * 2)
    lines += ["", "## Threshold calibration",
              f"- In-syllabus top similarity: min {c['in_domain_min']:.3f}, median {c['in_domain_median']:.3f}",
              f"- Off-syllabus top similarity (clear + near-miss): median {c['ood_median']:.3f}, max {c['ood_max']:.3f}",
              f"- Lowest best threshold: **{c['recommended_threshold']:.2f}** "
              f"(balanced accuracy {c['balanced_accuracy']:.0%}). Set it with `RAG_MIN_SIMILARITY`.",
              f"- Every threshold from **{lo:.2f} to {hi:.2f}** gives the same accuracy (safety margin).", ""]
    best = max(rep["results"], key=lambda r: (r["hit_at_k"], r["mrr"]))
    if best.get("near_miss"):
        leaked = [x for x in best["near_miss"] if not x["abstained"]]
        lines += [f"## Near-miss questions ({best['mode']}, gate {rep['threshold']:.2f})", "",
                  f"{len(best['near_miss']) - len(leaked)} of {len(best['near_miss'])} correctly rejected.", "",
                  "| id | Topic | Top similarity | Decision | Closest course chunk |", "|---|---|---|---|---|"]
        for x in sorted(best["near_miss"], key=lambda x: -x["top_similarity"]):
            dec = "abstain ✅" if x["abstained"] else "**answered ❌**"
            lines.append(f"| {x['id']} | {x['topic']} | {x['top_similarity']:.3f} | {dec} | {x['closest']} |")
        lines.append("")
    fails = [p for p in best["per_question"] if not p["first_rank"]]
    lines += [f"## Failure examples ({best['mode']}, no relevant chunk in top {best['k']})", ""]
    if not fails:
        lines.append("None 🎉")
    for p in fails:
        lines.append(f"- **{p['id']}** {p['question']}  _(expected {p['expected']})_")
        for t in p["top3"]:
            lines.append(f"    - got: {t}")
    low = [p for p in best["per_question"] if not p["answered"]]
    if low:
        lines += ["", f"## In-syllabus questions rejected by the gate ({len(low)})", ""]
        lines += [f"- {p['id']} ({p['top_similarity']:.3f}) {p['question']}" for p in low]
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description="Evaluate retrieval quality of the course RAG.")
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--rerank", action="store_true", help="also evaluate with the cross-encoder re-ranker")
    ap.add_argument("--questions", type=Path, default=DEFAULT_QUESTIONS)
    a = ap.parse_args()
    run(k=a.k, rerank=True if a.rerank else None, questions_path=a.questions)


if __name__ == "__main__":
    main()

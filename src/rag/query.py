"""
Inspect retrieval from the terminal (no LLM needed):

    python -m src.rag.query "Why do we divide by sqrt(d_k) in attention?"
    python -m src.rag.query "Laplace smoothing" --chapter 3 --k 6 --show-text
    python -m src.rag.query "bigram EM" --instructor        # grader view (solutions collection)
"""

import argparse

from src.rag.config import EVAL_COLLECTION
from src.rag.retriever import CourseRetriever


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("question", nargs="+")
    ap.add_argument("--k", type=int, default=4)
    ap.add_argument("--chapter", type=int)
    ap.add_argument("--mode", choices=["hybrid", "dense"], default="hybrid")
    ap.add_argument("--min-sim", type=float)
    ap.add_argument("--rerank", action="store_true")
    ap.add_argument("--instructor", action="store_true", help="search instructor_eval_kb")
    ap.add_argument("--show-text", action="store_true")
    a = ap.parse_args()
    q = " ".join(a.question)
    r = CourseRetriever()
    if a.instructor:
        res = r.retrieve(q, EVAL_COLLECTION, top_k=a.k, allow_instructor=True, min_similarity=a.min_sim,
                         mode=a.mode, rerank=a.rerank)
        groups = {"instructor_eval_kb": res}
        print(f"\nQ: {q}")
    else:
        h = r.retrieve_hierarchical(q, lecture_top_k=a.k, reference_top_k=max(2, a.k // 2), chapter=a.chapter,
                                    min_similarity=a.min_sim, mode=a.mode, rerank=a.rerank)
        groups = {"course (slides/labs)": h["primary"], "reference (textbook/papers)": h["reference"]}
        print(f"\nQ: {q}\n   in syllabus: {h['in_domain']}  |  best similarity {h['max_similarity']:.3f} "
              f"(threshold {r.min_similarity:.2f})  |  {h['latency_ms']} ms")
    for name, res in groups.items():
        print(f"\n== {name}")
        if not res:
            print("   (nothing above the similarity threshold)")
        for x in res:
            ranks = f"dense#{x['dense_rank'] or '-'} bm25#{x['bm25_rank'] or '-'}"
            print(f"   {x['similarity_score']:.3f}  [{ranks}]  {x['citation']}")
            if a.show_text:
                body = x["text"].split("\n\n", 1)[-1]
                print("      " + body[:600].replace("\n", "\n      ") + "\n")


if __name__ == "__main__":
    main()

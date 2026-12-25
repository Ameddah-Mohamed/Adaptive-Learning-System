"""Build concept-example JSONL files + a review sheet, and run quality checks.

Usage: python build.py OUT_DIR ch03 [ch04 ...]
"""
import difflib
import importlib
import json
import re
import sys
from pathlib import Path

SYSTEM = ("You are the Specialized AI Tutor for the ENSIA Natural Language Processing course. "
          "You provide rigorous mathematical derivations, explain code debugging with PyTorch tensor "
          "shapes, and grade submissions against marking rubrics.")


def records(mod, split):
    rows = []
    items = mod.TRAIN if split == "train" else mod.EVAL
    tag = "" if split == "train" else "EVAL-"
    for i, it in enumerate(items, 1):
        if isinstance(it, tuple):  # compact form: (kind, topic, group, pages, q, a)
            it = dict(zip(("kind", "topic", "group", "pages", "q", "a"), it))
            it["kind"] = {"e": "explanation", "c": "comparison"}.get(it["kind"], it["kind"])
        rows.append({
            "id": f"{mod.PREFIX}-{tag}{i:02d}",
            "category": f"concept_{it['kind']}",
            "topic": it["topic"],
            "chapter": mod.CHAPTER,
            "source": f"{mod.SOURCE}, p. {it['pages']}",
            "group": it["group"],
            "messages": [
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": it["q"].strip()},
                {"role": "assistant", "content": it["a"].strip()},
            ],
        })
    return rows


def check(train, evals):
    problems = []
    allr = train + evals
    ids = [r["id"] for r in allr]
    if len(ids) != len(set(ids)):
        problems.append("duplicate ids")
    tg, eg = {r["group"] for r in train}, {r["group"] for r in evals}
    if tg & eg:
        problems.append(f"concept in both train and eval: {sorted(tg & eg)}")
    qs = [(r["id"], r["messages"][1]["content"].lower()) for r in allr]
    for i in range(len(qs)):
        for j in range(i + 1, len(qs)):
            s = difflib.SequenceMatcher(None, qs[i][1], qs[j][1]).ratio()
            if s > 0.8:
                problems.append(f"near-duplicate questions {qs[i][0]} / {qs[j][0]} ({s:.2f})")
    for r in allr:
        for m in r["messages"][1:]:
            if re.search(r"[\x00-\x08\x0b-\x1f]", m["content"]):
                problems.append(f"{r['id']}: control character (missing r-prefix?)")
        raw = r["messages"][2]["content"]
        # ignore code spans/blocks and escaped dollars: they are not LaTeX
        a = re.sub(r"```.*?```", "", raw, flags=re.S)
        a = re.sub(r"`[^`]*`", "", a).replace(r"\$", "")
        body = a.replace("$$", "")
        if body.count("$") % 2:
            problems.append(f"{r['id']}: unbalanced $ (LaTeX)")
        if a.count("$$") % 2:
            problems.append(f"{r['id']}: unbalanced $$")
        if a.count("{") != a.count("}"):
            problems.append(f"{r['id']}: unbalanced braces")
        n = len(raw.split())
        if not 80 <= n <= 450:
            problems.append(f"{r['id']}: answer length {n} words")
    return problems


def review_sheet(train, evals):
    out = ["# Concept examples: review sheet", "",
           "Check each answer is correct and matches the course. Mark problems next to the id.", ""]
    for name, rows in (("Training", train), ("Evaluation (held-out concepts)", evals)):
        out += [f"## {name} ({len(rows)})", ""]
        for r in rows:
            out += [f"### {r['id']} · {r['category'].replace('concept_', '')} · {r['topic']}",
                    f"*{r['source']}*", "",
                    f"**Student:** {r['messages'][1]['content']}", "",
                    r["messages"][2]["content"], "", "---", ""]
    return "\n".join(out)


def main():
    out = Path(sys.argv[1])
    sys.path.insert(0, str(Path(__file__).parent))
    train, evals = [], []
    for name in sys.argv[2:]:
        mod = importlib.import_module(name)
        train += records(mod, "train")
        evals += records(mod, "eval")
    out.mkdir(parents=True, exist_ok=True)
    for fn, rows in (("amani_concepts_train.jsonl", train), ("amani_concepts_eval.jsonl", evals)):
        (out / fn).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    (out / "amani_concepts_REVIEW.md").write_text(review_sheet(train, evals))
    words = [len(r["messages"][2]["content"].split()) for r in train + evals]
    kinds = {k: sum(r["category"] == k for r in train + evals) for k in ("concept_explanation", "concept_comparison")}
    print(f"train {len(train)}  eval {len(evals)}  kinds {kinds}  answer words min/avg/max "
          f"{min(words)}/{sum(words)//len(words)}/{max(words)}")
    probs = check(train, evals)
    print("checks:", "OK" if not probs else "\n  " + "\n  ".join(probs))


if __name__ == "__main__":
    main()

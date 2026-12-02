"""Compare the base and adapted model on the pilot perplexity prompt."""

import argparse
import json
from pathlib import Path

from .verify_lora import DEFAULT_ADAPTER, PILOT_PROMPT, generate_answer, load_adapter


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adapter-dir", type=Path, default=DEFAULT_ADAPTER)
    parser.add_argument("--max-new-tokens", type=int, default=512)
    args = parser.parse_args()
    model, tokenizer = load_adapter(args.adapter_dir)
    with model.disable_adapter():
        base = generate_answer(model, tokenizer, PILOT_PROMPT, args.max_new_tokens)
    adapted = generate_answer(model, tokenizer, PILOT_PROMPT, args.max_new_tokens)
    result = json.dumps({
        "prompt": PILOT_PROMPT,
        "expected_answer": 4,
        "max_new_tokens": args.max_new_tokens,
        "base_model": base,
        "finetuned_model": adapted,
    }, indent=2, ensure_ascii=False)
    (args.adapter_dir.parent / "comparison.json").write_text(result + "\n", encoding="utf-8")
    print(result)


if __name__ == "__main__":
    main()

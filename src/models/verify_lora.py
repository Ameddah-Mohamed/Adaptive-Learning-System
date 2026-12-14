"""Reload a saved QLoRA adapter and generate an educational answer."""

import argparse
import json
from pathlib import Path

from .train_lora import EOS, ROOT, load_base_model


PILOT_PROMPT = ("A language model assigns probability 1/64 to a sequence of "
                "three tokens. What is its perplexity? Show the calculation.")
DEFAULT_ADAPTER = ROOT / "outputs/qlora_pilot/adapter"


def load_adapter(adapter_dir):
    from peft import PeftConfig, PeftModel
    from transformers import AutoTokenizer

    config = PeftConfig.from_pretrained(adapter_dir)
    tokenizer = AutoTokenizer.from_pretrained(adapter_dir)
    if tokenizer.eos_token != EOS:
        raise ValueError("Expected the saved Qwen tokenizer with its chat EOS token")
    base = load_base_model(config.base_model_name_or_path, config.revision)
    model = PeftModel.from_pretrained(base, adapter_dir, is_trainable=False)
    model.eval()
    if model.active_adapter not in model.peft_config:
        raise RuntimeError("Expected a loaded, active adapter")
    return model, tokenizer


def generate_answer(model, tokenizer, prompt, max_new_tokens):
    import torch

    inputs = tokenizer.apply_chat_template(
        [{"role": "system", "content": "You are the Specialized AI Tutor for the ENSIA Natural Language "
                                       "Processing course. You provide rigorous mathematical derivations, "
                                       "explain code debugging with PyTorch tensor shapes, and grade "
                                       "submissions against marking rubrics."},
         {"role": "user", "content": prompt}],
        add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt",
    ).to(model.device)
    with torch.inference_mode():
        output = model.generate(**inputs, do_sample=False, max_new_tokens=max_new_tokens,
                                eos_token_id=tokenizer.eos_token_id, pad_token_id=tokenizer.pad_token_id,
                                use_cache=True)
    generated = output[0, inputs["input_ids"].shape[1]:]
    answer = tokenizer.decode(generated, skip_special_tokens=True).strip()
    if not answer:
        raise RuntimeError("The model produced no answer")
    return {
        "answer": answer,
        "generated_tokens": generated.numel(),
        "ended_with_eos": generated[-1].item() == tokenizer.eos_token_id,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adapter-dir", type=Path, default=DEFAULT_ADAPTER)
    parser.add_argument("--prompt", default=PILOT_PROMPT)
    parser.add_argument("--max-new-tokens", type=int, default=192)
    args = parser.parse_args()
    model, tokenizer = load_adapter(args.adapter_dir)
    generated = generate_answer(model, tokenizer, args.prompt, args.max_new_tokens)
    result = json.dumps({"prompt": args.prompt, "answer": generated["answer"]}, indent=2, ensure_ascii=False)
    (args.adapter_dir.parent / "verification.json").write_text(result + "\n", encoding="utf-8")
    print(result)


if __name__ == "__main__":
    main()

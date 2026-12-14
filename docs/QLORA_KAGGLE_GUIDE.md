# Run the QLoRA pilot on Kaggle

From the repository root, package only the code and pilot data. Use a new archive path when rebuilding to avoid retaining old entries.

```bash
zip qlora_pilot_input.zip requirements-kaggle.txt src/models/{train_lora,verify_lora,compare_lora}.py \
  data/sft/{pilot_train,pilot_val}.jsonl
```

1. Create a private Kaggle dataset from the archive. Confirm that Kaggle exposes the extracted tree with `requirements-kaggle.txt`, `src/models/`, and `data/sft/` under the same directory. If the input still contains only the ZIP, upload its extracted tree instead.
2. Import `notebooks/qlora_smoke_test.ipynb`, attach the dataset, enable Internet, and select GPU T4 x2. The notebook exposes only GPU 0 to all child processes using `CUDA_VISIBLE_DEVICES=0`.
3. Run the cells in order. Setup uses `virtualenv`, PyTorch 2.7.1 from the CUDA 12.6 index, the pinned training packages, and an explicit `wrapt` pin. The preflight verifies CUDA, Qwen token lengths, and assistant labels before weight loading.
4. Run training, reload verification, and the greedy comparison. The output is `/kaggle/working/outputs/qlora_pilot`. Download `qlora_pilot_results.zip` from the last cell or the Kaggle output pane. The archive contains adapter weights and tokenizer files as well as lightweight JSON results. Use a fresh run directory or session for another training run.

The pilot uses the pinned Qwen2.5-3B-Instruct revision, NF4 double quantization, FP16 compute, and rank-8 LoRA on the query, key, value, and output projections. Each conversation is rendered once and only the assistant response and its end token are supervised. Training and validation range from 210–941 and 194–956 tokens respectively. The script fails before training if a record exceeds the sequence limit.

For later experiments, use `python -m src.models.train_lora --help` and supply `--train-file`, `--validation-file`, and a fresh `--output-dir`. Run `--check-data-only` on new data first. Each JSONL record must contain one nonempty system, user, and assistant turn.

To run the local tests with the pinned libraries, set `QWEN_TEST_TOKENIZER` to the pinned tokenizer snapshot or the tokenizer saved in the pilot adapter directory, then run `python -m pytest -q tests/test_train_lora.py`. The tests use a tiny CPU model and do not download model weights.

See [the pilot report](QLORA_PILOT_REPORT.md) for the observed results and their limits.

| Record | Change |
|---|---|
| EX-KVCACHE-03 | Uses MiB for the requested value and distinct distractors. |
| EX-BERT-MLM-10 | Asks for an expected count and explains why the actual count can vary. |
| EX-QUIZ1-Q04 | Replaced the extracted derivation and page heading with formatted math. |
| DEBUG-CAUSAL-MASK-01 | Uses negative infinity in the corrected code, which FP16 can represent. The buggy input is retained. |
| RUBRIC-MIDTERM24-NB-BIGRAM | Awards 5/7.5. Deducts one point for omitted general formulas and 1.5 for the missing reflection. |
| EX-QUIZ1-Q02, EX-LR-04, DEBUG-ATTN-TRANSPOSE-01 | Removed extraction residue, corrected a double-negative exponent, and fixed the attention diagnosis and mask sentinel, respectively. |
| Multiple-choice records | Swapped option positions and updated answer keys. A/B/C/D counts are 7/6/6/6 for train and 1/2/1/1 for validation. |

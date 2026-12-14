# Fine-tuning bake-off on Apple Silicon (MLX)

Owner: Amani. Run on Dec 12, 2026 on a MacBook Pro (Apple M5 Pro), mlx 0.32.5 and mlx-lm 0.32.2.
Script: `src/models/train_mlx.py`; tests: `tests/test_train_mlx.py`.

## Question

Housseme fine-tuned Qwen2.5-3B-Instruct with QLoRA on Kaggle. This bake-off asks two things:

1. Does a different model family do better on our data? (Microsoft Phi-4-mini, 3.8B)
2. Does the **layout of the training answers** matter? Every multiple-choice answer in our SFT data
   starts with `**Correct Answer:** X` and explains afterwards (answer-first). The reason-first
   variant uses the same examples with the explanation first and the answer line last.

Everything else is held fixed: the cleaned, group-split data (249 train / 62 validation) and
Housseme's settings. Those are LoRA rank 8, alpha 16, dropout 0.05 on the attention projections
of every layer; AdamW with lr 2e-4 decaying linearly to 0, no warmup, no weight decay; batch 1 × 4
gradient accumulation; 1 epoch; max length 1024; loss on answer tokens only; seed 42. The base
models are the 4-bit MLX builds (`mlx-community/...-4bit`).

## Results

Validation set: 62 answers for loss; 54 multiple-choice questions for accuracy (greedy, 512 new tokens).

| Model | Version | Val loss | Val PPL | MCQ right | No letter | s / answer | Train time |
|---|---|---|---|---|---|---|---|
| Qwen2.5-3B | base | 1.489 | 4.43 | 25/54 (46%) | 21 | 4.9 | - |
| Qwen2.5-3B | fine-tuned, answer-first | **0.590** | **1.80** | 25/54 (46%) | 0 | **1.3** | 2.5 min |
| Qwen2.5-3B | fine-tuned, reason-first | 0.592 | 1.81 | **29/54 (54%)** | 3 | 1.9 | 2.4 min |
| Phi-4-mini | base | 1.852 | 6.37 | 23/54 (43%) | 23 | 5.9 | - |
| Phi-4-mini | fine-tuned, answer-first | 0.730 | 2.08 | 21/54 (39%) | 0 | 1.7 | 2.9 min |
| Phi-4-mini | fine-tuned, reason-first | 0.760 | 2.14 | 27/54 (50%) | 4 | 1.7 | 2.8 min |

"No letter" means the output never named an option. These answers count as wrong. For the base
models they are mostly long explanations cut off at 512 tokens.

## Findings

1. **Qwen2.5-3B beats Phi-4-mini on every measure**, before and after fine-tuning. Keep Qwen2.5-3B.
2. **Fine-tuning as the data stands teaches the format, not the answers.** After fine-tuning,
   validation loss drops by more than half. Every answer then names a letter, and answers come
   3–4× faster. But accuracy does not rise (Qwen 25 → 25, Phi 23 → 21).
3. **Answer-first training makes the model commit before it reasons.** On the 31–33 questions
   where the base model reasoned through to a letter, it was right 74–76% of the time. The
   answer-first fine-tuned models get only 39–48% of those same questions right.
4. **Reason-first helps both models.** It adds +4 right answers for Qwen and +6 for Phi, at the
   same validation loss. Question by question, it fixes 26 answers and breaks 16 (both models
   pooled; exact McNemar p = 0.16). The direction holds for both models, but 54 questions are
   too few to prove it.

## Recommendations

- Put the explanation before `**Correct Answer:**` in the SFT data (or train with
  `--layout reason-first`), for the Kaggle QLoRA run as well. This doesn't change the content,
  only the order.
- Report MCQ accuracy next to validation loss: loss alone rewards the answer-first format.
- Grow the validation MCQ set before claiming a winner between layouts. About 200 questions
  would make a 5-point difference measurable.

## Reproduce

```bash
python -m venv ~/.venvs/mlx && ~/.venvs/mlx/bin/pip install mlx-lm pyyaml
PY=~/.venvs/mlx/bin/python
$PY -m src.models.train_mlx prepare                           # and: prepare --layout reason-first
$PY -m src.models.train_mlx train qwen2.5-3b                  # add --layout reason-first for the variant
$PY -m src.models.train_mlx eval qwen2.5-3b                   # base and fine-tuned; cached answers reused
$PY -m src.models.train_mlx report                            # outputs/mlx/BAKEOFF.md
```

Outputs (gitignored) go to `outputs/mlx/<model>[-reason-first]/`: the adapter, train.log,
lora_config.yaml, metrics.json and every generated answer (`generations_*.jsonl`).

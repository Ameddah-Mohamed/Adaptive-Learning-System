# QLoRA pilot experiment

The pilot met the December 3 technical milestone on Kaggle. It completed training and validation, saved the adapter and tokenizer, and reloaded the adapter for inference. The comparison question exposed a mathematical error in both models.

## Setup and data

Qwen/Qwen2.5-3B-Instruct ran on one Tesla T4 using 4-bit NF4 with double quantization and FP16 compute. PEFT applied LoRA to the query, key, value, and output projections. TRL SFTTrainer used assistant-only labels, including each assistant end token. The frozen base and adapter comprised 3,089,625,088 parameters, of which 3,686,400 were trainable (0.1193%).

| Setting | Value |
|---|---|
| Training split | 32 curated examples, 5,945 supervised tokens |
| Validation split | 8 curated examples, 1,191 supervised tokens |
| Maximum sequence length | 1,024 |
| Epochs and seed | 1 epoch, seed 42 |
| LoRA rank, alpha, dropout | 8, 16, 0.05 |
| Learning rate | 0.0002 |
| Per-device batch size, accumulation | 1, 4 (effective batch size 4) |

## Observed results

| Metric | Kaggle run |
|---|---:|
| Successful optimizer steps | 8 of 8 |
| Training loss | 1.089958 |
| Validation loss | 1.190769 |
| Derived training perplexity | 2.97 |
| Derived validation perplexity | 3.29 |
| Training duration | 24.71 s |
| Total elapsed time | 65.73 s |
| Peak allocated GPU memory | 5,132 MiB |
| Peak reserved GPU memory | 7,078 MiB |

Perplexities were derived by exponentiating the reported losses. The training value uses loss collected during updates, while the validation value uses the final adapter. The validation set is small and serves as a pipeline check.

The preliminary comparison used the same prompt and greedy decoding with a 512-token limit. The prompt gave a sequence probability of 1/64 for three tokens, so the expected perplexity was `(1/64)^(-1/3) = 4`.

| Model | Observed calculation | Tokens | Ended with EOS |
|---|---:|---:|---|
| Base | 1/4 | 512 | No, reached the token limit |
| Fine-tuned | 1/64 | 318 | Yes |

Both answers were incorrect. A single prompt and eight validation examples give no basis for claiming gains in mathematical accuracy or overall performance.

## Reproduction and provenance

Follow the [Kaggle guide](QLORA_KAGGLE_GUIDE.md). The archived [metrics](experiments/qlora_pilot/metrics.json), [reload output](experiments/qlora_pilot/verification.json), and [comparison](experiments/qlora_pilot/comparison.json) retain the original paths and values. They came from the Kaggle results ZIP. The two renamed pilot datasets match the SHA-256 hashes recorded by the original run. The repository notebook and comparison script were reconstructed from the local pipeline, the supplied Kaggle setup details, and the saved results. The ZIP contained the outputs and adapter files. The reconstructed notebook has been checked locally and has not been rerun on Kaggle.

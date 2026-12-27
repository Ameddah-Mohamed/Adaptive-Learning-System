id: team-malak-ext-039
slot: MAL-E39
record_type: extension
task_type: concept_comparison
chapter: 15
lo_ids: ["15.1"]
topic: Distributed training: ring All-Reduce, data parallelism (Horovod)
structure: data parallelism compared with model parallelism
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: data parallelism gives every device a full copy of the model and a different part of the data, and synchronises gradients with All-Reduce after each mini-batch; model parallelism splits the model itself across devices, by layers in pipeline parallelism; large transformers combine the two
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch15", "pdf_pages": [1, 2, 3]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: 

=== user ===
What's the difference between data parallelism and model parallelism? Where does All-Reduce fit?

=== assistant ===
Both spread training over several devices; they differ in **what is split**.

| | Data parallelism | Model parallelism |
|---|---|---|
| What is split | the training data | the model itself |
| What each device holds | a full copy of the model | only a part of the model |
| What each device computes | gradients for its own subset of the data | the computations for its part of the model |
| Role of All-Reduce | central: after each mini-batch, it combines the gradients of all devices so every copy gets the same update | the All-Reduce can be shard-aware: devices exchange gradients only for specific parts of the model, or only with their neighbours |
| Example of a variant | | pipeline parallelism: different layers on different devices, with synchronisation points between stages |

**Data parallelism** is the main home of All-Reduce: without it, the copies of the model would drift apart. With it, every device ends each step with the same synchronised gradients and the same updated model.

**Model parallelism** is about the model not being on one device in one piece. Communication follows how the model was split, so All-Reduce is applied more selectively.

**In practice, large transformers combine them.** "Transformer parallelism" mixes data parallelism with model parallelism techniques such as tensor and pipeline parallelism. One possible arrangement (an illustration, not a detail from the course document): split the model into pipeline stages, replicate each stage, and use All-Reduce to keep the replicas in step.

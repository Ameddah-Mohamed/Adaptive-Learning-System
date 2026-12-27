id: team-malak-ext-038
slot: MAL-E38
record_type: extension
task_type: concept_explanation
chapter: 15
lo_ids: ["15.1"]
topic: Distributed training: ring All-Reduce, data parallelism (Horovod)
structure: intuition, then three GPUs averaging one gradient
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: in data parallelism each device holds a copy of the model and computes gradients on its own part of the data; All-Reduce combines the gradients, usually by summing or averaging, and gives every device the same result, so all copies are updated identically
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch15", "pdf_pages": [1, 2, 3]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
What is All-Reduce in distributed training? Simple explanation please.

=== assistant ===
**The setting: data parallelism.** To train a big model faster, you use several GPUs. Each GPU holds a full copy of the model and works on a different part of each batch of data, so each one computes its own gradients.

**The problem.** The copies must stay identical, so every GPU has to apply the same update. That update should use the gradients from all the GPUs, not just its own.

**All-Reduce** solves this: every device contributes its gradients, they are combined with a **reduction** operation, usually a sum or an average, and every device receives the same combined result.

**A small example.** Three GPUs compute the gradient of the same weight on their own data:

- GPU 1: 2
- GPU 2: 4
- GPU 3: 6

All-Reduce with averaging computes $2 + 4 + 6 = 12$, then $12 / 3 = 4$, and gives **4** to all three GPUs. Each one updates the weight with 4, so the three copies stay the same. In practice, this happens for millions of weights after every mini-batch.

**How the data travels.** In **ring All-Reduce**, the GPUs are arranged in a ring and each exchanges data only with its neighbours. The gradients are passed around and combined step by step until every GPU has the full result. Other layouts exist, such as a tree. Frameworks like **Horovod** handle this for you.

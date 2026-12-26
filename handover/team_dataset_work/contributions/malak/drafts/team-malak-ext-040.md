id: team-malak-ext-040
slot: MAL-E40
record_type: extension
task_type: concept_explanation
chapter: 15
lo_ids: ["15.1"]
topic: Distributed training: ring All-Reduce, data parallelism (Horovod)
structure: precise terms, the main variants, then the costs and the trade-offs
difficulty: advanced
request_style: none
answer_key.type: text
answer_key.value: All-Reduce combines every worker's gradients with a reduction, usually sum or average, and returns the same result to all, in ring, tree, butterfly or direct patterns; its limits are communication overhead, the speed versus consistency trade-off of synchronous versus asynchronous updates, and dependence on network topology, mitigated by compression
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch15", "pdf_pages": [1, 2, 3]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: 

=== user ===
I know what All-Reduce does. What are the precise terms, the variants, and the limits?

=== assistant ===
**Precise terms.**

- **Data parallelism:** each worker holds a replica of the model and computes gradients on its own subset of the data.
- **Gradient synchronisation:** making every worker compute the same updated parameters by sharing and aggregating gradients.
- **Reduction operation:** how the gradients are combined, usually a sum or an average; the average is usually preferred for gradient synchronisation.
- **All-Reduce:** every worker contributes its data and every worker receives the reduced result, not just one of them.

**Variants**, suited to different network topologies:

1. **Ring:** workers in a ring, each exchanging with its two neighbours; gradients are passed around and combined pairwise until fully reduced.
2. **Tree:** intermediate nodes combine data from their children before passing it up or down, a hierarchical reduction.
3. **Butterfly:** a more complex pattern for large systems, sending data in several directions to cut communication cost.
4. **Direct:** all workers exchange gradients with each other at the same time.

Horovod combines ring-based and tree-based approaches.

**Limits and trade-offs.**

- **Communication overhead.** It needs a lot of inter-device communication, which can become the bottleneck in large models or with many workers.
- **Synchronous vs asynchronous.** The usual version is synchronous: all devices are synchronised before the next step, so all replicas stay identical, but a step completes only when all workers have exchanged their gradients. Asynchronous versions can speed training up, at the cost of consistency in the model updates.
- **Network dependence.** Efficiency depends heavily on the topology and hardware: high-bandwidth networks such as InfiniBand help, and the choice between ring and tree affects latency and scalability.

**Mitigation.** Gradients can be compressed before the All-Reduce, by quantization or sparsification, to reduce the amount of data sent.

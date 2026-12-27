id: team-malak-ext-041
slot: MAL-E41
record_type: extension
task_type: claim_check
chapter: 15
lo_ids: ["15.1"]
topic: Distributed training: ring All-Reduce, data parallelism (Horovod)
structure: claim_check
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: partly right: after All-Reduce every device does hold the same combined gradients, usually summed or averaged; but no single master is required: every device contributes and receives, and in ring All-Reduce each device only exchanges data with its neighbours
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch15", "pdf_pages": [1, 2, 3]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
My classmate says: "All-Reduce means one master GPU collects everyone's gradients, averages them, and sends the result back." Is that right?

=== assistant ===
Partly right.

**What is right:**

- The result is what your classmate describes: the gradients of all devices are combined, usually by summing or averaging, and every device ends up with the same synchronised gradients.
- So every device can apply the same update and the copies of the model stay identical.

**What is wrong:** All-Reduce doesn't need one master GPU doing all the work.

1. **Every device contributes and every device receives.** The combining is spread over the devices: after each communication step, devices combine the incoming gradients with their own.
2. **In ring All-Reduce, there is no centre at all.** The devices form a ring, each one exchanges data only with its two neighbours, and the gradients are combined pairwise as they travel around the ring.
3. **Even a tree is not a single collector.** In tree-based All-Reduce, intermediate nodes combine data before passing it on, so the reduction is hierarchical.

This matters because communication is the main cost of All-Reduce, and sending every gradient through one device would make that device the bottleneck.

A more accurate version: "All-Reduce combines everyone's gradients, usually by averaging, so that every device ends up with the same result; the work is shared among the devices, for example around a ring, rather than done by one master."

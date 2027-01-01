id: team-amani-fix-050
slot: AMA-C50
record_type: correction
task_type: misconception_correction
chapter: 8
lo_ids: ["8.6", "8.1"]
topic: Encoder-Decoder
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: one fixed context vector describes the model without attention; with attention a new context vector is computed at every decoding step.
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [42, 51, 52, 54]}]
original.id: v3-concept-seq2seq-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is right about the context vector, how attention computes a new one at each step, a translation counterexample, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-050.txt. The build step adds the question.

=== assistant ===
You are right that attention gives the decoder a context vector built from the encoder's hidden states. But it is not one vector for the whole output.

One fixed context vector is the model **without** attention: the encoder's final hidden state is passed to the decoder, and every output word has to be produced from that same vector. The slides call this a bottleneck, since the whole source sentence must fit into it.

With attention, the decoder computes a new context vector $c_i$ at every step $i$:

1. score each encoder state $h_j^e$ by its dot product with the previous decoder state $h_{i-1}^d$;
2. turn the scores into weights $\alpha_{ij}$ with a softmax;
3. take the weighted sum $c_i = \sum_j \alpha_{ij} h_j^e$.

Because the decoder state $h_{i-1}^d$ changes at each step, the weights, and with them the context, change too.

**A counterexample.** Translate "the green house" into French, "la maison verte". When the decoder produces *maison*, the weights should be large on the encoder state of *house*; when it produces *verte*, on the state of *green*. A single context vector, shared by all steps, could not focus on *house* at one step and on *green* at the next.

**Check yourself:** a decoder with attention runs 12 decoding steps for a source sentence of 9 words. How many context vectors does it compute, and how many weights does each one combine?

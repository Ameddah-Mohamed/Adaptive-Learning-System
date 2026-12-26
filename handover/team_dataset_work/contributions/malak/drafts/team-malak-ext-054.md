id: team-malak-ext-054
slot: MAL-E54
record_type: extension
task_type: tutoring_dialogue
chapter: 8
lo_ids: ["8.6"]
topic: Encoder-decoder with RNNs; training; attention for seq2seq
structure: tutoring_dialogue:follow_up, the basic encoder-decoder, then the bottleneck and attention, then how the weights are computed
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: the encoder's last hidden state is the context that starts the decoder; squeezing the sentence into it is a bottleneck; attention gives each output step its own weighted average of all encoder states, with dot-product scores turned into weights by a softmax
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch08", "pdf_pages": [41, 42, 44, 46, 51, 52, 53]}]
dialogue.student_state: follow_up
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Turn 2 asks whether the whole sentence fits in the context c of answer 1; turn 3 asks how attention, introduced in answer 2, chooses its weights.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
how does an encoder-decoder translate a sentence? like step by step

=== assistant ===
It uses two RNNs.

1. **The encoder** reads the source sentence word by word. Its last hidden state is meant to sum up the whole sentence; it is called the context, c.
2. **The decoder** starts from that context: c becomes its first hidden state. It then produces the translation one word at a time, each step depending on its previous hidden state and the word it just produced, and the context is also available at each step.
3. It stops when it generates an end-of-sequence marker.

Because the decoder writes as many words as it needs, the translation can be longer or shorter than the source, which is why this design suits machine translation.

=== user ===
wait so the whole sentence has to fit in that one c?

=== assistant ===
Yes, and that is the weak point. Everything the decoder knows about the source must pass through one vector: the encoder's last hidden state. The slides call this a bottleneck. For a long sentence, details from the beginning are easily lost by the time the encoder reaches the end.

Attention removes the bottleneck. Instead of only the last hidden state, the decoder can use **all** the encoder's hidden states, one per source word. At each output step, it builds a new context as a weighted average of them, with large weights on the source words that matter for the word it is producing now. So each output word gets its own context, $c_i$, instead of one c for the whole sentence.

=== user ===
how does it decide those weights?

=== assistant ===
In three steps, at each decoder step i:

1. **Score** each encoder hidden state by how relevant it is to the decoder's previous hidden state. The simplest score is the dot product of the two vectors, so relevance means similarity.
2. **Turn the scores into weights** with a softmax, so that they are positive and sum to 1.
3. **Average:** $c_i$ is the sum of the encoder hidden states, each multiplied by its weight.

Because the decoder's hidden state changes as it writes, the scores change too, and each output word ends up looking at different parts of the source.

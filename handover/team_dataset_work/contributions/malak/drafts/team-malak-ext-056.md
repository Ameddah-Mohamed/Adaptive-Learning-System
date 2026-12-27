id: team-malak-ext-056
slot: MAL-E56
record_type: extension
task_type: tutoring_dialogue
chapter: 9
lo_ids: ["9.1"]
topic: Static vs contextual embeddings; intuition of attention
structure: tutoring_dialogue:follow_up, the problem of it, then how attention builds its vector, then the other two examples
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: word2vec gives it one vector; attention scores earlier words by dot product, applies a softmax and sums, so it can lean towards chicken; in keys to the cabinet are, are must agree with keys, and in bank, nearby words choose the sense
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch09", "pdf_pages": [10, 12, 14, 15, 16, 19]}]
dialogue.student_state: follow_up
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Turn 2 asks how attention fixes the problem of it described in answer 1; answer 3 applies the attention mechanism of answer 2 to the agreement and word-sense examples.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
why can't word2vec handle "it" in the chicken and road sentences?

=== assistant ===
Because word2vec embeddings are static: each word has one fixed vector, used in every sentence. In *The chicken didn't cross the road because it was too tired*, *it* means the chicken; with *too wide*, it means the road. The vector of *it* is the same in both, so it can only encode something general, like "a pronoun used for animals and things". To understand the sentence, *it* needs a representation linked to *chicken* in one case and to *road* in the other.

=== user ===
so how does attention fix that for "it"?

=== assistant ===
It computes a new, contextual vector for *it* from the words before it. In the simplified version of the slides:

1. Score each earlier word, and *it* itself, by the dot product of its embedding with the embedding of *it*.
2. Turn the scores into weights with a softmax, so they are positive and sum to 1.
3. Add up the embeddings, each multiplied by its weight.

If *chicken* and *road* get the highest weights, the new vector of *it* is mostly a mix of those two, which is the picture on the slides: *it* "attends to" *chicken* and *road*. Note that attention is left to right, so at *it* the model cannot yet see *tired* or *wide*; the slides point out that at that point we do not yet know which of the two *it* refers to.

=== user ===
the slides also had "keys to the cabinet are on the table". what's that one about?

=== assistant ===
It is the same mechanism applied to grammar: syntactic agreement. The verb *are* is plural because its subject is *keys*, even though the nearest noun is *cabinet*, which is singular. To represent *are* well, the model must connect it to *keys*, a few words back. With attention, as we just saw, *are* can give a large weight to *keys* directly, however many words lie between them.

The slides' third example, *I walked along the pond, and noticed one of the trees along the bank*, is about word sense: *bank* here is a riverbank, not a financial bank, and words like *pond* and *trees* tell you so. Again, attention lets *bank* draw on those words to get the right meaning.

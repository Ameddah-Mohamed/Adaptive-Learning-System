id: team-amani-fix-047
slot: AMA-C47
record_type: correction
task_type: misconception_correction
chapter: 6
lo_ids: ["6.2"]
topic: Bias in Embeddings
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: the algorithm is neutral, but the vectors encode the associations of the training text, stereotypes included.
provenance.author: amani
provenance.created: 2026-12-30
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch06", "pdf_pages": [101, 102]}]
original.id: v3-concept-embedding-bias-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare verdict by what is neutral and what is not, how corpus associations enter the vectors, the analogy counterexamples from the slides, and a check question.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-047.txt. The build step adds the question.

=== assistant ===
You are right that the algorithm itself has no opinions: word2vec applies the same equations to every word. But the vectors are learned from human text, and they absorb the associations in that text, stereotypes included.

Embeddings put words close together when they occur in similar contexts. If a corpus mentions *nurse* mostly near *she* and *programmer* mostly near *he*, that gender association is written into the geometry of the vectors, and every system that uses them inherits it.

**A counterexample.** On the slides, the analogy method applied to embeddings trained on news text gives:

- father : doctor :: mother : nurse
- man : computer programmer :: woman : homemaker

The arithmetic was neutral; the corpus was not. Historical embeddings show the same effect: how close competence adjectives are to words for women follows the attitudes of the decade the text comes from. This is why researchers use embeddings as a tool to study cultural bias.

So bias in embeddings is not a calculation error to be ruled out. It has to be measured and, where possible, reduced, especially when the vectors feed a system that makes decisions about people.

**Check yourself:** two embeddings are trained with the same algorithm and the same settings, one on newspapers from the 1950s and one on newspapers from the 2010s. Would you expect the same distance between *woman* and *intelligent* in both? What does your answer say about where the bias comes from?

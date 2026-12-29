id: team-amani-fix-038
slot: AMA-C38
record_type: correction
task_type: misconception_correction
chapter: 2
lo_ids: ["2.5", "2.6"]
topic: Byte-Pair Encoding
structure: what is right, where it goes wrong, counterexample, check question
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: No: merges are learned once from training-corpus frequencies and replayed in the learned order on new text; the new text's frequencies play no role.
provenance.author: amani
provenance.created: 2026-12-29
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch02", "pdf_pages": [47, 55]}]
original.id: v3-concept-bpe-why-myth
original.defects: ["verdict_without_diagnosis"]
original.change: Replaced the bare "No" by what is right in the belief, the difference between token learner and token segmenter, a counterexample, and a check question.
verification.status: author_checked
verification.author_check: Compared the learner and segmenter description with the cited slides and traced the counterexample merge by merge.
verification.notes: Amani checked the original at 89c46bc. Codex edited the explanation after submission. Independent human review remains pending.

# TASK: Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.
# The question and the V3.1 answer are in shown/team-amani-fix-038.txt. The build step adds the question.

=== assistant ===
You correctly connected BPE merges with pair frequency. The mix-up is when those frequencies matter. During **training**, each merge changes the sequence of symbols, so the learner updates the pair counts before choosing the next merge.

BPE has two separate parts:

- The **token learner** runs during training. It repeatedly finds the most frequent adjacent pair in the training corpus, merges it, and records the merge. The result is an ordered list of merges.
- The **token segmenter** runs on new text. It uses the stored merge order without ranking pairs by their frequency in the new text. It splits each word into characters and then applies the learned merges, one after the other, in the order they were learned. The frequencies of the new text play no role.

**A counterexample.** Suppose training produced the merges 1. `a n` → `an`, 2. `an d` → `and`. Now we tokenise the new text "xy xy xy and". In this text the most frequent pair is `x y`, which occurs three times. If BPE merged the most frequent pairs of the new text, `xy` would become one token. The segmenter instead applies merge 1, which turns `a n d` into `an d`, and merge 2, which turns `an d` into `and`. No learned merge involves `x` or `y`, so each `xy` stays as the two tokens `x` and `y`.

With this fixed character-based segmenter, the same input symbols and word boundaries give the same split, even if the word becomes more frequent.

**Check yourself:** a tokenizer was trained on news articles, and neither `l o` nor `o l` became a merge. You then tokenise a chat log in which "lol" appears 500 times. Will "lol" be merged into a single token just because it is so frequent in the chat log?

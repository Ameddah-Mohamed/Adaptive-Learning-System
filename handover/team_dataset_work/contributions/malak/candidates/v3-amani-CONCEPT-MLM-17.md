id: v3-amani-CONCEPT-MLM-17
answer_sha256: a5d50fb9dfeec23735f4fc9a47814af985e6d8de25caa253b161baeaa1b4962b
reviewer: malak
date: 2026-12-27
decision: fix
checked_pages: ch11 p3,5,6,9,12,13,14
checks.facts_match_cited_pages: true
checks.question_is_unambiguous: true
checks.level_and_tone_fit_a_student: true
checks.judged_by_me_not_by_an_ai: true
notes: Causal attention now includes the current token, kept separate from the next-token target.

# Question and answer: shown/v3-amani-CONCEPT-MLM-17.txt

=== corrected_answer ===
**Causal language models (GPT-style)**

- A transformer with a causal mask: each token's output uses the token itself and the tokens before it.
- Trained by predicting the next word: the output at position i is used to predict token i + 1, which that position cannot see.
- Generate text left to right, one word at a time.

**Masked language models (BERT)**

- A bidirectional transformer encoder: each token's output uses the whole input, before and after it.
- Trained by masked language modelling. 15% of the tokens are sampled; of these, 80% are replaced with [MASK], 10% with a random token, and 10% are left unchanged. Only the sampled tokens enter the loss. The original BERT also used next sentence prediction.
- Produce a contextual vector for every token, but are generally not used to produce running text.
- Used by fine-tuning: a small classifier head on the [CLS] vector for sequence classification, or on every token's vector for sequence labelling.

**Why the training objectives differ.** A bidirectional model can see the next word, so predicting it would be trivial. It has to predict missing words instead.

| | Causal LM | Masked LM |
|---|---|---|
| Context of each token | itself and the tokens to its left | the whole input, left and right |
| Training objective | predict the next token, i + 1 | predict the sampled words |
| Tokens in the loss | every position | only the sampled 15% |
| Output used | next-word distribution | token vectors and the [CLS] vector |
| Typical use | generating text | classification and labelling, after fine-tuning |

**Sizes in the course:** BERT has about 100M parameters and XLM-RoBERTa about 550M, while GPT-3, a causal model, has 175 billion. Size is not what defines the two families, though: the attention mask is.

**Summary:** the attention mask decides what each token can see, which decides the training objective, which in turn decides what each model is used for.

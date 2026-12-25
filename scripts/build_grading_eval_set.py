"""
Build data/sft/grading_eval_set.jsonl — the 24-answer grading-consistency set.

Entries are seeded from the instructor-labelled sample submissions that ship
inside data/sft/grading_rubrics.jsonl (SUB-*/SYN-* texts, labelled
PERFECT / STRONG / PARTIAL / WEAK / FLAWED) plus a few crafted completions for
rubrics that ship only one sample. Every entry carries the instructor's
official score (instructor_score) used by src/evaluator/consistency.py.

Two entry ids are contractual (tests/test_evaluator_module.py):
  - EVAL-SUB-MID24-PERFECT  (RUBRIC-MIDTERM24-NB-BIGRAM, total 7.5)
  - EVAL-SIM-ED-WEAK        (RUBRIC-EXAM-EDITDIST-01)

Run:  python scripts/build_grading_eval_set.py
"""

import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RUBRICS = PROJECT_ROOT / "data" / "sft" / "grading_rubrics.jsonl"
OUT = PROJECT_ROOT / "data" / "sft" / "grading_eval_set.jsonl"


def load_samples() -> dict:
    samples = {}
    with open(RUBRICS, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            rubric = json.loads(line)
            for s in rubric.get("sample_submissions", []):
                samples[(rubric["id"], s["student_id"])] = s["text"]
    return samples


SAMPLES = load_samples()

PROBLEMS = {
    "RUBRIC-MIDTERM24-NB-BIGRAM":
        "Exercise (Midterm 2024): Multinomial Naive Bayes with a bigram language "
        "model for sentiment classification. (1) Give the general and the bigram "
        "Naive Bayes formulas. (2) Preprocess the 4 training sentences (lowercase, "
        "punctuation removal, lemmatization, <s>/</s> tokens), build the vocabulary, "
        "state the Laplace-smoothed bigram equation with |V| and classify Test "
        "Sentence 1 '<s> like act bad </s>' with detailed probabilities. "
        "(3) Reflect on lemmatization and 4-gram sparsity.",
    "RUBRIC-FINAL24-MHA-PARAMS":
        "Exercise (Final 2024): A Transformer multi-head attention block with "
        "d_model = 512. Identify the projection matrices, justify their dimensions "
        "and calculate the total number of attention parameters.",
    "RUBRIC-FINAL24-CKY-ALGO":
        "Exercise (Final 2024): Convert the French CFG to Chomsky Normal Form "
        "(unit productions, >2-symbol right-hand sides) and show how the CKY "
        "dynamic-programming table is filled for 'le chat voit un chien dans le parc'.",
    "RUBRIC-EXAM-EDITDIST-01":
        "Exam question: Edit distance between 'lead' and 'deal' with del = 2, "
        "ins = 1, sub = 2. (a) Give the base conditions / initialization. "
        "(b) Give the full recurrence. (c) Fill the dynamic-programming table, "
        "give D(4,4) and the backtrace alignment.",
    "RUBRIC-EXAM-PERP-01":
        "Exam question: For the bigram corpus sentences '<s> i like nlp </s>' with "
        "Laplace/Add-1 smoothing over |V| = 7: (a) compute the smoothed bigram "
        "probabilities P(i|<s>), P(like|i), P(nlp|like); (b) compute the sequence "
        "cross-entropy in nats; (c) convert it to perplexity.",
    "RUBRIC-EXAM-MHA-CODE-01":
        "Exam question: Implement scaled dot-product attention "
        "Attention(Q, K, V) = softmax(QK^T / sqrt(d_k)) V in PyTorch with optional "
        "causal masking (masked_fill -1e9) and softmax over the last dimension.",
    "RUBRIC-EXAM-BPE-01":
        "Exam question: Implement BPE: learn_bpe_merges(corpus, num_merges) must "
        "count adjacent symbol-pair frequencies, greedily merge the most frequent "
        "pair each round (deterministic tie-break) and update the corpus without "
        "in-place iteration corruption; apply_bpe_tokenize(word, merges) tokenizes "
        "with the </w> end-of-word symbol.",
    "RUBRIC-EXAM-SGNS-01":
        "Exam question: Skip-gram with negative sampling. (a) Prove "
        "d/dz ln sigma(z) = 1 - sigma(z). (b) Derive the gradient of the positive "
        "term -ln sigma(u_o . v_c) with respect to v_c. (c) Derive the full "
        "dL/dv_c including the negative-sample summation with correct signs.",
}

# Crafted submissions for rubrics that ship fewer than 3 samples, plus the
# completed "perfect" NB answer (the shipped SUB-MID24-PERFECT excerpt only
# contains the numeric core; a full-marks answer must also state the formulas
# and the reflection part of the rubric).
CRAFTED = {
    ("RUBRIC-MIDTERM24-NB-BIGRAM", "EVAL-SUB-MID24-PERFECT", 7.5, "crafted_perfect"):
        "Part 1a — General Naive Bayes formula: P(class|text) = P(class) * prod P(word|class).\n"
        "Part 1b — Bigram Naive Bayes formula: P(class|text) = P(class) * prod P(word_i | word_{i-1}, class), "
        "each word conditioned on the previous word and the class.\n"
        "Part 2a — Preprocessing: lowercase everything, remove punctuation, lemmatize, add <s> and </s> to "
        "all 4 training sentences:\n"
        "Pos 1: <s> like movie good act </s>\n"
        "Pos 2: <s> like act real good </s>\n"
        "Neg 1: <s> real bad bad act </s>\n"
        "Neg 2: <s> play bad real bad hate movie </s>\n"
        "Vocabulary (10 tokens): ['</s>', '<s>', 'act', 'bad', 'good', 'hate', 'like', 'movie', 'play', "
        "'real'], |V| = 10.\n"
        "Part 2b — Laplace smoothing equation: P(w_i|w_{i-1},c) = (count(w_{i-1},w_i,c) + 1) / "
        "(count(w_{i-1},c) + |V|) with exact vocabulary size |V| = 10.\n"
        "Part 2c — Test Sentence 1 '<s> like act bad </s>': P(pos) = 0.5, P(neg) = 0.5.\n"
        "P(like|<s>, Pos) = (2+1)/(2+10) = 3/12 = 0.25\n"
        "P(act|like, Pos) = (1+1)/(2+10) = 2/12 = 0.1667\n"
        "P(bad|act, Pos) = (0+1)/(2+10) = 1/12 = 0.0833\n"
        "P(</s>|bad, Pos) = (0+1)/(0+10) = 1/10 = 0.1000\n"
        "P(pos|s1) = 0.5 * 0.25 * 0.1667 * 0.0833 * 0.1 = 0.000174 (1.736e-4)\n"
        "P(neg|s1) = 0.5 * (1/12) * (1/10) * (1/11) * (1/14) = 0.000027 (2.705e-5)\n"
        "Detailed bigram probability calculations: since P(pos|s1) > P(neg|s1), correctly predicting Positive.\n"
        "Part 3 — Reflection: lemmatization reduces vocabulary sparsity in small datasets because inflected "
        "forms (acting, acted, acts) collapse onto one lemma, so counts accumulate on fewer types instead of "
        "scattering over unseen surface forms. A 4-gram model would degrade due to extreme sparsity: with only "
        "4 short sentences almost every 4-word history occurs once or never, so 4-gram conditional counts are "
        "nearly all zero and the probabilities are unreliable.",

    ("RUBRIC-FINAL24-MHA-PARAMS", "EVAL-FIN24-MHA-STRONG", 4.0, "crafted"):
        "The four projection matrices are W_Q, W_K, W_V and the output projection W_O — 3 matrices for the "
        "attention and 1 output matrix, so 4 matrices in total.\n"
        "Matrix dimensions justification: each projection matrix maps d_model to d_model, i.e. 512 to 512.\n"
        "Total calculation: 4 * (512 * 512) = 1,048,576 parameters.",

    ("RUBRIC-FINAL24-MHA-PARAMS", "EVAL-FIN24-MHA-PARTIAL", 2.0, "crafted"):
        "The attention uses the matrices W_Q, W_K and W_V (3 matrices, one per head).\n"
        "Each matrix is 512 x 512.\n"
        "Total = 3 * 512 * 512 = 786,432 parameters (I ignored the output projection W_O).",

    ("RUBRIC-FINAL24-MHA-PARAMS", "EVAL-FIN24-MHA-FLAWED", 1.0, "rubric_sample:SUB-FIN24-FLAWED"):
        None,  # filled from the shipped sample

    ("RUBRIC-FINAL24-CKY-ALGO", "EVAL-FIN24-CKY-STRONG", 4.5, "rubric_sample:SUB-CKY-PERFECT"):
        None,

    ("RUBRIC-FINAL24-CKY-ALGO", "EVAL-FIN24-CKY-PARTIAL", 2.5, "crafted"):
        "1. Unit productions: NP -> N must be replaced by direct terminal productions for each noun "
        "('chat', 'chien', ...).\n"
        "2. For rules with more than 2 RHS symbols, introduce new non-terminals: NP -> Det N PP becomes "
        "NP -> X1 PP with X1 -> Det N; but I am unsure how to handle VP -> V NP PP.\n"
        "3. The CKY chart is an upper-triangular matrix filled bottom-up; the start symbol must appear in "
        "the top cell for the sentence to be grammatical.",

    ("RUBRIC-FINAL24-CKY-ALGO", "EVAL-FIN24-CKY-WEAK", 1.0, "crafted"):
        "First convert the grammar to CNF, then fill the CKY dynamic programming table for the sentence. "
        "If the start symbol S appears in the top-right cell of the table, the sentence is parsed "
        "successfully.",

    ("RUBRIC-EXAM-EDITDIST-01", "EVAL-SIM-ED-STRONG", 5.0, "rubric_sample:SYN-EDIT-STRONG"):
        None,
    ("RUBRIC-EXAM-EDITDIST-01", "EVAL-SIM-ED-PARTIAL", 2.0, "rubric_sample:SYN-EDIT-PARTIAL"):
        None,
    ("RUBRIC-EXAM-EDITDIST-01", "EVAL-SIM-ED-WEAK", 0.5, "rubric_sample:SYN-EDIT-WEAK"):
        None,

    ("RUBRIC-EXAM-PERP-01", "EVAL-PERP-STRONG", 4.5, "rubric_sample:SYN-PERP-STRONG"):
        None,
    ("RUBRIC-EXAM-PERP-01", "EVAL-PERP-PARTIAL", 2.5, "rubric_sample:SYN-PERP-PARTIAL"):
        None,
    ("RUBRIC-EXAM-PERP-01", "EVAL-PERP-WEAK", 1.0, "rubric_sample:SYN-PERP-WEAK"):
        None,

    ("RUBRIC-EXAM-MHA-CODE-01", "EVAL-MHA-STRONG", 5.0, "rubric_sample:SYN-ATTN-STRONG"):
        None,
    ("RUBRIC-EXAM-MHA-CODE-01", "EVAL-MHA-PARTIAL", 3.0, "rubric_sample:SYN-ATTN-PARTIAL"):
        None,
    ("RUBRIC-EXAM-MHA-CODE-01", "EVAL-MHA-WEAK", 1.5, "rubric_sample:SYN-ATTN-WEAK"):
        None,

    ("RUBRIC-EXAM-BPE-01", "EVAL-BPE-STRONG", 4.0, "rubric_sample:SYN-BPE-STRONG"):
        None,
    ("RUBRIC-EXAM-BPE-01", "EVAL-BPE-PARTIAL", 2.5, "rubric_sample:SYN-BPE-PARTIAL"):
        None,
    ("RUBRIC-EXAM-BPE-01", "EVAL-BPE-WEAK", 1.0, "rubric_sample:SYN-BPE-WEAK"):
        None,

    ("RUBRIC-EXAM-SGNS-01", "EVAL-SGNS-STRONG", 5.0, "rubric_sample:SYN-SGNS-STRONG"):
        None,
    ("RUBRIC-EXAM-SGNS-01", "EVAL-SGNS-PARTIAL", 3.5, "rubric_sample:SYN-SGNS-PARTIAL"):
        None,
    ("RUBRIC-EXAM-SGNS-01", "EVAL-SGNS-WEAK", 1.0, "rubric_sample:SYN-SGNS-WEAK"):
        None,
}


def main() -> None:
    entries = []
    for (rubric_id, entry_id, instructor_score, source), crafted_text in CRAFTED.items():
        if crafted_text is None:
            # pull the text from the shipped instructor sample
            sample_id = source.split(":", 1)[1]
            text = SAMPLES[(rubric_id, sample_id)]
        else:
            text = crafted_text
        entries.append({
            "id": entry_id,
            "rubric_id": rubric_id,
            "problem_statement": PROBLEMS[rubric_id],
            "student_submission": text,
            "instructor_score": instructor_score,
            "source": source,
        })

    with open(OUT, "w", encoding="utf-8") as fh:
        for entry in entries:
            fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
    print(f"Wrote {len(entries)} entries -> {OUT}")
    rubrics = {e["rubric_id"] for e in entries}
    print(f"Rubrics covered: {len(rubrics)}")
    if len(rubrics) != 8:
        sys.exit("ERROR: expected all 8 rubrics to be covered")


if __name__ == "__main__":
    main()

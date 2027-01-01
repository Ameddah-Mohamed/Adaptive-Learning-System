"""Build assignments/<member>.csv, assignments/readings.csv and private_data/malak_candidates.jsonl from the audit (standard library only).

    python handover/team_dataset_work/tools/build_assignments.py

One line is one slot: one row to write. The lists below are the plan of TEAM_DATASET_PLAN.md in machine-readable form.
Minutes are planning assumptions, not measurements; the pilot (wave 1) exists to correct them.
"""
import collections
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEAM = HERE.parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import pilot
from audit_v31 import write  # noqa: E402

AUDIT, OUT = TEAM / "audit", TEAM / "assignments"
read = lambda p: list(csv.DictReader(p.open(encoding="utf-8")))
LO = {x["lo"]: x for x in read(AUDIT / "coverage_targets.csv")}
MINUTES = {"math_fix": 12, "trace_fix": 10, "review_fix": 5, "belief_fix": 8, "math_new": 20, "concept_new": 15, "dialogue": 25, "implement": 35, "debug": 20, "grading": 16, "candidate": 5}
REVIEW_MINUTES = {"math_fix": 5, "trace_fix": 4, "review_fix": 3, "belief_fix": 3, "math_new": 7, "concept_new": 4, "dialogue": 8, "implement": 12, "debug": 7, "grading": 6, "candidate": 0}
READ_MINUTES = {"math": 5, "output": 4}          # reading one propagated row: solve the question, follow the answer, sign
B, I, A = "beginner", "intermediate", "advanced"

MATH_MOHAMMED = [
    ("2.6", I, "Learn three BPE merges from a five-word corpus with counts. Recount the pairs after every merge."),
    ("2.8", A, "Fill the complete edit-distance table for two words (insert 1, delete 1, substitute 2), then trace back one alignment."),
    ("3.1", B, "Write the factors of one sentence probability under a unigram, a bigram and a trigram model, and say what each model forgets."),
    ("3.2", I, "Start from four short sentences with <s> and </s>: count, estimate the bigram probabilities, then score a fifth sentence."),
    ("3.4", I, "Two models give probabilities for the words of the same sentence. Compute both perplexities and say which model is better and why."),
    ("3.5", B, "Turn a small next-word distribution into cumulative intervals and generate three words from three given random numbers."),
    ("3.7", A, "From raw bigram counts, compute the add-one probability, the reconstituted count and the discount of one bigram."),
    ("3.8", A, "Three settings of the interpolation weights are proposed. Choose one by the log-likelihood of a short held-out text."),
    ("4.2", I, "Classify one document twice: with products of probabilities and with sums of logs. Show that the decision is the same."),
    ("4.3", I, "Start from six labelled texts: build the vocabulary, the class counts, the priors and the full add-one likelihood table."),
    ("4.4", B, "Work the sentiment example from raw reviews to the decision. One test word is not in the vocabulary."),
    ("4.7", B, "Start from a list of true labels and a list of predictions (three classes): build the confusion matrix, then precision and recall per class."),
    ("5.2", B, "Extract three features from a short review, compute z = w.x + b, then the sigmoid, then the decision."),
    ("5.3", I, "Compute the cross-entropy loss of three examples and their mean. Say which example costs most and why."),
    ("5.4", A, "One SGD step for logistic regression with two features: prediction, loss, gradient, update, and the loss after the update."),
    ("5.5", A, "Derive the gradient of the cross-entropy loss with an L2 penalty and explain what the extra term does to the weights.", "derivation"),
    ("5.6", I, "Three-class logistic regression: scores, exponentials, their sum, the three probabilities, the loss of the true class."),
    ("6.3", B, "Build the term-document matrix and the word-word matrix (window of one word) of two short texts."),
    ("6.4", I, "Rank three words by similarity to a fourth, with the dot product and with the cosine. Explain why the order changes."),
    ("6.5", I, "Start from three short texts: count, document frequencies, idf, then the full tf-idf table."),
    ("6.6", A, "SGNS loss of one training pair, starting from the vectors: dot products, sigmoids, logs, sum."),
    ("12.5", I, "Relevance of six ranked documents is given: precision and recall at every rank, then interpolated precision at three recall levels."),
    ("12.6", I, "Rank three passages with a dense retriever (dot products), then re-order the best two with given re-ranker scores."),
]
MATH_AMANI = [
    ("7.1", B, "One neuron, the same weighted sum, three activations (sigmoid, tanh, ReLU). Compare the three outputs."),
    ("7.3", I, "Forward pass through a network with two inputs, two hidden ReLU units and a softmax over two classes."),
    ("7.5", I, "Feed-forward language model with a window of three words: shapes of every matrix, then the number of parameters."),
    ("7.6", A, "Derive all gradients of a small computation graph with the chain rule, from the loss back to the inputs.", "derivation"),
    ("8.1", B, "Unroll an RNN over three words: list every matrix product with its shapes and say which matrices are shared."),
    ("8.2", I, "Teacher forcing: the model's distribution at three steps is given. Compute the loss of each step and the mean."),
    ("8.5", A, "One complete LSTM step with small numbers: forget, input and output gate, candidate, cell state, hidden state."),
    ("8.6", I, "Encoder-decoder without attention: which state feeds which step, and how many parameters each part has."),
    ("9.2", I, "Two token vectors and small matrices W_Q, W_K, W_V: compute Q, K, V and the scaled score matrix."),
    ("9.3", A, "Two heads on two tokens with d = 4: split, one output per head (given), concatenate, multiply by W_O."),
    ("9.5", B, "Count the positions a token may attend to in a causal model of N tokens, in total and per row, and see what happens when N doubles."),
    ("9.7", I, "Language-model head with tied embeddings: a hidden vector of size 3 and a vocabulary of four words give logits, then the most likely word."),
    ("10.2", I, "The same next-word distribution under greedy decoding, top-k and top-p: which words can each method produce?"),
    ("10.3", B, "Build inputs and targets for language-model pretraining from one text of eight tokens, then compute the mean loss from given probabilities."),
    ("10.6", B, "Estimate the number of parameters of a GPT-style model from its width and number of layers. State every approximation."),
    ("10.7", A, "Derive why xW + (xA)B equals x(W + AB), and what this means for training and for merging a LoRA adapter.", "derivation"),
]
MATH_YACINE = [
    ("11.2", B, "Words become subwords, then [CLS] and [SEP] are added and the sequence is cut at the maximum length. Follow the counts."),
    ("11.3", I, "Masked language modelling on a sequence of 200 tokens: expected numbers of chosen, masked, replaced and kept tokens, and which ones enter the loss."),
    ("13.6", A, "Fill a CKY table for a five-word sentence with a small grammar in Chomsky normal form. Show every split point that succeeds."),
    ("13.8", I, "Two parse trees in bracket form: list the labelled spans of both, then compute labelled precision and recall."),
    ("14.3", I, "Arc-standard parsing of a five-word sentence: stack, buffer, action and new arc at every step."),
    ("14.4", A, "Derive the training pairs (configuration, action) that the oracle produces from one gold tree, with the reason for each action."),
    ("15.1", I, "Ring All-Reduce with three workers and vectors of three numbers: show what each worker holds after every step."),
]
IMPLEMENT = [
    ("2.3", B, "A small ELIZA: an ordered list of regex rules with capture groups and pronoun swapping."),
    ("2.5", B, "Greedy longest-match (MaxMatch) word segmentation, with single characters as the fallback."),
    ("3.5", B, "Generate a sentence from a bigram model; random numbers are passed in, so that the output is fixed."),
    ("3.8", I, "Linear interpolation of unigram, bigram and trigram estimates, and a grid search for the weights on held-out text."),
    ("7.6", A, "Forward and backward pass of a two-layer network in NumPy, checked against numerical gradients."),
    ("8.1", I, "RNN forward pass over a sequence, compared with torch.nn.RNN."),
    ("8.2", I, "One training step of an RNN language model with teacher forcing: shifted targets and cross-entropy."),
    ("8.5", A, "An LSTM cell from its equations, compared with torch.nn.LSTMCell."),
    ("9.4", A, "A pre-norm transformer block: residual stream, attention (may be given), feed-forward layer. Test shapes and residual path."),
    ("9.7", I, "A language-model head that shares its weights with the embedding layer. Test that both use one tensor."),
    ("10.7", I, "A LoRA wrapper around nn.Linear: frozen base weights, zero initial change, and a merge function."),
    ("11.3", I, "Create masked-language-model inputs and labels with the 80/10/10 rule and a fixed random generator."),
    ("12.4", B, "Build an inverted index and answer AND queries by intersecting sorted postings lists."),
    ("12.6", I, "Dense retrieval: normalise, score with a matrix product, return the best k passages."),
]
DEBUG = [
    ("2.6", I, "BPE segmentation applies the merges in the wrong order."),
    ("2.8", I, "The backtrace of the edit-distance table follows the wrong neighbour when costs tie or letters match."),
    ("3.8", B, "The interpolation weights do not sum to one, so the probabilities do not either."),
    ("4.7", I, "A function that should return macro-averaged recall returns the micro average."),
    ("5.5", I, "The L2 penalty is also applied to the bias, or has the wrong sign in the update."),
    ("6.3", B, "The co-occurrence window also counts the target word itself."),
    ("8.6", I, "The decoder starts from a zero state instead of the last encoder state."),
    ("10.2", I, "Top-p removes the word that crosses the threshold."),
    ("11.4", A, "Mean pooling of BERT outputs includes the padding tokens."),
    ("12.4", B, "The query is not normalised like the documents, so nothing is found."),
]
GRADING = [("2.6", "a short Python function"), ("3.7", "a calculation"), ("4.3", "a calculation"), ("5.4", "a derivation"), ("6.5", "a calculation"), ("7.6", "a derivation"), ("8.5", "a written explanation"),
           ("9.2", "a short PyTorch function"), ("10.2", "a calculation"), ("11.3", "a written explanation"), ("12.5", "a calculation"), ("13.6", "a table"), ("14.3", "a list of parser steps")]
CONCEPT_MOHAMMED = ("3.3", "3.5", "3.6", "4.4", "6.3", "6.4")
GROUNDED = ("1.4", "1.5", "9.1", "10.4", "10.8", "11.1", "12.4", "13.7")
CHAPTER_DIALOGUES = {  # chapter: objective for a student who is stuck, uses a wrong method, asks a follow-up, changes the question
    2: ("2.8", "2.6", "2.7", "2.1"), 3: ("3.7", "3.4", "3.1", "3.8"), 4: ("4.3", "4.7", "4.2", "4.6"), 5: ("5.4", "5.6", "5.1", "5.5"), 6: ("6.5", "6.6", "6.2", "6.4"),
    7: ("7.6", "7.3", "7.2", "7.1"), 8: ("8.5", "8.1", "8.6", "8.4"), 9: ("9.2", "9.3", "9.1", "9.5"), 10: ("10.2", "10.7", "10.5", "10.6"), 11: ("11.3", "11.2", "11.1", "11.4"),
    12: ("12.5", "12.6", "12.4", "12.1"), 13: ("13.6", "13.2", "13.1", "13.4"), 14: ("14.3", "14.4", "14.1", "14.3")}
DIALOGUE = {
    "stuck": "The student does not know how to start or go on. Give hints that become stronger; the result comes only in the last answer.",
    "wrong_method": "The student shows work with a wrong idea. Name the idea, ask a question that exposes it, let the student repair the work, then confirm.",
    "follow_up": "The student asks two or three questions that build on each other, using words such as 'that' or 'the second one'. Later answers use earlier ones.",
    "changed_question": "The student changes a number, an assumption or the wished level in the middle. Keep what still holds and redo only what changes."}
CONCEPT_FORMS = [("concept_explanation", B, "for a student who is new to the topic: intuition and one small example"), ("concept_comparison", I, "as a comparison with the closest other idea of the course"),
                 ("concept_explanation", A, "for a student who knows the basics: limits, consequences, precise terms"), ("claim_check", I, "as a student's claim to judge; the claim is partly right"),
                 ("concept_mcq", I, "as a multiple-choice question whose wrong options are typical errors")]
FIX = {"packed_step": "write the values between packed operations", "formula_to_result": "put the numbers into the formula first", "no_computed_step": "show every computation",
       "table_not_shown": "show the table", "output_before_trace": "trace the program line by line; give the output last"}


# V3.1 sorts the objectives of a row by number, so the first one is not always the main one. Main objective of three beliefs, found by reading:
MAIN = {"v3-concept-lora-myth": "10.7", "v3-concept-mlm-myth": "11.3", "v3-concept-seq2seq-myth": "8.6"}
WRONG_LABEL = {x["id"]: x for x in read(AUDIT / "v31_metadata_corrections.csv") if x["change"] == "wrong objective" and not x["confirmed_by"].strip()}
# defects of a V3.1 question that a solver found while the results were recomputed
QUESTION_DEFECT = {"v3-fin-perceptron-0b0ac76f": "Options A and B of this question are the same function. Change the wrong one into a real error, and give the reason in original.question_changed."}
# Approved new rows and decisions that stay, also if confirmed label corrections lower the need.
KEEP_NEW, KEEP_DECISIONS = {"9.7": 5}, {"8.2": 3}

# Who reads the rows that follow a model correction. Nobody reads rows made after the own model. Whole families stay with one reader.
# Mohammed reads Amani's families, Yacine and Amani those of Mohammed, Mohammed and Amani those of Yacine.
AMANI_READS = {"bpe-pairs", "edit-first-row", "regex-sub", "bigram-zip", "ppl", "sigmoid",
               "argmax-batch", "embedding-shape", "no-grad", "cumsum-topp", "recall-k","EX-LR", "bce", "logreg_prob", "EX-SGNS-OBJ", "sgns", "sgns_v3.update", "sgns_x.w_update", "cosine", "EX-PPMI", "EX-CALC-PERP",       # logistic regression, embeddings
               "attention-shapes", "causal-mask", "heads-shape", "residual", "ignore-index"}                                                        # transformer programs


def readings():
    out = []
    for author in ("mohammed", "amani", "yacine"):
        family = collections.defaultdict(list)
        for x in read(AUDIT / f"family_rows_{author}.csv"):
            if x["task_type"] != "code_review":
                family[x["group"]].append(x)
        for g, xs in family.items():
            models = [x["id"] for x in xs if x["write_a_correction"] == "yes"]
            reader = "amani" if g in AMANI_READS else {"mohammed": "yacine", "amani": "mohammed", "yacine": "mohammed"}[author]
            assert reader != author, g
            out += [{"reader": reader, "author_of_the_model": author, "group": g, "chapter": x["chapter"], "id": x["id"], "model_rows": " ".join(models),
                     "minutes": READ_MINUTES["output" if author == "yacine" else "math"]} for x in xs if x["id"] not in models]
    return sorted(out, key=lambda x: (x["reader"], x["author_of_the_model"], int(x["chapter"]), x["group"], x["id"]))


def concept_slots(objectives):
    out = []
    for lo in objectives:
        n = max(int(LO[lo]["new_rows_to_write"]), KEEP_NEW.get(lo, 0))
        forms = CONCEPT_FORMS[:n] if n > 1 else [("concept_explanation", I, "as a clear answer with one example")]
        for i, (task, level, how) in enumerate(forms):
            if lo in GROUNDED and i == min(1, n - 1):
                task, how = "grounded_answer", "from one or two numbered passages that YOU wrote in your own words from the slides; cite them with [n]"
            out.append((lo, task, level, f"{LO[lo]['title']}: {how}.", "concept_new"))
    return out


def main():
    OUT.mkdir(exist_ok=True)
    decisions = read(AUDIT / "v31_row_decisions.csv")
    level = {x["id"]: x["difficulty"] for x in decisions}
    slots = collections.defaultdict(list)

    def add(member, kind, task, lo, difficulty, text, effort, wave, original="", defects="", variant=""):
        lo = MAIN.get(original, lo)
        if original in WRONG_LABEL:
            text += f" (The objective {lo} of V3.1 looks wrong; proposed: {WRONG_LABEL[original]['lo_ids'].split()[0]}. Not confirmed yet, so keep {lo}.)"
        if original in QUESTION_DEFECT:
            text, defects = f"{text} {QUESTION_DEFECT[original]}", defects + "+unclear_question"
        slots[member].append({"slot": "", "wave": wave, "kind": kind, "task_type": task, "chapter": lo.split(".")[0], "lo": lo, "difficulty": difficulty, "variant": variant,
                              "original_id": original, "defects": defects, "task": text, "minutes": MINUTES[effort], "review_minutes": REVIEW_MINUTES[effort], "effort": effort})

    for member in ("mohammed", "amani", "yacine"):
        n = collections.Counter()
        for x in read(AUDIT / f"family_rows_{member}.csv"):
            if x["write_a_correction"] != "yes":
                continue
            n[x["group"]] += 1
            if member == "yacine" and x["task_type"] == "code_review":
                text, effort, defects = "Say why the code is right, line by line where it matters, and which typical bug it avoids.", "review_fix", "canned_text"
            else:
                text = "; ".join(FIX[d] for d in x["defects"].split("+"))
                text = text[0].upper() + text[1:] + f" (family {x['group']})."
                text += " Use another layout or route than in the first correction of this family." if n[x["group"]] > 1 else ""
                effort, defects = ("trace_fix" if member == "yacine" else "math_fix"), x["defects"]
            add(member, "correction", x["task_type"], x["lo_ids"].split()[0], level[x["id"]], text, effort, 2, x["id"], defects)
    # two beliefs per chapter 2 to 14; the longest answers are left alone, the shortest explain least
    for ch in range(2, 15):
        mine = sorted((x for x in decisions if x["decision"] == "correct_by_hand_if_selected" and x["chapter"] == str(ch)), key=lambda x: (int(x["answer_tokens"]), x["id"]))
        for x in mine[:2]:
            add("amani", "correction", x["task_type"], x["lo_ids"].split()[0], x["difficulty"], "Say what is right in the belief, where it goes wrong, give a counterexample, and end with one check question.", "belief_fix", 2, x["id"], "verdict_without_diagnosis")

    for member, plan in (("mohammed", MATH_MOHAMMED), ("amani", MATH_AMANI), ("yacine", MATH_YACINE)):
        for lo, d, text, *task in plan:
            add(member, "extension", task[0] if task else "multi_step_exercise", lo, d, text, "math_new", 3)
    for lo, task, d, text, effort in concept_slots(CONCEPT_MOHAMMED):
        add("mohammed", "extension", task, lo, d, text, effort, 2)
    for lo, task, d, text, effort in concept_slots([k for k, x in LO.items() if int(x["new_rows_to_write"]) and k not in CONCEPT_MOHAMMED]):
        add("malak", "extension", task, lo, d, text, effort, 2)
    for ch, los in CHAPTER_DIALOGUES.items():
        for (state, text), lo in zip(DIALOGUE.items(), los):
            d = {"stuck": B, "wrong_method": I, "follow_up": (B, I)[ch % 2], "changed_question": A}[state]
            add("amani" if state in ("stuck", "wrong_method") else "malak", "extension", "tutoring_dialogue", lo, d, text, "dialogue", 2, variant=state)
    for lo, d, text in IMPLEMENT:
        add("yacine", "extension", "code_implementation", lo, d, text, "implement", 2)
    for lo, d, text in DEBUG:
        add("yacine", "extension", "code_debugging", lo, d, text, "debug", 2)
    for lo, what in GRADING:
        for band, d in (("35 to 65 %", I), ("65 to 95 %", A)):
            add("yacine", "extension", "submission_assessment", lo, d, f"One exercise with a marking scheme; the student hands in {what}. This submission deserves {band} of the points.", "grading", 2, variant=band)

    # numbering, and a pilot of five slots that touches every kind of work
    for member, xs in slots.items():
        count, seen = collections.Counter(), collections.Counter()
        for x in xs:
            letter = "C" if x["kind"] == "correction" else "E"
            count[letter] += 1
            x["slot"] = f"{member[:3].upper()}-{letter}{count[letter]:02d}"
        efforts = list(dict.fromkeys(x["effort"] for x in xs))
        for i in range(5):
            e = efforts[i % len(efforts)]
            next(x for x in xs if x["effort"] == e and x["wave"] != 1)["wave"] = 1
        xs.sort(key=lambda x: x["wave"])
        if member == "malak":
            xs.extend(pilot.assignments())
        write(OUT / f"{member}.csv", xs)

    write(OUT / "readings.csv", texts := readings())
    kept_back = TEAM / "private/not_handed_out.txt"          # waiting rows that the dataset lead keeps back, one identifier per line
    kept_back = set(kept_back.read_text(encoding="utf-8").split()) if kept_back.exists() else set()
    chosen, rows = [], [json.loads(x) for x in (TEAM / "private/concept_candidates.jsonl").read_text(encoding="utf-8").splitlines()]
    for lo, x in LO.items():
        waiting = sorted((r for r in rows if r["lo"] == lo and r["id"] not in kept_back), key=lambda r: (len([f for f in r["auto_flags"].split(";") if f.strip()]), r["id"]))
        chosen += waiting[:max(int(x["candidates_to_review"]), KEEP_DECISIONS.get(lo, 0))]
    (TEAM / "private_data/malak_candidates.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in chosen), encoding="utf-8", newline="\n")

    schedule(slots, texts, len(chosen))


def reviewer(slot):
    if slot.startswith("YAC-"):
        if slot.startswith("YAC-E") and int(slot[5:]) >= 32:
            return "amani" if int(slot[5:]) <= 43 else "mohammed"
        return "lead"
    if slot in pilot.BY_SLOT:
        return "amani"
    return {"MOH": "amani", "AMA": "mohammed", "MAL": "yacine"}[slot[:3]]


def schedule(slots, texts, candidates):
    reviews = [dict(slot=x["slot"], author=m, reviewer=reviewer(x["slot"]), minutes=x["review_minutes"])
               for m, xs in slots.items() for x in xs]
    write(OUT / "reviews.csv", reviews)
    summary = {}
    for m in [*slots, "lead"]:
        xs = slots.get(m, [])
        decisions = candidates if m == "malak" else 0
        mine = [x for x in reviews if x["reviewer"] == m]
        reading = [x for x in texts if x["reader"] == m]
        times = [sum(int(x["minutes"]) for x in part) for part in (xs, mine, reading)]
        times[0] += decisions * MINUTES["candidate"]
        summary[m] = {
            "corrections": sum(x["kind"] == "correction" for x in xs),
            "extensions": sum(x["kind"] == "extension" for x in xs),
            "candidates_to_review": decisions,
            "by_effort": dict(collections.Counter(x["effort"] for x in xs)),
            "difficulty_of_extensions": dict(collections.Counter(x["difficulty"] for x in xs if x["kind"] == "extension")),
            "reviews_work_of": dict(collections.Counter(x["author"] for x in mine)),
            "readings": len(reading),
            **{k: round(v / 60, 1) for k, v in zip(("own_hours", "review_hours", "reading_hours", "total_hours"), [*times, sum(times)])}}
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()

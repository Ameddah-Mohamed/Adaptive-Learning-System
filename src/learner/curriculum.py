"""
Course structure used by the learner model: chapters, prerequisite graph,
and the mapping from free-text topics / coding tasks to a chapter.

Chapter numbers follow the team curriculum (frontend/src/lib/curriculum.ts and
src/rag/config.py): 1-11, then 14 (QA/IR/RAG), 18 (constituency parsing) and
19 (dependency parsing). The appendix on distributed training has no chapter
number, so it is not tracked by the learner model.
"""

import re
from typing import Dict, List, Optional

# Course chapter number -> title (same titles as the frontend curriculum).
CHAPTERS: Dict[int, str] = {
    1: "Introduction to Natural Language Processing",
    2: "Regular Expressions, Tokenization & Edit Distance",
    3: "Language Modeling",
    4: "Naive Bayes, Text Classification & Sentiment Analysis",
    5: "Logistic Regression",
    6: "Vector Semantics & Embeddings",
    7: "Neural Networks & Neural Language Models",
    8: "Recurrent Neural Networks & LSTMs",
    9: "The Transformer",
    10: "Large Language Models",
    11: "Masked Language Models",
    14: "Question Answering, Information Retrieval & RAG",
    18: "Context-Free Grammars & Constituency Parsing",
    19: "Dependency Parsing",
}

# Direct prerequisites of each chapter. Only direct edges are listed: the rest
# follow transitively (e.g. 9 needs 8, which needs 3 and 7).
PREREQUISITES: Dict[int, List[int]] = {
    1: [],
    2: [1],        # tokenization builds on what text/words are
    3: [2],        # n-gram counts need tokenized text
    4: [3],        # Naive Bayes reuses n-gram probabilities and smoothing
    5: [4],        # discriminative vs generative classifier, same tasks and metrics
    6: [5],        # word2vec is logistic regression on word/context pairs
    7: [5, 6],     # a neuron is a logistic unit; neural LMs consume embeddings
    8: [3, 7],     # RNN language models: language modeling + neural networks
    9: [8],        # attention is introduced on top of encoder-decoder RNNs
    10: [9],       # LLMs are decoder-only transformers
    11: [9],       # BERT is an encoder-only transformer
    14: [6, 10],   # retrieval uses vector similarity; RAG generates with an LLM
    18: [2],       # grammars operate over tokenized sentences
    19: [18],      # dependency structure is taught after constituency
}

# Coding tasks in src/evaluator/coding_tasks/ -> chapter they practise.
CODING_TASK_CHAPTER: Dict[str, int] = {
    "task_01_bpe": 2,
    "task_02_attention": 9,
    "task_03_perplexity": 3,
}

# Keyword rules for free-text topics (exercise bank, quiz requests, grader).
# Checked in order, so more specific rules come first: "Edit Distance: Parsing
# to Passing" must reach chapter 2 before the parsing rule, and
# "BERT Token Classification" chapter 11 before the classification rule.
# A rule that maps to None marks a topic that is deliberately not tracked.
_TOPIC_RULES = [
    (r"all-?reduce|distributed", None),
    (r"edit distance|levenshtein", 2),
    # word2vec before the LLM rule ("negative sampling" is not LLM decoding);
    # tf-idf is introduced in chapter 6, before retrieval reuses it.
    (r"word2vec|skip-?gram|\bcbow\b|tf-?idf", 6),
    (r"\bbm25\b|question answering|information retrieval|\brag\b|retriev", 14),
    (r"dependency|\buas\b|\blas\b", 19),
    (r"\bcky\b|chomsky|\bcnf\b|constituen|context-free|\bcfg\b|attachment|parsing|grammar", 18),
    (r"\bbert\b|masked", 11),
    (r"seq2seq|encoder-decoder", 8),
    (r"kv-?cache|beam search|nucleus|top-?p\b|temperature|sampling|large language model"
     r"|\bllms?\b|pretrain|fine-?tun", 10),
    (r"transformer|attention|positional|multi-head", 9),
    (r"\brnns?\b|lstm|recurrent|viterbi|\bhmm\b|pos tagging", 8),
    (r"neural", 7),
    # Perplexity before the logistic-regression rule: perplexity questions
    # often say "exponential of the cross-entropy".
    (r"perplexity", 3),
    (r"\bp?pmi\b|cosine|vector semantics|word vectors|embedding", 6),
    (r"logistic regression|cross-entropy|sigmoid|softmax", 5),
    (r"naive bayes|precision|recall|\bf1\b|confusion|classif|sentiment|spam|\bner\b"
     r"|named entity|metric", 4),
    (r"perplexity|n-?gram|bigram|trigram|unigram|smoothing|laplace|lidstone|add-|good-turing"
     r"|kneser|interpolation|backoff|language model", 3),
    (r"zipf|token|normali[sz]|morpholog|regular expression|regex|\bbpe\b|byte-pair|stemm|lemma", 2),
    (r"introduction|ethic|bias", 1),
]
_COMPILED_RULES = [(re.compile(p, re.IGNORECASE), ch) for p, ch in _TOPIC_RULES]


def resolve_chapter(topic: Optional[str] = None, chapter: Optional[int] = None) -> Optional[int]:
    """
    Course chapter for an activity, or None if it is not tracked.

    An explicit chapter number wins when it is a known chapter. Otherwise the
    topic text is matched against the chapter titles, then the keyword rules.
    """
    if chapter is not None:
        try:
            chapter = int(chapter)
        except (TypeError, ValueError):
            chapter = None
        if chapter in CHAPTERS:
            return chapter
    if not topic:
        return None
    text = topic.strip()
    for num, title in CHAPTERS.items():
        if text.lower() == title.lower():
            return num
    for pattern, ch in _COMPILED_RULES:
        if pattern.search(text):
            return ch
    return None


def all_prerequisites(chapter: int) -> List[int]:
    """Every chapter that must come before `chapter` (transitive closure), sorted."""
    seen: set = set()
    stack = list(PREREQUISITES.get(chapter, []))
    while stack:
        ch = stack.pop()
        if ch not in seen:
            seen.add(ch)
            stack.extend(PREREQUISITES.get(ch, []))
    return sorted(seen)


def topological_order() -> List[int]:
    """Chapters ordered so that every prerequisite comes first. Raises on a cycle."""
    order: List[int] = []
    state: Dict[int, int] = {}  # 1 = visiting, 2 = done

    def visit(ch: int) -> None:
        if state.get(ch) == 2:
            return
        if state.get(ch) == 1:
            raise ValueError(f"Prerequisite cycle through chapter {ch}")
        state[ch] = 1
        for pre in PREREQUISITES[ch]:
            visit(pre)
        state[ch] = 2
        order.append(ch)

    for ch in sorted(CHAPTERS):
        visit(ch)
    return order

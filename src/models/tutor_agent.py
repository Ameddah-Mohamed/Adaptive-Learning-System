"""
AI Course Tutor Agent: retrieval-grounded answers with citations, LaTeX and code,
streaming, multi-turn awareness and polite abstention for off-syllabus questions.

    agent = NLPTutorAgent()
    out = agent.answer_question("Why do we divide by sqrt(d_k) in attention?")
    out["answer"], out["citations"]

    for event in agent.stream_answer(question, history):      # for SSE
        ...  # {"type": "citations"} → {"type": "token"}* → {"type": "done"}

Exam questions: if the question matches an exam question stored in the index (category
"exam_questions", questions only, never the answers) and asks to solve it, the tutor switches to
*guided mode*: it explains the method and lets the student do the exercise instead of solving it.

Quick test from the terminal (needs Ollama running and the index built):
    python -m src.models.tutor_agent "What is Laplace smoothing?"

Environment: TUTOR_LLM (model), TUTOR_NUM_CTX (context window, default 8192),
TUTOR_MAX_TOKENS (answer length cap, default 1500), TUTOR_EXAM_MATCH (default 0.78: close to an
exam question + "solve" wording) and TUTOR_EXAM_MATCH_STRONG (default 0.84: near-copy of an exam
question, guided even without "solve" wording). Measured on the real index: the pasted BPE exam
question scored 0.86, concept questions ("How does BPE build its vocabulary?", "What is Laplace
smoothing?") scored 0.68-0.73.
"""

from __future__ import annotations

import logging
import os
import re
import sys
from dataclasses import dataclass, field
from typing import Any, Dict, Iterator, List, Optional

from src.models.prompts import (TUTOR_ABSTAIN_MESSAGE, TUTOR_GUIDED_NOTE, TUTOR_SYSTEM_PROMPT,
                                TUTOR_USER_PROMPT)
from src.rag.retriever import LECTURE_COLLECTION, CourseRetriever

logger = logging.getLogger(__name__)

# Words that refer back to the previous exchange ("why is IT scaled?", "give an EXAMPLE").
# A question is only treated as a follow-up if it contains one of these or is very short
# ("and why?"): a self-contained new question such as "what is the best pizza recipe" must be
# searched on its own, otherwise the previous topic leaks into retrieval and the gate passes.
FOLLOW_UP_RE = re.compile(r"\b(it|its|this|that|these|those|they|them|their|he|she|above|previous|"
                          r"same|example|examples|more|again|instead|elaborate|clarify)\b", re.I)
FOLLOW_UP_MAX_WORDS = 3
THINK_RE = re.compile(r"<think>.*?</think>", re.S)
# "Source [3]" / "Sources [2] and [4]" → "[3]" / "[2] and [4]";  "[Source 3]" → "[3]"
SOURCE_REF_RE = re.compile(r"(?<![\w-])[Ss]ources?\s*\[(\d{1,2})\]")
SOURCE_BRACKET_RE = re.compile(r"\[[Ss]ources?\s*(\d{1,2})\]")
# "solve it for me" wording: together with a close match to an exam question → guided mode
SOLVE_INTENT_RE = re.compile(
    r"\b(give me|compute|calculate|solve|find|derive|fill in|complete|apply|perform|"
    r"what (is|are) the (answer|result|value|values|output)|top \d+|first \d+|step by step|"
    r"answer (to|for)|solution)\b", re.I)


def clean_answer(text: str) -> str:
    """Remove hidden reasoning and normalise source references to the [n] format."""
    text = THINK_RE.sub("", text)
    text = SOURCE_BRACKET_RE.sub(lambda m: f"[{m.group(1)}]", text)
    text = SOURCE_REF_RE.sub(lambda m: f"[{m.group(1)}]", text)
    return text.strip()


@dataclass
class TutorContext:
    question: str
    retrieval_query: str
    results: List[Dict[str, Any]] = field(default_factory=list)
    context: str = ""
    citations: List[Dict[str, Any]] = field(default_factory=list)
    abstained: bool = False
    messages: List[Dict[str, str]] = field(default_factory=list)
    max_similarity: float = 0.0
    guided: bool = False                       # question matched a graded exam exercise
    exam_match: Optional[Dict[str, Any]] = None  # {"citation", "similarity"} of that exam question


class NLPTutorAgent:
    def __init__(
        self,
        model_name: Optional[str] = None,
        top_k_retrieval: int = 4,
        reference_k: int = 2,
        retriever: Optional[CourseRetriever] = None,
        llm_client: Any = None,
        temperature: float = 0.2,
        ollama_host: Optional[str] = None,
        exam_match_threshold: Optional[float] = None,
        exam_strong_threshold: Optional[float] = None,
    ):
        self.model_name = model_name or os.environ.get("TUTOR_LLM", "qwen3.5:latest")
        self.top_k = top_k_retrieval
        self.reference_k = reference_k
        self.temperature = temperature
        self.retriever = retriever or CourseRetriever()
        self._llm = llm_client
        self._host = ollama_host or os.environ.get("OLLAMA_HOST")
        # Ollama's default context window is too small for ~7k characters of course material
        # plus a long answer (answers were cut off mid-sentence).
        self.num_ctx = int(os.environ.get("TUTOR_NUM_CTX", "8192"))
        self.max_tokens = int(os.environ.get("TUTOR_MAX_TOKENS", "1500"))
        self.exam_match_threshold = (exam_match_threshold if exam_match_threshold is not None
                                     else float(os.environ.get("TUTOR_EXAM_MATCH", "0.78")))
        self.exam_strong_threshold = (exam_strong_threshold if exam_strong_threshold is not None
                                      else float(os.environ.get("TUTOR_EXAM_MATCH_STRONG", "0.84")))

    # ------------------------------------------------------------- LLM client
    @property
    def llm(self):
        if self._llm is None:
            import ollama
            self._llm = ollama.Client(host=self._host) if self._host else ollama.Client()
        return self._llm

    def _chat(self, messages: List[Dict[str, str]], stream: bool, model: Optional[str] = None):
        kwargs = dict(model=model or self.model_name, messages=messages, stream=stream,
                      options={"temperature": self.temperature, "top_p": 0.9,
                               "num_ctx": self.num_ctx, "num_predict": self.max_tokens})
        try:
            return self.llm.chat(think=False, **kwargs)       # no hidden reasoning for "thinking" models
        except TypeError:                                    # older ollama-python without `think`
            return self.llm.chat(**kwargs)
        except Exception as e:
            if "think" in str(e).lower():                    # model does not support the flag
                return self.llm.chat(**kwargs)
            raise

    # -------------------------------------------------------------- retrieval
    @staticmethod
    def build_retrieval_query(question: str, history: Optional[List[Dict[str, str]]] = None) -> str:
        """Follow-ups like 'and why is it scaled?' are retrieved together with the previous
        student question, so the retriever knows what 'it' refers to."""
        if not history:
            return question
        prev = next((m["content"] for m in reversed(history) if m.get("role") == "user"), "")
        if prev and (len(question.split()) <= FOLLOW_UP_MAX_WORDS or FOLLOW_UP_RE.search(question)):
            return f"{prev}\n{question}"
        return question

    @staticmethod
    def _citation_item(r: Dict[str, Any], index: int) -> Dict[str, Any]:
        body = r["text"].split("\n\n", 1)[1] if r["text"].startswith("[") and "\n\n" in r["text"] else r["text"]
        return {
            "index": index,                      # the [n] the answer uses to cite this chunk
            "citation": r["citation"],
            "document": r["document"],
            "slide_num": r["slide_num"],
            "relevance_score": r["similarity_score"],
            "excerpt": body[:300],
            "source_type": r["source_type"],
            "page": r.get("page"),
            "collection": r["collection"],
        }

    def match_exam_question(self, question: str) -> Optional[Dict[str, Any]]:
        """Closest exam question in the index (questions only, the answers live in
        instructor_eval_kb and are never searched here) → {"citation", "similarity", "guided"}.

        Guided mode when the question is close to an exam question AND asks to solve it, or is
        very close to it (pasted exercise text) even without "solve" wording."""
        try:
            hits = self.retriever.retrieve(question, LECTURE_COLLECTION, top_k=1,
                                           category="exam_questions", min_similarity=0.0)
        except Exception as e:                  # never let this check break the tutor
            logger.warning("Exam-question check failed: %s", e)
            return None
        if not hits:
            return None
        sim = hits[0]["similarity_score"]
        thr = self.exam_match_threshold
        guided = (sim >= thr and bool(SOLVE_INTENT_RE.search(question))) or sim >= self.exam_strong_threshold
        return {"citation": hits[0]["citation"], "similarity": sim, "guided": guided}

    def prepare(self, question: str, history: Optional[List[Dict[str, str]]] = None,
                chapter: Optional[int] = None, top_k: Optional[int] = None) -> TutorContext:
        """Retrieve, decide whether to abstain, and build the chat messages."""
        rq = self.build_retrieval_query(question, history)
        h = self.retriever.retrieve_hierarchical(rq, lecture_top_k=top_k or self.top_k,
                                                 reference_top_k=self.reference_k, chapter=chapter)
        if not h["all"] and chapter is not None:              # chapter filter too strict: retry without it
            h = self.retriever.retrieve_hierarchical(rq, lecture_top_k=top_k or self.top_k,
                                                     reference_top_k=self.reference_k)
        ctx = TutorContext(question=question, retrieval_query=rq, results=h["all"],
                           max_similarity=h["max_similarity"])
        if not h["all"]:
            ctx.abstained = True
            return ctx
        match = self.match_exam_question(question)
        if match:
            ctx.exam_match = {"citation": match["citation"], "similarity": match["similarity"]}
            ctx.guided = match["guided"]
        ctx.context, n_used = self.retriever.build_context(h["all"])
        ctx.results = h["all"][:n_used]          # only what the LLM actually sees can be cited
        ctx.citations = [self._citation_item(r, i) for i, r in enumerate(ctx.results, 1)]
        messages = [{"role": "system", "content": TUTOR_SYSTEM_PROMPT}]
        for m in (history or [])[-6:]:
            if m.get("role") in ("user", "assistant") and m.get("content"):
                messages.append({"role": m["role"], "content": m["content"]})
        user_prompt = TUTOR_USER_PROMPT.format(context=ctx.context, question=question)
        if ctx.guided:
            user_prompt += TUTOR_GUIDED_NOTE
        messages.append({"role": "user", "content": user_prompt})
        ctx.messages = messages
        return ctx

    # ---------------------------------------------------------------- answers
    def answer_question(self, question: str, history: Optional[List[Dict[str, str]]] = None,
                        chapter: Optional[int] = None, model: Optional[str] = None,
                        top_k: Optional[int] = None) -> Dict[str, Any]:
        ctx = self.prepare(question, history, chapter, top_k=top_k)
        if ctx.abstained:
            return {"answer": TUTOR_ABSTAIN_MESSAGE, "citations": [], "abstained": True, "guided": False,
                    "retrieval_query": ctx.retrieval_query, "max_similarity": ctx.max_similarity}
        res = self._chat(ctx.messages, stream=False, model=model)
        content = res["message"]["content"] if isinstance(res, dict) or hasattr(res, "__getitem__") else res.message.content
        return {"answer": clean_answer(content), "citations": ctx.citations, "abstained": False,
                "guided": ctx.guided, "exam_match": ctx.exam_match,
                "retrieval_query": ctx.retrieval_query, "max_similarity": ctx.max_similarity}

    def ask(self, question: str, chapter_filter: Optional[int] = None, **kw: Any) -> Dict[str, Any]:
        """Compatibility helper for the legacy Streamlit app (citations as plain strings)."""
        out = self.answer_question(question, chapter=chapter_filter, **kw)
        return dict(out, citations=[c["citation"] for c in out["citations"]])

    def stream_answer(self, question: str, history: Optional[List[Dict[str, str]]] = None,
                      chapter: Optional[int] = None, model: Optional[str] = None,
                      ctx: Optional[TutorContext] = None) -> Iterator[Dict[str, Any]]:
        ctx = ctx or self.prepare(question, history, chapter)
        yield {"type": "citations", "citations": ctx.citations, "abstained": ctx.abstained,
               "guided": ctx.guided}
        if ctx.abstained:
            yield {"type": "token", "token": TUTOR_ABSTAIN_MESSAGE}
            yield {"type": "done"}
            return
        in_think = False
        for part in self._chat(ctx.messages, stream=True, model=model):
            msg = part["message"] if isinstance(part, dict) or hasattr(part, "__getitem__") else part.message
            token = (msg.get("content") if isinstance(msg, dict) else getattr(msg, "content", "")) or ""
            if "<think>" in token:
                in_think = True
            if in_think:
                if "</think>" in token:
                    in_think = False
                    token = token.split("</think>", 1)[1]
                else:
                    continue
            if token:
                yield {"type": "token", "token": token}
        yield {"type": "done"}


def _cli() -> None:
    question = " ".join(sys.argv[1:]) or "What is Laplace smoothing and why do we need it?"
    agent = NLPTutorAgent()
    print(f"Q: {question}\n")
    ctx = agent.prepare(question)
    if ctx.exam_match:
        mode = "GUIDED MODE" if ctx.guided else "normal mode"
        print(f"(closest exam question: {ctx.exam_match['citation']}, "
              f"similarity {ctx.exam_match['similarity']:.2f} -> {mode})\n")
    for ev in agent.stream_answer(question, ctx=ctx):
        if ev["type"] == "token":
            print(ev["token"], end="", flush=True)
    if ctx.citations:
        print("\n\nReferences:")
        for c in ctx.citations:
            print(f"  [{c['index']}] {c['citation']}   (similarity {c['relevance_score']:.2f})")
    print()


if __name__ == "__main__":
    _cli()

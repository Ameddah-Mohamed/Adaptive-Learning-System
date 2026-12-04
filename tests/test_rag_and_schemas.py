"""
Unit tests for the evaluator and quiz-generator Pydantic schemas.
"""

import pytest

from src.evaluator import grader as _grader
from src.models import quiz_generator as _quiz

# These two modules are still starter skeletons (Teammate 3: grader, Teammate 4: quiz generator).
# Their tests are skipped until the functions they check exist, instead of breaking the
# collection of the whole test suite. Nothing to change here once they are implemented.
GRADER_READY = hasattr(_grader, "EvaluationSchema") and hasattr(
    _grader.SubmissionEvaluator, "_parse_and_validate_output")
QUIZ_READY = hasattr(_quiz, "QuizExerciseSchema") and hasattr(_quiz.QuizGenerator, "_validate_exercise")
SubmissionEvaluator = _grader.SubmissionEvaluator
QuizGenerator = _quiz.QuizGenerator

# RAG tests (segregated collections, similarity gate, abstention, LaTeX, citations) moved to:
#   tests/test_rag_pipeline.py  – offline, always runs (tiny corpus + HashingEmbedder)
#   tests/test_rag_live.py      – against the real index, runs once it is built


@pytest.mark.skipif(not GRADER_READY, reason="src/evaluator/grader.py is still a starter skeleton (Teammate 3)")
def test_evaluator_pydantic_validation_and_arithmetic_consistency():
    evaluator = SubmissionEvaluator()

    # Simulate inconsistent LLM output where criteria sum to 1.5 but earned_score says 1.0
    inconsistent_llm_json = """
    {
        "earned_score": 1.0,
        "total_score": 2.0,
        "criteria_breakdown": [
            {
                "criterion": "Identifies zero-frequency problem",
                "points_awarded": 1.0,
                "max_points": 1.0,
                "status": "passed",
                "comment": "Accurately identified zero joint probability."
            },
            {
                "criterion": "Laplace formula with |V|",
                "points_awarded": 0.5,
                "max_points": 1.0,
                "status": "partial",
                "comment": "Missing |V| in denominator."
            }
        ],
        "strengths": ["Clear explanation"],
        "weaknesses": ["Formula incomplete"],
        "actionable_feedback": "Ensure you include +|V| in the denominator."
    }
    """

    validated = evaluator._parse_and_validate_output(inconsistent_llm_json)
    # The parser must enforce arithmetic consistency: 1.0 + 0.5 = 1.5!
    assert validated["earned_score"] == 1.5
    assert validated["total_score"] == 2.0
    assert len(validated["criteria_breakdown"]) == 2
    assert validated["criteria_breakdown"][0]["status"] == "passed"
    assert validated["criteria_breakdown"][1]["status"] == "partial"


@pytest.mark.skipif(not QUIZ_READY, reason="src/models/quiz_generator.py is still a starter skeleton (Teammate 4)")
def test_quiz_generator_pydantic_validation():
    generator = QuizGenerator()

    # Test malformed / incomplete raw output handling
    raw_snippet = """```json
    {
        "question": "What is the purpose of positional encoding in the Transformer?",
        "options": {
            "A": "To inject token order information into permutation-invariant self-attention",
            "B": "To reduce matrix multiplication dimension",
            "C": "To compute softmax probabilities",
            "D": "To normalize hidden representations"
        },
        "solution": "A",
        "total_points": 1.0,
        "explanation": "Self-attention contains no recurrent or convolutional recurrence, so position encodings are added."
    }
    ```"""

    validated = generator._validate_exercise(raw_snippet, "Transformers", "intermediate")
    assert validated["topic"] == "Transformers"
    assert validated["difficulty"] == "intermediate"
    assert validated["solution"] == "A"
    assert "A" in validated["options"]
    assert validated["total_points"] == 1.0

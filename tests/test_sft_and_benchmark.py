"""
Unit and Integration Tests for Phase 4: SFT Dataset Standardization and Benchmark Suite.
"""

import json
import shutil
import pytest
from pathlib import Path
from src.data_processing.validate_sft_dataset import (
    check_latex_balance,
    check_code_syntax,
    compile_and_validate_all_datasets
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SFT_DIR = PROJECT_ROOT / "data" / "sft"


def test_latex_delimiter_checker():
    # Balanced examples
    assert check_latex_balance("Formula: $x + y = z$")[0] is True
    assert check_latex_balance("Display: $$Attention(Q,K,V) = \\text{softmax}(QK^T/\\sqrt{d_k})V$$")[0] is True
    assert check_latex_balance("Text without math")[0] is True

    # Unbalanced examples
    assert check_latex_balance("Broken formula: $x + y = z")[0] is False
    assert check_latex_balance("Missing closing: $$x^2 + y^2")[0] is False


def test_code_syntax_checker():
    good_code = "import torch\nx = torch.randn(2, 4)\ny = x.transpose(-2, -1)"
    bad_code = "def broken_func(:\n    return None"
    assert check_code_syntax(good_code)[0] is True
    assert check_code_syntax(bad_code)[0] is False


def _compile_in(tmp_path):
    """Compile from a copy of the four source files, so the test never rewrites data/sft."""
    for name in ("math_derivations", "code_debugging", "exercise_bank", "grading_rubrics"):
        shutil.copy(SFT_DIR / f"{name}.jsonl", tmp_path / f"{name}.jsonl")
    return compile_and_validate_all_datasets(tmp_path)


def test_sft_compilation_and_splits(tmp_path):
    report = _compile_in(tmp_path)
    assert len(report["errors"]) == 0
    assert report["train_count"] + report["val_count"] == report["valid_count"]
    assert report["train_val_group_overlap"] == 0
    for cat, counts in report["split_by_category"].items():
        assert counts["val"] >= 1, f"{cat} has no validation examples"
        assert counts["train"] > counts["val"], f"{cat} split is inverted: {counts}"
    for name in ("nlp_sft_train", "nlp_sft_val", "nlp_sft_all_chat", "nlp_sft_all_alpaca"):
        assert (tmp_path / f"{name}.jsonl").exists()


def test_committed_splits_match_the_builder(tmp_path):
    """data/sft/nlp_sft_{train,val}.jsonl must be what the builder produces (rerun it after editing sources)."""
    _compile_in(tmp_path)
    for name in ("nlp_sft_train", "nlp_sft_val"):
        assert (tmp_path / f"{name}.jsonl").read_text(encoding="utf-8") == (SFT_DIR / f"{name}.jsonl").read_text(encoding="utf-8"), (
            f"{name}.jsonl is stale: run python -m src.data_processing.validate_sft_dataset")


def test_chat_format_structure():
    train_file = SFT_DIR / "nlp_sft_train.jsonl"
    with open(train_file, "r", encoding="utf-8") as f:
        lines = f.readlines()

    assert len(lines) > 0
    for line in lines:
        data = json.loads(line)
        assert "id" in data
        assert "category" in data
        assert "messages" in data
        assert isinstance(data["messages"], list)
        assert len(data["messages"]) == 3
        roles = [m["role"] for m in data["messages"]]
        assert roles == ["system", "user", "assistant"]
        assert len(data["messages"][1]["content"]) > 0
        assert len(data["messages"][2]["content"]) > 0


def test_authentic_exam_exercise_consistency():
    ex_file = SFT_DIR / "exercise_bank.jsonl"
    found_laplace = False
    found_ppl = False
    with open(ex_file, "r", encoding="utf-8") as f:
        for line in f:
            data = json.loads(line)
            if data.get("id") == "EX-QUIZ1-Q09":
                found_laplace = True
                assert data["correct_answer"] == "B"
                assert "Laplace smoothing" in data["question"]
            elif data.get("id") == "EX-QUIZ1-Q08":
                found_ppl = True
                assert data["correct_answer"] == "C"
                assert "perplexity" in data["question"]

    assert found_laplace is True, "EX-QUIZ1-Q09 not found in exercise_bank.jsonl"
    assert found_ppl is True, "EX-QUIZ1-Q08 not found in exercise_bank.jsonl"

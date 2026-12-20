"""Tests for scoring persistence and progress reporting."""
from __future__ import annotations

import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app import data, scoring
from app.main import app
from app.models import CategoryScore, ScoreResponse

client = TestClient(app)


def use_results_file(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    records: list[dict[str, object]],
) -> Path:
    """Point result storage at an isolated temporary file."""
    results_path = tmp_path / "results.json"
    results_path.write_text(json.dumps(records), encoding="utf-8")
    monkeypatch.setattr(data, "DATA_DIR", tmp_path)
    return results_path


def test_score_saves_result_and_returns_scorecard(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    results_path = use_results_file(tmp_path, monkeypatch, [])
    scorecard = ScoreResponse(
        total=16,
        max=20,
        categories=[
            CategoryScore(name=name, score=4, feedback="Good")
            for name in (
                "Clarifying questions",
                "Decomposition",
                "Risk identification",
                "Communication",
            )
        ],
        summary="Strong answer",
    )
    scored_answers: list[str] = []

    def fake_score_answer(answer: str) -> ScoreResponse:
        scored_answers.append(answer)
        return scorecard

    monkeypatch.setattr(scoring, "score_answer", fake_score_answer)

    response = client.post(
        "/score",
        json={
            "round": "decomposition",
            "question_id": "dec-01",
            "answer": "A structured answer.",
        },
    )

    assert response.status_code == 200
    assert response.json() == scorecard.model_dump()
    assert scored_answers == ["A structured answer."]
    assert json.loads(results_path.read_text(encoding="utf-8")) == [
        {
            "round": "decomposition",
            "question_id": "dec-01",
            **scorecard.model_dump(),
        }
    ]


def test_progress_empty_history(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    use_results_file(tmp_path, monkeypatch, [])

    response = client.get("/progress")

    assert response.status_code == 200
    assert response.json() == {
        "rounds_practised": 0,
        "average_total_score": 0.0,
    }


def test_progress_counts_attempts_and_averages_scores(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    use_results_file(
        tmp_path,
        monkeypatch,
        [
            {"round": "decomposition", "total": 12},
            {"round": "decomposition", "total": 18},
            {"round": "behavioral", "total": 15},
        ],
    )

    response = client.get("/progress")

    assert response.status_code == 200
    assert response.json() == {
        "rounds_practised": 3,
        "average_total_score": 15.0,
    }

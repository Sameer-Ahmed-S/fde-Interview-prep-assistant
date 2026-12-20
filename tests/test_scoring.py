"""Unit tests for score calculation."""
from __future__ import annotations

import pytest

from app.models import CategoryScore
from app.scoring import RUBRIC_CATEGORIES, compute_total, format_scorecard


def test_compute_total_sums_all_categories() -> None:
    categories = [
        CategoryScore(name=name, score=3, feedback="Good")
        for name in RUBRIC_CATEGORIES
    ]

    assert compute_total(categories) == 12


@pytest.mark.parametrize(
    ("scores", "expected_summary"),
    [
        ([0, 0, 0, 0], "Needs significant work"),
        ([1, 1, 1, 1], "Needs significant work"),
        ([2, 1, 1, 1], "Needs work"),
        ([3, 2, 2, 2], "Needs work"),
        ([3, 3, 2, 2], "Solid, with gaps"),
        ([4, 4, 4, 3], "Solid, with gaps"),
        ([4, 4, 4, 4], "Strong answer"),
        ([5, 5, 5, 4], "Strong answer"),
        ([5, 5, 5, 5], "Strong answer - full marks"),
    ],
)
def test_format_scorecard_preserves_summary_bands(
    scores: list[int], expected_summary: str
) -> None:
    categories = [
        CategoryScore(name=name, score=score, feedback="Good")
        for name, score in zip(RUBRIC_CATEGORIES, scores, strict=True)
    ]

    assert format_scorecard(categories).summary == expected_summary

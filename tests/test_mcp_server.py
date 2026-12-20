"""Tests for the interview guides MCP server."""
from __future__ import annotations

import runpy
from pathlib import Path
from typing import Callable

import pytest

SERVER_PATH = Path(__file__).resolve().parents[1] / "mcp" / "server.py"
RESOURCE_DIR = Path(__file__).resolve().parents[1] / "resources"


def load_server() -> dict[str, object]:
    return runpy.run_path(str(SERVER_PATH))


def test_list_guides_returns_resource_names() -> None:
    server = load_server()
    list_guides = server["list_guides"]
    assert isinstance(list_guides, Callable)

    expected = sorted(path.stem for path in RESOURCE_DIR.glob("*.md"))
    assert list_guides() == expected


def test_get_guide_returns_full_markdown() -> None:
    server = load_server()
    get_guide = server["get_guide"]
    assert isinstance(get_guide, Callable)

    expected = (RESOURCE_DIR / "system-design-guide.md").read_text(encoding="utf-8")
    assert get_guide("system-design-guide") == expected
    assert get_guide("system-design-guide.md") == expected


def test_get_guide_rejects_unknown_name() -> None:
    server = load_server()
    get_guide = server["get_guide"]
    assert isinstance(get_guide, Callable)

    with pytest.raises(
        ValueError,
        match="Guide 'unknown-guide' does not exist.*Available guides:",
    ):
        get_guide("unknown-guide")

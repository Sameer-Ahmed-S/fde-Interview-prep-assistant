"""MCP server exposing the interview guides in resources."""
from __future__ import annotations

from pathlib import Path

from fastmcp import FastMCP

RESOURCES_DIR = Path(__file__).resolve().parents[1] / "resources"

mcp = FastMCP("interview-guides")


def _guide_files() -> dict[str, Path]:
    """Return discovered guide names mapped to their Markdown files."""
    return {
        path.stem: path
        for path in sorted(RESOURCES_DIR.glob("*.md"))
        if path.is_file()
    }


@mcp.tool
def list_guides() -> list[str]:
    """List the available interview guide names."""
    return list(_guide_files())


@mcp.tool
def get_guide(name: str) -> str:
    """Return the full Markdown for an interview guide."""
    guide_name = name.removesuffix(".md")
    guide_files = _guide_files()
    try:
        path = guide_files[guide_name]
    except KeyError as exc:
        available = ", ".join(guide_files) or "none"
        raise ValueError(
            f"Guide '{name}' does not exist. Available guides: {available}."
        ) from exc
    return path.read_text(encoding="utf-8")


if __name__ == "__main__":
    mcp.run()

"""Run lint and type checks before agent edit tools."""
from __future__ import annotations

import json
import subprocess
import sys

CHECKS = (
    ("ruff", "check", "app", "tests"),
    ("mypy", "app"),
)

EDIT_TOOLS = {
    "Edit",
    "Write",
    "MultiEdit",
    "apply_patch",
    "create",
    "edit",
    "str_replace_editor",
}


def run_check(command: tuple[str, ...]) -> int:
    """Run one check and report its failed output to stderr."""
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False,
        )
    except FileNotFoundError:
        print(
            f"Unable to run {' '.join(command)}: command not found.",
            file=sys.stderr,
        )
        return 127

    if result.returncode == 0:
        return 0

    print(
        f"{' '.join(command)} failed with exit code {result.returncode}.",
        file=sys.stderr,
    )
    if result.stdout:
        print(result.stdout.rstrip(), file=sys.stderr)
    if result.stderr:
        print(result.stderr.rstrip(), file=sys.stderr)
    return result.returncode


def main() -> int:
    """Allow an edit only when all configured checks pass."""
    input_json = sys.stdin.read()
    if input_json:
        tool_call = json.loads(input_json)
        tool_name = tool_call.get("tool_name") or tool_call.get("toolName", "")
        if tool_name not in EDIT_TOOLS:
            json.dump({}, sys.stdout)
            print()
            return 0

    exit_codes = [run_check(command) for command in CHECKS]
    if not any(exit_codes):
        if input_json:
            json.dump({}, sys.stdout)
            print()
        return 0

    if input_json and "toolArgs" in json.loads(input_json):
        json.dump(
            {
                "permissionDecision": "deny",
                "permissionDecisionReason": (
                    "Project validation failed. Fix Ruff and mypy errors before editing."
                ),
            },
            sys.stdout,
        )
        print()
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())

"""Block agent read calls that target environment files."""
from __future__ import annotations

import json
import sys


READ_TOOLS = {"Read", "view"}


def contains_blocked_env_path(value: object) -> bool:
    """Return whether a nested tool argument contains a blocked .env path."""
    if isinstance(value, str):
        normalized = value.casefold()
        return ".env" in normalized and ".env.example" not in normalized
    if isinstance(value, dict):
        return any(contains_blocked_env_path(item) for item in value.values())
    if isinstance(value, list):
        return any(contains_blocked_env_path(item) for item in value)
    return False


def main() -> int:
    tool_call = json.load(sys.stdin)
    is_copilot_payload = "toolArgs" in tool_call
    tool_name = tool_call.get("tool_name") or tool_call.get("toolName", "")
    tool_input = tool_call.get("tool_input") or tool_call.get("toolArgs", {})

    if tool_name in READ_TOOLS and contains_blocked_env_path(tool_input):
        reason = "Blocked reading .env: .env files may contain secrets."
        if is_copilot_payload:
            json.dump(
                {
                    "permissionDecision": "deny",
                    "permissionDecisionReason": reason,
                },
                sys.stdout,
            )
            print()
            return 0

        print(reason, file=sys.stderr)
        return 2

    if is_copilot_payload:
        json.dump({}, sys.stdout)
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

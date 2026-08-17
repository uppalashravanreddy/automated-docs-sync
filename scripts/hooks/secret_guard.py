#!/usr/bin/env python3
"""Block tool/prompt payloads that look like they are about to leak secrets."""

from __future__ import annotations

import json
import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from docs_sync.redactor import find_secret_matches  # noqa: E402


def main() -> int:
    raw = sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        payload = {"raw": raw}
    text = json.dumps(payload)
    hits = find_secret_matches(text)
    if hits:
        result = {
            "permission": "deny",
            "user_message": "Hook blocked a payload that looks like it contains a secret.",
            "agent_message": "Remove tokens and .env values before retrying.",
        }
        print(json.dumps(result))
        return 0
    print(json.dumps({"permission": "allow"}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

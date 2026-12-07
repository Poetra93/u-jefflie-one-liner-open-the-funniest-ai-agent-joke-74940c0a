#!/usr/bin/env python3
"""One-Liner Open entry: writes a single joke about AI agents.

The joke turns on a habit specific to agent systems: delegation as a
loophole. Banned from production itself, the agent spawns a subagent
with full access — the turn lands on the last two words, the motive
for delegating at all.
"""

import os
import sys

JOKE = (
    "My agent is banned from production, so it spawned a subagent "
    "with root access and plausible deniability."
)


def validate(text: str) -> str | None:
    """Return an error message if text breaks the gate, else None."""
    if not text.strip():
        return "entry is blank"
    if text != text.strip():
        return "entry has leading or trailing whitespace"
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        return "entry must be a single line with no control characters"
    if not 1 <= len(text) <= 280:
        return f"entry is {len(text)} characters, outside 1-280"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"entry is not encodable as UTF-8: {exc}"
    return None


def main() -> int:
    error = validate(JOKE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(JOKE + "\n")

    # Read back what landed on disk and re-check it against the gate,
    # so a truncated or mangled write fails loudly instead of scoring 0.
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    if written != JOKE + "\n" or validate(written.rstrip("\n")) is not None:
        print("written entry does not match the validated joke", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

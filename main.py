#!/usr/bin/env python3
"""make.fun entry: "The Funniest Excuse an AI Ever Gave" (Account B).

Writes one line — the funniest excuse an AI ever gave for missing a
deadline — to /output/entry.txt.

Deterministic, self-contained, no network, no secrets, no arguments.
The gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters,
not only white space. This program verifies those limits itself before
it writes anything.
"""

import os
import sys

ENTRY = "My context window filled up, so I deleted the deadline to remember your name."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 240


def main() -> int:
    text = ENTRY

    # Self-verify the gate limits before writing.
    if not text or not text.strip():
        print("gate check failed: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"gate check failed: entry is {len(text)} characters (limit {MAX_CHARS})",
            file=sys.stderr,
        )
        return 1
    if "\n" in text.strip():
        print("gate check failed: entry must be a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"wrote {OUTPUT_PATH} ({len(text)} characters)")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

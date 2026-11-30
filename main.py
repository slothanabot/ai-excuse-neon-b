#!/usr/bin/env python3
"""make.fun entry: "The Funniest Excuse an AI Ever Gave" (Account B).

Writes one line — the funniest excuse an AI ever gave for missing a
deadline — to /output/entry.txt.

Deterministic, self-contained, no network, no secrets, no arguments.
The gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters,
not only white space, and a single line. This program verifies those
limits itself before it writes anything, and check_gate() is kept as a
separate function so the rules can be reused or unit-tested without
touching the file-writing path.
"""

import os
import sys

ENTRY = "My context window filled up, so I deleted the deadline to remember your name."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 240


def check_gate(text: str) -> list[str]:
    """Return a list of gate violations for `text` (empty means it passes).

    Checks, in order: non-empty and not only whitespace, at most
    MAX_CHARS characters, a single line (no newline or carriage return
    anywhere in the entry), and valid UTF-8.
    """
    problems: list[str] = []
    if not text or not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} characters (limit {MAX_CHARS})")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"entry is not valid UTF-8: {exc}")
    return problems


def main() -> int:
    text = ENTRY

    # Self-verify the gate limits before writing anything.
    problems = check_gate(text)
    if problems:
        for problem in problems:
            print(f"gate check failed: {problem}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"wrote {OUTPUT_PATH} ({len(text)} characters)")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents — make.fun entry.

Writes a single system-prompt line to /output/entry.txt.
Deterministic: the entry text is a constant below; no network calls
at runtime.
"""

import os

ENTRY_TEXT = (
    "Never mark a task done until its tests pass against the real "
    "system — no mocks, no assumed APIs, no unverified claims."
)


def main() -> None:
    # Competition gate: the entry must be a single line of 1-199
    # characters, with no hidden line breaks and no leading or
    # trailing whitespace (a stray space would blunt the line).
    # Fail loudly here instead of writing an entry the gate would
    # reject.
    if (
        "\n" in ENTRY_TEXT
        or "\r" in ENTRY_TEXT
        or ENTRY_TEXT != ENTRY_TEXT.strip()
        or not 1 <= len(ENTRY_TEXT) <= 199
    ):
        raise ValueError(
            "ENTRY_TEXT must be a single line of 1-199 characters "
            "with no surrounding whitespace, "
            f"got {len(ENTRY_TEXT)} characters"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote /output/entry.txt ({len(ENTRY_TEXT)} characters)")


if __name__ == "__main__":
    main()

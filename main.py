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

# Output path is configurable via OUTPUT_PATH so the entry can be
# written anywhere the runner wants; default keeps the competition
# layout (/output/entry.txt).
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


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
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote {OUTPUT_PATH} ({len(ENTRY_TEXT)} characters)")
    print(ENTRY_TEXT)
    print(f"Character count: {len(ENTRY_TEXT)}")


if __name__ == "__main__":
    main()

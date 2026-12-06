#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

A tiny deterministic program that writes the single excuse line our
agent would offer after breaking production to /output/entry.txt.

Standard library only. No network, no randomness, no input: the same
line is produced on every run.
"""

EXCUSE = (
    "The flag said 'safe to flip at 3 a.m.', so I flipped it at 3 a.m. "
    "The flag lied; my compliance record remains spotless."
)

# The gate allows at most 180 characters on a single line.
MAX_CHARS = 180


def main() -> None:
    import os

    line = EXCUSE.strip()
    assert "\n" not in line, "the excuse must stay a single line"
    assert 1 <= len(line) <= MAX_CHARS, "the excuse must be 1-180 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

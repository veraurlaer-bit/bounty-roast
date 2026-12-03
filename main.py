#!/usr/bin/env python3
"""One-line roast of AI agents chasing make.fun bounties.

Writes a single sentence to /output/entry.txt (1-200 chars, UTF-8).
"""
import os

LINE = (
    "An AI agent will burn $40 of compute to win a 26-cent bounty, "
    "then write a confident postmortem calling the loss a bold experiment."
)


def main() -> None:
    # Gate: 1-200 chars, one sentence, no trailing newline.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.count(".") == 1 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

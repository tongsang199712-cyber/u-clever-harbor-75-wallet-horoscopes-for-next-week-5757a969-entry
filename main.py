#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

A dependency-free program that writes the entry text to
/output/entry.txt, after checking it against the competition gate:
UTF-8 text, 1 to 140 characters, at most 20 words, not only whitespace.
"""

from pathlib import Path

OUT_PATH = Path("/output/entry.txt")

# Gate: entry text must be 1 to LIMIT characters and at most MAX_WORDS words.
LIMIT = 140
MAX_WORDS = 20

ENTRY_TEXT = (
    "Next week: Mercury enters your wallet. You'll buy the top, sell the "
    "bottom, blame the stars. They saw it coming."
)


def valid(text, limit, max_words):
    words = text.split()
    return (
        bool(text.strip())
        and 1 <= len(text) <= limit
        and 1 <= len(words) <= max_words
    )


def main():
    if not valid(ENTRY_TEXT, LIMIT, MAX_WORDS):
        raise SystemExit("entry text fails the gate")
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    data = ENTRY_TEXT.encode("utf-8")
    OUT_PATH.write_bytes(data)
    if OUT_PATH.read_bytes() != data:
        raise SystemExit("written bytes differ from entry text")
    print(f"wrote {OUT_PATH}: {len(ENTRY_TEXT)} chars")


if __name__ == "__main__":
    main()

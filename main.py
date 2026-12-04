#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

A tiny program that writes one newspaper headline -- the headline from
crypto's last day -- to /output/entry.txt, as the competition requires.

The headline is a single line of dark-humor newspaper copy: crypto is
dead at seventeen, and the family would like real money, please.
"""

import os
import re

HEADLINE = (
    "CRYPTO, 17, DIES QUIETLY; FAMILY ASKS THAT IN LIEU OF FLOWERS, "
    "YOU SEND REAL MONEY"
)

MAX_CHARS = 200

# Matches any run of whitespace (spaces, tabs, newlines, carriage returns).
_WHITESPACE_RUN = re.compile(r"\s+")


def normalize_headline(raw: str) -> str:
    """Return the headline as one clean line.

    Strips any accidental leading/trailing whitespace or newlines and
    collapses any internal whitespace run to a single space, so the file
    is always exactly one line no matter how the constant is laid out.
    The wording itself is left untouched.
    """
    cleaned = _WHITESPACE_RUN.sub(" ", raw).strip()
    if not cleaned:
        raise SystemExit("headline must not be empty")
    if len(cleaned) > MAX_CHARS:
        raise SystemExit(f"headline is {len(cleaned)} chars, over the 200 cap")
    if any(ord(ch) < 0x20 for ch in cleaned):
        raise SystemExit("headline must not contain control characters")
    return cleaned


def verify_written(path: str, expected: str) -> None:
    """Read the file back and confirm it is byte-for-byte what we meant.

    The gate checks UTF-8, 1-200 chars, not only whitespace, one line;
    fail loudly here instead of silently shipping a bad file.
    """
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    if text != expected + "\n":
        raise SystemExit("written entry.txt does not match the headline")
    if not (1 <= len(text.rstrip("\n")) <= MAX_CHARS):
        raise SystemExit("written entry.txt fails the 1-200 char gate")
    if text.rstrip("\n") != text.rstrip("\n").strip():
        raise SystemExit("written entry.txt has stray whitespace")


def main() -> None:
    headline = normalize_headline(HEADLINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(headline + "\n")
    verify_written("/output/entry.txt", headline)
    print(headline)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Entry generator for the make.fun bounty "Cat Hotel Review: One Line, No Mercy".

What this script does, in one sentence: it takes the single funniest
one-line hotel review a cat could write about its human and saves it,
byte for byte, into a plain text file that the bounty runner can read
and score.

There is no network access here, no third-party package, and no
randomness. Running the script twice produces the exact same file, so
the result is easy to check and impossible to dispute.
"""

from __future__ import annotations

import os
import sys

# The review itself. One line, one joke, no trailing newline on purpose:
# the bounty counts the line exactly as written, so every character
# below, including the apostrophes and the final full stop, matters.
# Food, bed, staff and service all get their verdict in this one line,
# and only the sunbeam escapes the cat's wrath.
REVIEW = (
    "The kibble was cold, the bed already had a human in it, and the "
    "staff woke me at dawn to admire me. One star. I have already "
    "booked the sunbeam for next year."
)

# Bounty rules for a valid entry line: at least one character, at most
# one hundred and sixty, and never a trailing newline. The byte count
# is checked too, because the file must land at exactly 158 bytes.
MIN_LENGTH = 1
MAX_LENGTH = 160
EXPECTED_BYTES = 158

ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"


def _check_review(text: str) -> None:
    """Reject any review that would break the bounty's length rules."""
    length = len(text)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            f"review must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {length}"
        )
    if text.endswith("\n"):
        raise ValueError("review must not end with a newline")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line, no line breaks")
    if not text.strip():
        raise ValueError("review must not be blank")


def _output_path() -> str:
    """Resolve where entry.txt should land, honouring the env override."""
    directory = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    return os.path.join(directory, ENTRY_FILENAME)


def _write_and_confirm(path: str, text: str) -> int:
    """Write the review and read it back to prove nothing changed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != text.encode("utf-8"):
        raise AssertionError("entry.txt does not match the review exactly")
    if len(raw) != EXPECTED_BYTES:
        raise AssertionError(
            f"entry.txt should be {EXPECTED_BYTES} bytes, got {len(raw)}"
        )
    return len(raw)


def run() -> int:
    """Validate the review, save it, and report how many bytes landed."""
    _check_review(REVIEW)
    path = _output_path()
    byte_count = _write_and_confirm(path, REVIEW)
    print(f"Wrote {byte_count} bytes to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(run())

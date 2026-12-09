#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown.

Writes one short out-of-office line to /output/entry.txt: the single
line a person would set as their auto-reply while they are away.

Stdlib only. No network, no input files, no secrets: the line is baked
in as a constant, written by hand at build time.

The line: warm, a little dry, and specific enough to belong to
someone — a person who has genuinely switched off, not a template.

The program self-checks the competition gate before writing: the
text must be 1 to 120 characters, a single line, and exactly one
sentence (one `[.!?]` followed by whitespace or end of line).
"""

import os
import re

LINE = "Out of office until Monday \u2014 I'm recharging somewhere sunny with no Wi-Fi and even less guilt."

OUTPUT_PATH = "/output/entry.txt"

# Sentence terminators: a . ! or ? followed by whitespace or end of line.
# (A naive count of all . ! ? would miscount abbreviations and domains.)
SENTENCE_RE = re.compile(r"[.!?](?:\s|$)")


def validate(line: str) -> None:
    """Enforce the competition gate: 1-120 chars, one line, one sentence."""
    assert line == line.strip(), "entry must not have leading/trailing space"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 120, f"entry is {len(line)} chars, must be 1-120"
    assert line.strip(), "entry must not be only whitespace"
    count = len(SENTENCE_RE.findall(line))
    assert count == 1, f"entry has {count} sentences, must have exactly 1"


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

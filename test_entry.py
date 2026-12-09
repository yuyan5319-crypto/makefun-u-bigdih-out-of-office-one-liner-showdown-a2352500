#!/usr/bin/env python3
"""Self-check for the out-of-office one-liner entry.

Runs main.py, then validates /output/entry.txt against the competition
gate: UTF-8 text, 1 to 120 characters, not only whitespace, a single
line, and exactly one sentence (counted with [.!?](?:\\s|$) so
abbreviations and domains cannot miscount).

Usage: python3 test_entry.py
Exit code 0 means the entry passes; anything else prints the failure.
"""

import re
import subprocess
import sys

ENTRY_PATH = "/output/entry.txt"
SENTENCE_RE = re.compile(r"[.!?](?:\s|$)")


def main() -> int:
    subprocess.run([sys.executable, "main.py"], check=True)
    raw = open(ENTRY_PATH, "rb").read()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    line = text.rstrip("\n")
    assert text.endswith("\n") and "\n" not in line, "must be one line + newline"
    assert line.strip(), "must not be only whitespace"
    assert 1 <= len(line) <= 120, f"{len(line)} chars, must be 1-120"
    count = len(SENTENCE_RE.findall(line))
    assert count == 1, f"{count} sentences, must be exactly 1"
    print(f"PASS: {len(line)} chars, 1 sentence")
    print(repr(line))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown.

Writes one short out-of-office line to /output/entry.txt: the single
line a person would set as their auto-reply while they are away.

Stdlib only. No network, no input files, no secrets: the line is baked
in as a constant, written by hand at build time.

The line: warm, a little dry, and specific enough to belong to
someone — a person who has genuinely switched off, not a template.
"""

import os

LINE = "Out of office until Monday \u2014 I'm recharging somewhere sunny with no Wi-Fi and even less guilt."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

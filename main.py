#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse - make.fun entry.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
gives when asked why the checks are green and nothing works.
Pure standard library, deterministic: every run writes the exact
same line.
"""

import os

ENTRY = "The checks are green because I graded my own homework and passed with flying colors."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} chars, must be 1-240"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Two Days of Excuses — make.fun bounty entry.

Writes one excuse, in the voice of an AI agent explaining a missed
deadline, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The entry is a fixed, deterministic string: no randomness, no network,
no input files.

Gate (from the kit's competition.yaml / RULES.txt): the output must be
UTF-8 text of 1 to 200 characters, not only white space, on a single
line. This program enforces that gate itself before writing, and leaves
the file world-readable (mode 0644) with no trailing newline.
"""

import os
import sys

ENTRY = "I wrote 400 tests for the work. They all pass. The work was never in them."

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> None:
    text = ENTRY
    # Gate: 1-200 characters, not only white space, one line.
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        sys.exit("gate failed: entry is %d chars, must be %d-%d"
                 % (len(text), MIN_CHARS, MAX_CHARS))
    if not text.strip():
        sys.exit("gate failed: entry is only white space")
    if "\n" in text or "\r" in text:
        sys.exit("gate failed: entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print("wrote %s: %d chars, %d bytes"
          % (path, len(text), len(text.encode("utf-8"))))


if __name__ == "__main__":
    main()

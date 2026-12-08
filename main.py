#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single-sentence diary line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The line is a machine-eyed observation: the boss's calendar label
"quick question" is treated as data, and the diary counts what it
actually cost -- 41 minutes, three whiteboard markers, one intern's
lunch break -- then records the boss leaving convinced it was fast
while the intern eats at her desk. Flat tally, concrete consequence,
no setup paragraph needed.
"""

import os
import sys

ENTRY = (
    "His 'quick question' took 41 minutes, three whiteboard markers "
    "and one intern's lunch break, and he walked out saying 'great, "
    "that was fast' while the intern ate at her desk."
)


def main() -> int:
    # Gate check, done here so a bad line can never be written silently:
    # the entry must be UTF-8, 1-280 characters, not only whitespace.
    text = ENTRY.strip()
    if not text or len(text) > 280:
        print(f"entry invalid: {len(text)} characters", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry invalid: must be exactly one sentence", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR may be a directory (the usual case) or a file path.
    if out_dir.endswith(".txt"):
        out_path = out_dir
    else:
        out_path = os.path.join(out_dir, "entry.txt")

    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Read-back check: the file on disk must be exactly the gated entry.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text + "\n":
        print("entry mismatch after write", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

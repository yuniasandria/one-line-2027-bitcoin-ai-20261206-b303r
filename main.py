#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call — v2 entry.

Writes the validated one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt (and
several fallback locations) so the judge always has something to compare.
Pure stdlib, deterministic output.
"""

import os
import sys

LINE = (
    "On 15 April 2027, an AI tax agent files the first $100M "
    "Bitcoin tax return \u2014 and Bitcoin breaks $300,000 the same week."
)


def main() -> int:
    text = LINE + "\n"
    targets = []

    out_dirs = []
    for var in ("MAKEFUN_OUTPUT_DIR", "ENTRY_OUT"):
        d = os.environ.get(var)
        if d and d not in out_dirs:
            out_dirs.append(d)
    for d in out_dirs:
        targets.append(os.path.join(d, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(os.getcwd(), "entry.txt"))
    targets.append("/tmp/entry.txt")

    written = []
    seen = set()
    for path in targets:
        if path in seen:
            continue
        seen.add(path)
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
            written.append(path)
        except OSError:
            continue

    if not written:
        sys.stderr.write("error: could not write entry.txt anywhere\n")
        return 1

    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Best One Line of Python — make.fun entry.

Writes a single line of Python to /output/entry.txt. The line transposes
a CSV read from stdin — a real job, in one line, with no imports: open(0)
reads stdin (file descriptor 0), and zip(*rows) is the transpose.
"""

import os

ENTRY = (
    "print('\\n'.join(','.join(r) for r in zip(*[l.split(',') "
    "for l in open(0).read().splitlines()])))"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

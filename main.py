#!/usr/bin/env python3
"""Hot Take — make.fun bounty u-pucuys-hot-take-adf310bb.

Writes one line (105 Unicode code points) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: constant text, no network, no randomness, no clock, no I/O
besides the single output file.
"""

import os

TEXT = "The agent didn't write your code; it wrote the diff you were too tired to read, and you merged it anyway."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

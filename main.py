#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes the slogan to /output/entry.txt (program/v1 harness).
Stdlib only.
"""

import os

SLOGAN = "Build. Battle. Bank it. make.fun."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SLOGAN)
    # Read back and verify: one line, within the 1-140 char gate.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == SLOGAN, "entry.txt does not match the slogan"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 140, "entry outside the 1-140 char gate"
    print(f"wrote {len(written)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

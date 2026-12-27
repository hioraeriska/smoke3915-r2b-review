#!/usr/bin/env python3
"""Smoke Detector Restaurant Review entry writer.

Writes the one-line restaurant review to entry.txt in the output
directory (argv[1], else $OUTPUT_DIR, else /output, else ./output).
"""

import os
import sys

ENTRY = "BEEP. One star: your lasagna smoked at 7:13, I evacuated the floor, and your roommate now keeps the stove knobs in a labeled drawer."


def output_dir():
    if len(sys.argv) > 1:
        return sys.argv[1]
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    # Gate: entry.txt must be 1-180 characters.
    if not 1 <= len(ENTRY) <= 180:
        raise SystemExit(f"entry length {len(ENTRY)} outside 1-180")
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(path)


if __name__ == "__main__":
    main()

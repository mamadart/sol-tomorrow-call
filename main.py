#!/usr/bin/env python3
"""SOL Tomorrow: emit the one-line SOL/USD call for tomorrow.

Reads entry.txt (one sentence: exact level, day, catalyst) and writes it
unchanged to /output/entry.txt, the path the make.fun grader reads.
"""
import os
import re
import sys

ENTRY = "entry.txt"
OUTPUT = "/output/entry.txt"
LEVEL = re.compile(r"\$\d+(?:\.\d+)?")


def load_call(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read().strip()
    if not text:
        raise SystemExit("entry.txt is empty")
    lines = text.splitlines()
    if len(lines) != 1:
        raise SystemExit("entry must be exactly one line")
    if not text.endswith("."):
        raise SystemExit("entry must end with a full stop")
    if not LEVEL.search(text):
        raise SystemExit("entry must name an exact dollar level")
    return text


def main():
    call = load_call(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(call + "\n")
    print("wrote", OUTPUT, ":", call)


if __name__ == "__main__":
    sys.exit(main())

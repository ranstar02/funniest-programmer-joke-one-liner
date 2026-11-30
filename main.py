#!/usr/bin/env python3
"""funniest-programmer-joke-one-liner: write the programmer's one-line joke to /output/entry.txt.

Deterministic: no randomness, no network, no secrets. The program writes
exactly one line (84 characters) and nothing else.
"""

import os

LINE = "I spent four hours debugging the wrong file, in the wrong repo, on the wrong laptop."

DEFAULT_OUTPUT = "/output/entry.txt"


def main():
    line = LINE
    if not line or not line.strip():
        raise ValueError("line must not be empty")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError("line must be 1-140 characters, got %d" % len(line))

    out_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)

    # Read back and verify the file holds exactly the line we intended.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("verification failed: file content differs from LINE")
    if "\n" in written or "\r" in written:
        raise ValueError("verification failed: file is not a single line")

    print("%d characters" % len(line))
    print(line)


if __name__ == "__main__":
    main()

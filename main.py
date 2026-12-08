#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — one-line GPS joke.

Writes the entry line to /output/entry.txt (or argv[1]).
The program checks the bounty gate itself before writing:
1-200 characters, UTF-8, not only whitespace, no trailing space,
no control characters, exactly one line.
"""
import os
import sys

LINE = "Turn left in 200 metres. There is no road there, but I believe in you."


def check(line):
    if not (1 <= len(line) <= 200):
        raise SystemExit(f"gate: length {len(line)} not in 1-200")
    if not line.strip():
        raise SystemExit("gate: line is only whitespace")
    if line != line.strip():
        raise SystemExit("gate: leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("gate: line must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise SystemExit("gate: control character found")
    line.encode("utf-8")
    # On-task guard: the line must be a GPS navigation instruction
    # ("Turn left") about the lost situation ("road").
    if "Turn left" not in line or "road" not in line:
        raise SystemExit("guard: line must be a GPS turn instruction about the road")


def main():
    check(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as f:
        f.write(data)
    with open(out, "rb") as f:
        back = f.read()
    if back != data:
        raise SystemExit("verify: read-back differs from written bytes")
    print(f"wrote {len(data)} bytes to {out}")


if __name__ == "__main__":
    main()

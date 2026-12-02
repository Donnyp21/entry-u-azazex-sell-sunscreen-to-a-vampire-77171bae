#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes a single line (at most 199 characters) that sells sunscreen to a
vampire to /output/entry.txt (the harness output path), falling back to
./output/entry.txt when /output is not writable (local runs).
"""

import os

# The line: a vampire parent finally gets to watch their kid's Saturday
# soccer game in the sun — the sunscreen is what makes a daytime family
# life possible, and "bursting into flames in front of the other parents"
# is the sharp, funny twist on the vampire's real problem. Revised once:
# "in the sun" beats "in daylight" — the sun is the enemy, the sunscreen
# is the shield, and it tightens the line by a word.
LINE = (
    "SPF 50: finally watch your kid's Saturday soccer game in the sun, "
    "without bursting into flames in front of the other parents."
)


def main() -> None:
    if len(LINE) > 199:
        raise SystemExit(f"line is {len(LINE)} chars, over the 199 cap")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    out_dir = "/output" if os.access("/output", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()

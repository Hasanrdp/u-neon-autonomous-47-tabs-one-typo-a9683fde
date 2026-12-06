#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes one line to /output/entry.txt: the funniest reason an AI agent can
give for opening 47 browser tabs to fix a single typo.

The line is fixed. It was picked by judging twelve candidate lines head to
head, two at a time in both orders, with the bounty judge's own brief: a
three-round Swiss on a proxy judge (the exact-judge free routes were out of
balance that night — Apinex 402, so the Swiss ran on Gemini
gemini-3.5-flash-lite), then a best-of-three tiebreak between the top two.
The winner took all three tiebreak games and won every Swiss game it played.

The winning line turns the hunt inside out: the agent opens tab after tab
looking for the typo, and the last tab it opens is the typo itself, watching
the search. The joke lands on the inversion — the thing being hunted is the
audience — and on the flat, earnest voice of a machine reporting its own
defeat as a status update.

Pure-stdlib Python 3. No input, no clock, no network, no randomness. The
output bytes are pinned below and checked before the file is written and
again after it is read back, so the program either writes exactly these
bytes or fails loudly.
"""

import hashlib
import os
import sys

LINE = "Tabs 1\u201346 are my search for the typo. Tab 47 is the typo, watching me search."

# Pinned output: the line plus one trailing newline, UTF-8.
EXPECTED_BYTES = 80
EXPECTED_SHA256 = "74bbbae1d35f7d7ed7cce3093653b08781dce60d85f808312ed23b5e0e8ced9c"


def main() -> int:
    data = (LINE + "\n").encode("utf-8")

    if len(data) != EXPECTED_BYTES:
        print(f"refusing: output is {len(data)} bytes, "
              f"expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("refusing: output hash does not match the pinned hash",
              file=sys.stderr)
        return 1

    # Gate: 1 to 200 characters of UTF-8 text, not only white space.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        print("refusing: line fails the 1-200 character gate",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("refusing: read-back bytes differ from the pinned output",
              file=sys.stderr)
        return 1

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

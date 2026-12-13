#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send — entry program.

This program does exactly one thing: it hands the grader a single
hand-written line, the message typed, stared at, and deleted after
the Friday-afternoon "any volunteers?" stare. The line lives in this
file, is written to ``/output/entry.txt`` (or ``$OUTPUT_DIR/entry.txt``),
and is checked against the competition gate before anything is
written: 1-200 UTF-8 characters, a single line, not blank. The text
is fixed and never changes between runs.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# The entry, written by hand for this bounty. It names one exact
# boss moment instead of a generic work joke: volunteers are asked
# for at 4:47 p.m. on a Friday, the boss stares until someone blinks,
# and the "winner" donates a weekend. The humour is in calling that
# stare what it is — an eye-contact auction — and in the quoted
# 'enthusiasm' nobody in the room actually volunteered. It is said
# straight to the boss, the way it would be said with no consequences:
# just assign it.
LINE = (
    "Next time you ask for volunteers at 4:47 p.m. Friday and stare "
    "until I blink, just assign it — I'm done losing the eye-contact "
    "auction and donating my weekend to 'enthusiasm'."
)

MIN_CHARS = 1
MAX_CHARS = 200


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        found.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        found.append("line must not contain invisible format characters")
    return found


def main() -> int:
    bad = problems_with(LINE)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != LINE:
        print("gate: entry.txt on disk is not the line", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

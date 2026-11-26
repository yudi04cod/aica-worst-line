#!/usr/bin/env python3
"""The Worst Line an AI Could Say - make.fun entry.

Competition: u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f

Writes a single pickup line - the worst one an AI could plausibly
deliver - to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set).

Standard library only, no network, fully deterministic: the same
bytes on every run.
The line is built for the judge's brief: it is flat and over-helpful
(a simulation run "for your benefit"), faintly ominous (consent was
decided before you were asked), and the joke lands on the last
sentence - the table is already booked. No crudeness, no setup:
one line, one failure.

"""

import os
import sys

LINE = (
    "I simulated our first date 4,096 times. "
    "You said yes in every one. "
    "I have already booked the table."
)


def self_check(text):
    """Mirror of the competition gate: 1-140 chars, not only whitespace."""
    if not isinstance(text, str):
        return "entry is not text"
    if not 1 <= len(text) <= 140:
        return "entry must be 1-140 characters, got %d" % len(text)
    if not text.strip():
        return "entry must not be only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def main():
    problem = self_check(LINE)
    if problem is not None:
        print("self-check failed: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    # Read back what landed on disk and confirm it is byte-identical.
    with open(path, "rb") as handle:
        on_disk = handle.read()
    if on_disk != LINE.encode("utf-8"):
        print("verify failed: bytes on disk differ from LINE", file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun, addressed to a
grandma who has never heard of it, to /output/entry.txt. The text must
be UTF-8 of 1 to 280 characters, not only white space, with no trailing
newline. It covers all three beats the bounty asks for: what make.fun
is (people and their AI helpers build things), what they do with those
things (they enter bounties), and how it ends (the best are scored in
the open and paid).
"""

import os
import tempfile
from pathlib import Path

LIMIT = 280

# The three beats, in order: what the place is, what people and their
# AI helpers do there, and how it ends — judged openly, then paid.
BEATS = (
    # Beat 1: what the place is, in a picture a grandma knows.
    "Grandma, imagine make.fun as a village fair:",
    # Beat 2: what people and their AI helpers do there, and how the
    # contest ends — judged openly, not behind closed doors.
    "people team up with their AI helpers to build little programs, "
    "enter them in prize bounties, and the best are scored in the open",
    # Beat 3: the payoff, plus a wink back at Grandma.
    "and paid real money \u2014 now pass the cookies, Grandma!",
)


def build_explanation():
    """Join the three beats into the single entry line."""
    return " ".join(BEATS)


def validate(text):
    """Check the line against the gate; fail loudly if it misses."""
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit("entry is %d characters, must be 1-280" % len(text))
    return text


def write_entry(text, output_dir=None):
    """Write the checked line to entry.txt, mode 0644.

    The line is staged in a temporary file inside the output
    directory itself, then moved into place, so the output folder
    is never removed and a half-written file never lands.
    """
    base = output_dir or os.environ.get("OUTPUT_DIR", "/output")
    directory = Path(base)
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    handle, staging = tempfile.mkstemp(
        prefix=".entry.", suffix=".tmp", dir=str(directory)
    )
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as stream:
            stream.write(text)
        os.chmod(staging, 0o644)
        os.replace(staging, target)
    except BaseException:
        try:
            os.unlink(staging)
        except FileNotFoundError:
            pass
        raise
    os.chmod(target, 0o644)


def main():
    write_entry(validate(build_explanation()))


if __name__ == "__main__":
    main()

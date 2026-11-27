#!/usr/bin/env python3
"""One-Line Office Jokes — the standup where nobody is blocked.

Five people, fifteen minutes, and one shared meeting blocking them
all: "no blockers", said in chorus. This program stores that joke as
a single line in entry.txt under the harness output directory
($MAKEFUN_OUTPUT_DIR, or /output as a fallback), then verifies the
stored file matches the joke exactly. Deterministic throughout: no
network, no clock, no randomness.
"""

import hashlib
import os
import sys

JOKE = "Our standup is fifteen minutes of five people saying 'no blockers' while blocked by the same meeting."
TARGET = "entry.txt"
LIMIT = 200


def complain(text):
    """Report a problem on stderr and stop with a nonzero exit."""
    sys.stderr.write(f"error: {text}\n")
    raise SystemExit(1)


def ensure_ok(line):
    if len(line) > LIMIT:
        complain(f"joke is {len(line)} chars, over the {LIMIT} cap")
    if not line or not line.strip():
        complain("joke is empty")
    if line != line.strip():
        complain("joke has extra whitespace at an edge")
    if set(line) & set("\n\r"):
        complain("joke is not a single line")


def main():
    ensure_ok(JOKE)
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, TARGET)
    raw = JOKE.encode("utf-8")
    with open(path, "wb") as out:
        out.write(raw)
    with open(path, "rb") as back:
        saved = back.read()
    if saved != raw:
        complain("entry.txt differs from the joke")
    if saved.decode("utf-8") != JOKE:
        complain("entry.txt decodes differently")
    print(
        f"done: {path} ({len(JOKE)} chars, "
        f"sha256 {hashlib.sha256(saved).hexdigest()})"
    )


if __name__ == "__main__":
    main()

# Note: "no blockers" — the meeting itself is the blocker.

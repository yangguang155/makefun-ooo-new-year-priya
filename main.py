#!/usr/bin/env python3
"""Emit this entry's auto-reply and nothing else.

Think of the file as a tiny mail rule: one fixed message goes out,
pointing urgent senders at Priya. Her quoted reply points back here,
so the pair of inboxes politely cover for each other while nobody
works. The code below only guards the contest shape -- one line,
one sentence, within the character budget -- then drops the text
where the runner expects to find it.
"""

import os
import sys

# One literal, so source and entry.txt match byte for byte.
REPLY = 'For urgent matters please contact Priya, whose out-of-office reply says "he is covering for me," completing the only work either of us planned for January 1.'


def check(reply):
    """Reject anything that would break the one-line entry format."""
    problems = []
    if "\n" in reply or "\r" in reply:
        problems.append("contains a line break")
    if not 1 <= len(reply) <= 280:
        problems.append(f"length {len(reply)} is outside 1-280")
    # A lone full stop, saved for the very end. The quoted clause ends
    # on a comma, so it never starts a second sentence of its own.
    if reply.count(".") != 1 or not reply.endswith("."):
        problems.append("is not a single sentence ending in a period")
    if problems:
        sys.exit("invalid entry: " + "; ".join(problems))


def emit(reply):
    """Write the reply verbatim -- no newline tacked on at the end."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(reply)


if __name__ == "__main__":
    check(REPLY)
    emit(REPLY)

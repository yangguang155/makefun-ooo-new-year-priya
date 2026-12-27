#!/usr/bin/env python3
"""Write the single out-of-office reply line for this make.fun entry.

The entry is one sentence that behaves like a real auto-reply: it redirects
urgent senders to a named colleague. The joke arrives through the nested
quote inside that colleague's own auto-reply, which points straight back,
and through the closing admission that this mutual redirection is the only
work either person had planned for January 1.
"""

import os
from pathlib import Path

ENTRY = (
    'For urgent matters please contact Priya, whose out-of-office reply '
    'says "he is covering for me," completing the only work either of us '
    'planned for January 1.'
)


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    # One sentence: exactly one sentence-ending period, at the very end.
    # (The quoted fragment ends with a comma, so it adds no extra period.)
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in a period")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write exactly the line, with no trailing newline.
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

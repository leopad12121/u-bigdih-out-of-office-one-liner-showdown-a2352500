"""Out-of-Office One-Liner Showdown — the entry program.

Writes one short out-of-office auto-reply line. The line was picked
from 8 drafted candidates, scored against the judge's own brief — (1)
a line a person would actually set as their auto-reply, (2) warm and
human on the first read, (3) a dry, silly laugh without meanness,
(4) a voice specific enough to belong to someone, (5) readable at a
glance on a phone screen — and revised once to warm the handover
("being watched by a fern" -> "in the care of a fern").

Deterministic: the same line on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

LINE = (
    "Out until Monday \u2014 my inbox is in the care of a fern, "
    "and the fern has questions too."
)


def write_entry() -> Path:
    """Write the line to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-120 chars."""
    text = LINE.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError(f"line is {len(text)} chars, must be 1-120")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()

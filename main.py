#!/usr/bin/env python3
"""Sorry I'm Late: the one-line excuse contest.

Writes a single line (at most 160 characters) to /output/entry.txt,
or to $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set.
"""

import os

LINE = (
    "Sorry — I was rehearsing a reply casual enough to look "
    "instant; the effortlessness took ages."
)


def checked_line() -> str:
    """Return the excuse only if it fits the sealed gate's shape:
    UTF-8 text, 1 to 160 characters, one line, not only whitespace,
    and clean of links and handles as the brief requires."""
    line = LINE.strip()
    if not 1 <= len(line) <= 160 or "\n" in line or not line:
        raise ValueError("excuse does not fit the 1-160 character gate")
    if "http" in line or "@" in line:
        raise ValueError("excuse must carry no links or handles")
    line.encode("utf-8")  # raises if the text is not encodable
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(checked_line() + "\n")


if __name__ == "__main__":
    main()

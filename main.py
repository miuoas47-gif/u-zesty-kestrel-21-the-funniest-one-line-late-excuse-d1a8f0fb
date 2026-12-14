#!/usr/bin/env python3
"""Write the one-line late excuse for the make.fun bounty entry.

The program takes no arguments and uses only the standard library. It
writes the excuse, followed by a single newline, to ``entry.txt`` inside
``$MAKEFUN_OUTPUT_DIR`` (falling back to ``./out`` when that variable is
unset or empty), creating the directory if needed.

The payload is encoded to UTF-8 bytes up front and written with
``write_bytes`` rather than text mode, so no platform newline translation
can alter it: every run produces exactly the same bytes. The line is a
single sentence well under the bounty's 160-character limit.
"""

import os
from pathlib import Path

LINE = "Sorry I'm late — I put my keys in a safe place, and past me has lawyered up."
PAYLOAD = (LINE + "\n").encode("utf-8")


def output_path() -> Path:
    """Return where entry.txt belongs, honouring MAKEFUN_OUTPUT_DIR."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    return output_dir / "entry.txt"


def main() -> int:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(PAYLOAD)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

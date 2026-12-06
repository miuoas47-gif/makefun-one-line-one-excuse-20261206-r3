#!/usr/bin/env python3
"""Write exactly one line to entry.txt: a one-line excuse for a missed deadline.

Stdlib only, no arguments. The output directory comes from
$MAKEFUN_OUTPUT_DIR and defaults to output/ next to this file.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "My report is late because my laptop auto-updated at 3 a.m. and now "
    "it only speaks in error messages \u2014 IT took one look, sighed, "
    "and walked away."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Write one funny, boss-sayable excuse for missing a meeting.

The program is deterministic: it always writes the same single English
sentence (18 words, well under the 150-character gate) to entry.txt.
The output directory comes from MAKEFUN_OUTPUT_DIR when that variable is
set, otherwise /output is used, with a repo-relative fallback only if
writing there fails with an OSError.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I rehearsed this apology all morning, then confidently "
    "delivered it to an empty room after everyone left."
)


def output_path() -> Path:
    """Return where entry.txt should be written."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    text = EXCUSE + "\n"
    target = output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        # Only fall back next to this file when the primary location
        # is genuinely unwritable.
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

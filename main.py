"""make.fun entry: Last Words at 1 Percent.

Writes one line of last words from a phone at 1% battery,
at most 200 characters, to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = "Delete my browser history, water my plants, and tell the cloud thanks for the memories \u2014 all 128 gigabytes of them. I lived, I scrolled, I died at 1%."

MAX_CHARS = 200


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

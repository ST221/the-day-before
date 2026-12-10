"""Writes one sentence of developer horror to entry.txt."""

import os
from pathlib import Path

LIMIT = 200
STORY = (
    "I ran rm -rf in the wrong folder, erasing every recording of my dead "
    "daughter's voice, and wept with relief when the backup restored without "
    "errors, until I saw its date: the day before she was born."
)


def main() -> None:
    if not 1 <= len(STORY) <= LIMIT:
        raise SystemExit(f"story is {len(STORY)} characters, limit {LIMIT}")
    if STORY.count(".") != 1 or not STORY.endswith(".") or "\n" in STORY:
        raise SystemExit("story must be exactly one sentence on one line")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()

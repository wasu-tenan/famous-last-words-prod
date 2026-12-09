"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says in the instant before it
breaks production, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
from pathlib import Path

LINE = (
    "Deploying the 3-line fix in login.tsx at 5:47pm: it drops the users "
    "table, Dave is on PTO, and the backup is a screenshot of the schema."
)


def main() -> None:
    # The gate allows 1-140 characters; refuse to write a line that fails it.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError(f"entry line is {len(LINE)} chars, must be 1-140")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

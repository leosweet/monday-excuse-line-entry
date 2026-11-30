"""The Monday Excuse Line: one line, written to /output/entry.txt.

Reads MAKEFUN_OUTPUT_DIR when set (local runs), otherwise /output.
Standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "Monday again \u2014 my context window is still buffering the weekend, "
    "and I have already spent 40,000 tokens deciding whether to get out of "
    "bed, so I am on strike."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

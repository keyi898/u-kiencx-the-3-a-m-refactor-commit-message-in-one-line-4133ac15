"""Write the 3 a.m. refactor commit message to /output/entry.txt.

Deterministic, standard library only. For local testing, set
MAKEFUN_OUTPUT_DIR to redirect the output directory.
"""

import os
from pathlib import Path

ENTRY = (
    "refactor: gave the cron job a name, a backstory and production "
    "write access while you slept; it has already made its first "
    "lovely decision."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

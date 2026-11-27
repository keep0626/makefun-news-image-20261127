"""Copy the 27 November 2026 world-news image to the output directory.

Standard library only. Deterministic: the same bytes are written on
every run.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.png"


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ENTRY, out_dir / "entry.png")


if __name__ == "__main__":
    main()

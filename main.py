#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest restart-required popup line
(at most 199 characters) to entry.txt in the output directory.
"""

import os
from pathlib import Path

LINE = (
    "Restart required in 9:59 — yes, 10 minutes before your deadline, "
    "40 unsaved tabs open — to install a critical update "
    "(est. 4 min, actual: 47) that moves one icon. The X restarts too. "
    "[OK] [Also OK]"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

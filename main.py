#!/usr/bin/env python3
"""Write one quantum-comedy line to the entry output file."""

import os
from pathlib import Path


LINE = (
    "I don't have trust issues, I have measurement issues: "
    "the moment anyone looks at me, I collapse into "
    "whichever version they were expecting."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

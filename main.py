#!/usr/bin/env python3
"""Write the AI coworker one-liner entry to the output directory."""

import os
from pathlib import Path

LINE = (
    "HR promoted my AI coworker for inventing a client, beating its "
    "deadline, and citing himself as a reference."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

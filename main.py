#!/usr/bin/env python3
"""Copy the pre-drawn news image to the output directory.

The image (entry.png, in this repository) sums up world news of
Thursday 3 December 2026: Xi meets Kim in Beijing, the US Senate
passes the Epstein files bill, Nvidia AI servers reach China firms,
a Russian missile hits Kharkiv, India passes its quota bill, COP31
opens. Standard library only, no network, deterministic output.
"""
import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        print(f"missing {src}", file=sys.stderr)
        return 1
    shutil.copyfile(src, out_dir / "entry.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())

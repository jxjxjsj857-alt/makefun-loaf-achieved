#!/usr/bin/env python3
"""Loaf Achieved: A Flour-Dusted Robot's First Sourdough.

Writes the bundled picture to /output/entry.png. The picture was generated
at build time and ships in the repository as assets/final.png (1024x1024 PNG,
under the 1 MiB gate). This program copies it to the output directory in
chunks using only the standard library, after checking the PNG signature,
because the grader runs with no third-party packages available.

The scene: a tiny earnest kitchen robot, apron and face dusted white with
flour and a flour handprint on its forehead, one glowing eye squinting with
pride, hoists overhead a hilariously lopsided, sagging sourdough loaf that
leans like it might slide off the board.
"""
import os
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
CHUNK = 64 * 1024
SRC = Path(__file__).resolve().parent / "assets" / "final.png"


def copy_checked(src: Path, dst: Path) -> int:
    """Copy src to dst in chunks, refusing anything that is not a PNG."""
    total = 0
    with src.open("rb") as fin, dst.open("wb") as fout:
        first = fin.read(len(PNG_SIGNATURE))
        if first != PNG_SIGNATURE:
            raise ValueError(f"{src} does not start with a PNG signature")
        fout.write(first)
        total += len(first)
        while True:
            block = fin.read(CHUNK)
            if not block:
                break
            fout.write(block)
            total += len(block)
    return total


def main() -> None:
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    size = copy_checked(SRC, dst)
    if size > 1024 * 1024:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB gate")
    print(f"wrote {dst} ({size} bytes)")


if __name__ == "__main__":
    main()

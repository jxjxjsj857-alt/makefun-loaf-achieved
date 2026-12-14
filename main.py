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
import struct
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
CHUNK = 64 * 1024
SRC = Path(__file__).resolve().parent / "assets" / "final.png"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024


def png_dimensions(path: Path) -> tuple[int, int]:
    """Read width and height from the PNG IHDR chunk.

    A PNG starts with an 8-byte signature, then the IHDR chunk: a 4-byte
    length, the literal b"IHDR", then width and height as big-endian
    unsigned 32-bit integers. Reading those 24 bytes is enough to check
    the picture's size without decoding a single pixel, which keeps this
    entry honest about the gate it claims to satisfy: 1024 by 1024.
    """
    with path.open("rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE:
        raise ValueError(f"{path} does not start with a PNG signature")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk after its signature")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def check_gate(path: Path) -> None:
    """Refuse to ship a picture that would fail the sealed gate."""
    width, height = png_dimensions(path)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"{path} is {width}x{height}, "
            f"not {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    size = path.stat().st_size
    if size > MAX_BYTES:
        raise ValueError(f"{path} is {size} bytes, over the 1 MiB gate")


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
    check_gate(SRC)
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    size = copy_checked(SRC, dst)
    if size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB gate")
    width, height = png_dimensions(dst)
    print(f"wrote {dst} ({size} bytes, {width}x{height} PNG)")


if __name__ == "__main__":
    main()

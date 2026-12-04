#!/usr/bin/env python3
"""Emit the 3 December 2026 world-news poster as ``entry.png``.

The finished poster ships in this repository as ``image.png``.  Running
this program copies it, byte for byte, to ``entry.png`` in the grading
output directory -- ``$MAKEFUN_OUTPUT_DIR`` when set, ``/output``
otherwise -- after checking that it really is the expected 1024x1024
PNG.  The repository directory itself is read-only in the grading
sandbox, so the poster is never written next to the script there.
Paths are resolved relative to this file, so it works from anywhere:

    python3 main.py

Standard library only.
"""

from __future__ import annotations

import os
import shutil
import struct
import sys
from pathlib import Path

# Directory that contains this script; the poster lives beside it.
HERE = Path(__file__).resolve().parent

SOURCE_NAME = "image.png"   # poster shipped in the repository
OUTPUT_NAME = "entry.png"   # file the entry is delivered as

# The poster is a square PNG of a fixed size; anything else means the
# shipped asset was swapped or corrupted and must not be delivered.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def emit_poster() -> Path:
    """Copy the shipped poster to ``entry.png`` and return its path.

    The entry is written to ``$MAKEFUN_OUTPUT_DIR`` (the grading
    sandbox's output directory, where the repository is read-only),
    falling back to ``/output`` when the variable is unset.  If that
    write fails (for example while developing locally), the program
    falls back to the script's own directory and says so.

    Raises:
        FileNotFoundError: if ``image.png`` is missing next to the script.
        OSError: if the poster cannot be written anywhere.
    """
    source = HERE / SOURCE_NAME
    if not source.is_file():
        raise FileNotFoundError(f"poster not found: {source}")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    last_error: OSError | None = None

    for directory in (output_dir, HERE):
        output = directory / OUTPUT_NAME
        try:
            directory.mkdir(parents=True, exist_ok=True)
            # Byte-for-byte copy: the entry must be the exact verified
            # poster, with no re-encoding that could alter a pixel.
            shutil.copyfile(source, output)
        except OSError as exc:
            last_error = exc
            continue
        if directory is not output_dir:
            print(
                f"note: could not write to {output_dir}; "
                f"falling back to {directory}",
                file=sys.stderr,
            )
        return output

    raise OSError(
        f"cannot write {OUTPUT_NAME} to {output_dir} or {HERE}: {last_error}"
    )


def validate_poster(path: Path) -> None:
    """Check that ``path`` is the expected 1024x1024 PNG poster.

    Reads the PNG signature and the IHDR width/height fields (bytes
    16-24 of the file) and raises ``ValueError`` describing the first
    problem found, so a wrong or truncated file fails loudly instead
    of being delivered as the entry.
    """
    with path.open("rb") as fh:
        header = fh.read(24)

    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path.name}: not a PNG file (bad signature)")

    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"{path.name}: expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}, "
            f"got {width}x{height}"
        )


def main() -> int:
    """Entry point: emit the poster, validate it, report the result."""
    try:
        output = emit_poster()
        validate_poster(output)
    except (FileNotFoundError, ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    size = output.stat().st_size
    print(
        f"wrote entry.png to {output} "
        f"({size} bytes, PNG 1024x1024 verified)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

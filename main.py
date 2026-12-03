#!/usr/bin/env python3
"""Deliver the finished 3 December 2026 news poster to /output.

The artwork ships beside this file as entry.png. Running the script
checks that the bundled file really is a 1024x1024 PNG within the
one-mebibyte budget, then places a byte-for-byte copy at
/output/entry.png. Nothing is fetched, rendered, or randomised here:
the same input always produces the same output file.
"""

import os
import struct
import sys
from pathlib import Path

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
OUTPUT_DIR = Path("/output")
OUTPUT_NAME = "entry.png"


class PosterError(Exception):
    """Raised when the bundled poster fails a sanity check."""


def bundled_poster() -> Path:
    """Locate entry.png next to this script, wherever it is run from."""
    return Path(__file__).resolve().parent / OUTPUT_NAME


def read_poster(path: Path) -> bytes:
    """Return the poster's bytes, or explain why they are unusable."""
    if not path.is_file():
        raise PosterError(f"missing bundled poster: {path}")
    data = path.read_bytes()
    if not data:
        raise PosterError("bundled poster is empty")
    if len(data) > MAX_BYTES:
        raise PosterError(
            f"poster is {len(data)} bytes, over the {MAX_BYTES}-byte limit"
        )
    return data


def check_png_header(data: bytes) -> None:
    """Confirm the PNG signature and the IHDR canvas dimensions."""
    if len(data) < 33 or not data.startswith(PNG_SIGNATURE):
        raise PosterError("file does not start with a PNG signature")
    chunk_length = struct.unpack(">I", data[8:12])[0]
    chunk_type = data[12:16]
    if chunk_type != b"IHDR" or chunk_length < 13:
        raise PosterError("first PNG chunk is not a valid IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise PosterError(
            f"poster canvas is {width}x{height}, "
            f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )


def publish(data: bytes) -> Path:
    """Write the verified bytes to /output/entry.png with mode 0644."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    destination = OUTPUT_DIR / OUTPUT_NAME
    # Write via a sibling temp file so a crash cannot leave a torn PNG,
    # then swap it into place. The /output directory itself is kept.
    staging = OUTPUT_DIR / (OUTPUT_NAME + ".part")
    try:
        staging.write_bytes(data)
        os.chmod(staging, 0o644)
        os.replace(staging, destination)
    except OSError:
        staging.unlink(missing_ok=True)
        raise
    os.chmod(destination, 0o644)
    if destination.stat().st_size != len(data):
        raise PosterError("published copy has an unexpected size")
    return destination


def main() -> int:
    try:
        payload = read_poster(bundled_poster())
        check_png_header(payload)
        written = publish(payload)
    except (PosterError, OSError) as problem:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    print(f"wrote {written} ({len(payload)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

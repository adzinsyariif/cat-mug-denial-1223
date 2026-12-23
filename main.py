#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug.

Ships a pre-rendered 1024x1024 artwork (entry.png, beside this script):
a chubby orange tabby sitting primly on a sunlit kitchen table, wide-eyed
and unbothered, next to a toppled teal mug, a glossy coffee spill, coffee
paw prints, and one suspiciously coffee-stained paw. The denial is total;
the evidence is not.

This program validates the artwork and copies it byte-for-byte to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png when set).
"""

import os
import shutil
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # 1 MiB gate limit


def source_artwork() -> Path:
    """Resolve entry.png relative to this script, never the cwd."""
    return Path(__file__).resolve().parent / "entry.png"


def validate(path: Path) -> bytes:
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    return data


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(override) if override else Path("/output")
    return directory / "entry.png"


def main() -> int:
    src = source_artwork()
    if not src.is_file():
        print(f"missing artwork: {src}", file=sys.stderr)
        return 1
    data = validate(src)
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    # Byte-for-byte copy of the validated artwork.
    shutil.copyfile(src, dest)
    written = dest.read_bytes()
    if written != data:
        print("output does not match source artwork", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

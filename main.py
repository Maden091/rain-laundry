#!/usr/bin/env python3
"""Rain Laundry — entry make.fun "One Image: Rain Starts the Second the
Laundry Goes Out".

The artwork lives next to this file as rain-laundry.png. This script
validates the PNG from its raw bytes (signature, IHDR dimensions, every
chunk CRC, terminating IEND) and then, best-effort, copies it to the
grader output locations. It uses only the standard library and works
from any current directory, including a read-only filesystem.
"""

import binascii
import os
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
ARTWORK_NAME = "rain-laundry.png"
OUTPUT_TARGETS = ("/output/entry.png", "/output/rain-laundry.png")


class PngError(ValueError):
    """Raised when the artwork bytes are not a well-formed PNG."""


def inspect_png(data):
    """Walk the chunk stream and describe the image it encodes.

    Returns (width, height, bit_depth, color_type, chunk_count).
    Every chunk must carry a correct CRC; the first chunk must be a
    13-byte IHDR with positive dimensions and the stream must end with
    IEND exactly at the end of the file.
    """
    if len(data) < len(PNG_SIGNATURE) or data[:8] != PNG_SIGNATURE:
        raise PngError("missing PNG signature")

    offset = len(PNG_SIGNATURE)
    width = height = bit_depth = color_type = None
    chunks = 0
    seen_iend = False

    while offset < len(data):
        if offset + 12 > len(data):
            raise PngError("truncated chunk header at byte %d" % offset)
        (length,) = struct.unpack(">I", data[offset : offset + 4])
        kind = data[offset + 4 : offset + 8]
        body_start = offset + 8
        body_end = body_start + length
        crc_end = body_end + 4
        if crc_end > len(data):
            raise PngError("chunk %r overruns end of file" % kind)
        body = data[body_start:body_end]
        (stored_crc,) = struct.unpack(">I", data[body_end:crc_end])
        actual_crc = binascii.crc32(kind + body) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            raise PngError("CRC mismatch in chunk %r" % kind)

        if chunks == 0 and kind != b"IHDR":
            raise PngError("first chunk is %r, expected IHDR" % kind)
        if kind == b"IHDR":
            if length != 13:
                raise PngError("IHDR length is %d, expected 13" % length)
            width, height = struct.unpack(">II", body[:8])
            bit_depth, color_type = body[8], body[9]
            if width <= 0 or height <= 0:
                raise PngError("IHDR dimensions must be positive")
            if bit_depth not in (1, 2, 4, 8, 16):
                raise PngError("implausible IHDR bit depth %d" % bit_depth)
            if color_type not in (0, 2, 3, 4, 6):
                raise PngError("implausible IHDR color type %d" % color_type)
        if kind == b"IEND":
            seen_iend = True
            offset = crc_end
            break

        chunks += 1
        offset = crc_end

    if width is None:
        raise PngError("no IHDR chunk found")
    if not seen_iend:
        raise PngError("no IEND chunk found")
    if offset != len(data):
        raise PngError("trailing bytes after IEND")
    return width, height, bit_depth, color_type, chunks + 1


def artwork_path():
    """Locate the PNG beside this script, never relative to the cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ARTWORK_NAME)


def publish(data):
    """Copy the artwork to each output target; failures are tolerated.

    The grader environment may mount /output read-only or not at all,
    so an OSError on one target must not fail the run.
    """
    written = []
    for target in OUTPUT_TARGETS:
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "wb") as handle:
                handle.write(data)
            if os.path.getsize(target) != len(data):
                raise OSError("short write to %s" % target)
            written.append(target)
        except OSError:
            continue
    return written


def main():
    path = artwork_path()
    with open(path, "rb") as handle:
        data = handle.read()

    width, height, bit_depth, color_type, chunk_count = inspect_png(data)
    written = publish(data)

    print("rain-laundry.png: %dx%d, %d bytes, %d chunks, CRC ok "
          "(bit depth %d, color type %d)"
          % (width, height, len(data), chunk_count, bit_depth, color_type))
    if written:
        print("copied to: " + ", ".join(written))
    else:
        print("output copy skipped (no writable /output)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

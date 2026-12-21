#!/usr/bin/env python3
"""Rain Starts the Second the Laundry Goes Out — entry producer.

Copies the bundled rain-laundry.png artwork next to this script into
$MAKEFUN_OUTPUT_DIR/entry.png (falling back to ./output/entry.png),
so the make.fun judge can read the image from the output directory.
Never crashes on garbage stdin and always exits 0.
"""

import os
import shutil
import sys


def source_image() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, "rain-laundry.png")
    if os.path.isfile(candidate):
        return candidate
    # Fallback: artwork sitting in the current working directory.
    return os.path.join(os.getcwd(), "rain-laundry.png")


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    return os.path.join(out_dir, "entry.png")


def main() -> int:
    # Drain any stdin so garbage input can never block or crash us.
    try:
        if not sys.stdin.isatty():
            sys.stdin.read()
    except Exception:
        pass

    src = source_image()
    dst = output_path()
    try:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(src, dst)
        os.chmod(dst, 0o644)
        print(f"Wrote {dst} ({os.path.getsize(dst)} bytes)")
    except Exception as exc:  # keep exit 0 no matter what
        print(f"Could not write entry image: {exc}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

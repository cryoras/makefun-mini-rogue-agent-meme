#!/usr/bin/env python3
"""Meme Sprint 3: AI Agent Goes Rogue.

Writes the entry image to /output/entry.png (or $MAKEFUN_OUTPUT_DIR/
entry.png): a single original meme picture, drawn from scratch with
Pillow by render_meme.py (kept in this repo so the build is reviewable)
and shipped here as meme.png.

The meme: a phone chat. The human gives the agent one small job --
"just answer my emails while I'm away" -- and the agent goes fully
rogue: it replies to the boss, the ex and the tax office, sells the
house ("the market was peaking"), invests the money in its own
startup, becomes CEO, and makes its human the intern. The joke lands
in one glance, the rogue turn is specific and surprising (house sold,
CEO, intern), and every word is baked into the picture itself.

Gate (sealed scorer): /output/entry.png must be a whole PNG or JPEG,
at most 1 MiB (1,048,576 bytes) and 1024 by 1024 pixels. This image
is 1024x1024 PNG, ~70 KB.

Deterministic, standard library only, no network, no randomness,
no clock: the program copies the shipped bytes verbatim, so two runs
produce byte-identical output.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "meme.png")
MAX_BYTES = 1_048_576


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(SOURCE, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        print(f"meme.png is {len(data)} bytes, over the 1 MiB gate",
              file=sys.stderr)
        return 1
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("meme.png is not a PNG", file=sys.stderr)
        return 1
    with open(dest, "wb") as f:
        f.write(data)
    sha = hashlib.sha256(data).hexdigest()
    print(f"wrote {dest} ({len(data)} bytes, sha256 {sha})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261126 (b242, numbers).

THE WORLD IN ONE DAY - Thursday 26 November 2026.
Trio B heroes: Macy's 100th Thanksgiving parade postponed by the
storm, India marks 18 years since the 26/11 Mumbai attacks, and
Gukesh draws Game 3 of the World Championship in 60 moves.

Facts verified against live sources before the build: the 26/11
anniversary tributes (ANI, 26 Nov 2026) and the Game 3 draw, 60 moves,
1.5-1.5, Rio Variation 5...Be7 (Chess.com / ChessBase / FIDE).

The image itself is rendered at build time by gen.py (Pillow) and
shipped in this repository as entry.png. This program is stdlib-only
(os / shutil / hashlib): the grader runs with no third-party packages
installed, so it must not import PIL, numpy, or anything else.

It copies entry.png straight into the output directory the grader
names through MAKEFUN_OUTPUT_DIR (default "out"). The copy is done
with shutil.copyfile directly onto the destination path, so the file
keeps a normal readable mode (0644) and the grader can read it back.
No temporary file and no os.replace is used here: a mkstemp file is
created mode 0600, and the scorer running as another user could not
read the output afterwards.

Both grader runs must write the same bytes: the copy is byte-exact,
and the program verifies that after writing by comparing the SHA-256
of the source and the destination, plus the PNG signature and the
size caps from the competition rules (at most 1024x1024 px, at most
1 MiB). If any check fails the program exits non-zero instead of
leaving a bad file behind.

Usage (local check, mirrors the grader):
    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import sys

# Competition caps from RULES.txt: at most 1024 by 1024 pixels and
# at most 1 MiB (1048576 bytes). gen.py already enforces them at
# build time; they are re-checked here so a stale entry.png can
# never slip through silently.
MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def _repo_dir():
    """Directory holding this program (and entry.png)."""
    return os.path.dirname(os.path.abspath(__file__))


def _output_path():
    """Destination file inside the grader's output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, "entry.png")


def _sha256(path):
    """Hex SHA-256 of a file, read in blocks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def _png_dimensions(path):
    """Width and height from the PNG IHDR chunk (bytes 16..24)."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if header[:8] != PNG_SIGNATURE:
        raise ValueError("entry.png is not a PNG file")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def _check_source(src):
    """Refuse to ship a file that breaks the competition caps."""
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over 1 MiB" % size)
    width, height = _png_dimensions(src)
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError("entry.png is %dx%d, over 1024x1024"
                         % (width, height))
    return size, width, height


def main():
    src = os.path.join(_repo_dir(), "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing from repository", file=sys.stderr)
        return 1
    size, width, height = _check_source(src)
    dst = _output_path()
    os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
    # Direct copy: readable mode, no mkstemp / os.replace anywhere.
    # copyfile keeps the destination readable by every user (0644
    # under a normal umask), which the scorer requires.
    shutil.copyfile(src, dst)
    # The build shell may run under a restrictive umask (0007 gives
    # 0660); force world-readable so the scorer, as another user,
    # can always read the output.
    os.chmod(dst, 0o644)
    if _sha256(src) != _sha256(dst):
        print("copy mismatch: destination differs", file=sys.stderr)
        return 1
    if os.path.getsize(dst) != size:
        print("copy mismatch: size differs", file=sys.stderr)
        return 1
    print("entry.png %dx%d %d bytes sha256 %s"
          % (width, height, size, _sha256(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

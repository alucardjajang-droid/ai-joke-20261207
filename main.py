"""Copy the one-line AI agent joke to /output/entry.txt.

Reads text.txt next to this script, validates it is non-empty UTF-8
text within the sealed scorer's 1-280 character gate, and writes it to
the output directory resolved as MAKEFUN_OUTPUT_DIR, then /output,
then the script's own directory.
"""

import os
import shutil
import sys


def resolve_out_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "text.txt")
    with open(src, "r", encoding="utf-8") as fh:
        text = fh.read()
    stripped = text.strip()
    if not stripped:
        raise SystemExit("text.txt is empty or only whitespace")
    if not 1 <= len(text) <= 280:
        raise SystemExit("entry must be 1-280 characters, got %d" % len(text))
    out_dir = resolve_out_dir()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    if os.path.abspath(src) == os.path.abspath(dst):
        return 0
    shutil.copyfile(src, dst)
    # Verify the copy landed byte-identical (and within the gate).
    with open(dst, "r", encoding="utf-8") as fh:
        copied = fh.read()
    if copied != text:
        raise SystemExit("copied entry.txt does not match text.txt")
    if not 1 <= len(copied) <= 280:
        raise SystemExit("copied entry outside 1-280 character gate")
    return 0


if __name__ == "__main__":
    sys.exit(main())

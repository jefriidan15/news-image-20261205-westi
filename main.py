"""Entry program for the news-image-20261205 race (westi).

Copies the pre-built front-page image to the harness output directory.
Stdlib only, no network, deterministic: the same input bytes are copied
every run, so repeated runs write identical bytes.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dest)
    # guard against a partial write: the copy must be byte-identical
    if os.path.getsize(dest) != os.path.getsize(src):
        print("copied entry.png size mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

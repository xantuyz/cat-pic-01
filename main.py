#!/usr/bin/env python3
"""Entry point for the make.fun "Cutest Cat Picture Showdown" entry.

Copies the pre-rendered ``entry.png`` (shipped next to this file) to
``<output dir>/entry.png``.

The grading sandbox has no network and no Pillow, so this file is
stdlib-only and does no rendering at all: it only copies a file.

Output directory resolution:
  1. first command-line argument, if given;
  2. else the MAKEFUN_OUTPUT_DIR environment variable, if set;
  3. else "/output".

The output directory is created if it does not exist yet; it is never
deleted or emptied.
"""
import os
import shutil
import sys

ENTRY_NAME = "entry.png"


def output_dir():
    """Return the output directory (data only: argv / env / default)."""
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY_NAME)
    if not os.path.isfile(src):
        raise SystemExit("missing %s next to %s" % (ENTRY_NAME, __file__))
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, ENTRY_NAME)
    shutil.copyfile(src, dest)
    # Cheap integrity check: the copy must be the same size as the source.
    if os.path.getsize(dest) != os.path.getsize(src):
        raise SystemExit("copy incomplete: %s" % dest)
    print("wrote", dest)


if __name__ == "__main__":
    main()

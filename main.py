#!/usr/bin/env python3
"""news-image-20261127 entry point (pure Python standard library).

Copies the pre-rendered front page (news-frontpage.png, sitting next to
this script) to the output location. The scoring harness sets
$MAKEFUN_OUTPUT_DIR; when it is unset, output.png next to this script
is written instead. The source image is located via __file__, never via
a relative path, so the script works from any working directory.
"""
import os
import shutil

SRC_NAME = "news-frontpage.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SRC_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        dst = os.path.join(out_dir, "entry.png")
    else:
        dst = os.path.join(here, "output.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)


if __name__ == "__main__":
    main()

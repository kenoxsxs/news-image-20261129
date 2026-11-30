# main.py — news-image-20261129 "Sunday 29 November 2026" (draft v1)
# Pure-stdlib copier: copies the pre-rendered entry.png byte-for-byte into
# the grader output directory. Never imports draw.py or Pillow.
# The image is rendered locally by draw.py (Pillow + real TrueType fonts);
# this file only ships the finished PNG, so the sandbox run is
# deterministic: two runs produce byte-identical output.
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    size = os.path.getsize(dst)
    src_size = os.path.getsize(SRC)
    if size != src_size:
        print("ERROR: copied size %d != source size %d" % (size, src_size),
              file=sys.stderr)
        return 1
    print("copied entry.png -> %s (%d bytes)" % (dst, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())

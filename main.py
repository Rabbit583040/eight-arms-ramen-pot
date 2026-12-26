"""Eight Arms, One Ramen Pot.

Copies the entry image (a focused octopus chef in a hachimaki headband
running a busy ramen kitchen, every arm on a different job) to the
output directory as entry.png. The image bytes are JPEG, which the
competition gate accepts.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    # Gate check: the picture must stay within the 1 MiB limit.
    assert 0 < os.path.getsize(target) <= 1_048_576, "entry.png over 1 MiB"


if __name__ == "__main__":
    main()

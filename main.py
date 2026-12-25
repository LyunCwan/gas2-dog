"""Copy the finished picture to the harness output.

The image (entry.png, 1024x1024) was made with an image model from a
prompt written for this bounty: a golden retriever sitting proudly in
exploded cushion fluff, one paw raised in a solemn oath of innocence,
fluff on its head like a wig. The joke must read in one look: proud
dog, ruined cushion, transparently innocent face.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    # entry.png sits beside this program in the repository.
    source = Path(__file__).resolve().parent / "entry.png"
    assert source.stat().st_size <= 1_048_576
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()

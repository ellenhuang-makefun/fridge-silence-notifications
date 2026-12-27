"""Print the fridge complaint and write it to the output directory."""

import os
from pathlib import Path


PARTS = [
    "You put your phone in me at 11 p.m. ",
    "to stop doomscrolling, ",
    "then opened me eleven times ",
    "to check if silence ",
    "had notifications.",
]


def entry_text():
    return "".join(PARTS)


def output_dir():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    text = entry_text()
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()


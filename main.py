"""Writes the dog's one-line Yelp review of living with its human.

The review is a single line of 184 characters: four stars, because the
belly rubs are elite and the key-jingling is not.
"""

import os

REVIEW = (
    "★★★★☆ Staff spells W-A-L-K like I'm illiterate, then acts betrayed "
    "when I fetch my own leash; belly rubs are elite, but the fake "
    "key-jingle before sitting back down is emotional fraud."
)


def main() -> None:
    # Honour the scorer's output directory; fall back to the cwd locally.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()

"""Write the houseplant's one-line review to /output/entry.txt.

The line is a fixed, hand-written string: the review a houseplant would
give its caretaker, in the plant's own voice -- honest about the watering,
the light and the neglect. Standard library only; no input is read and no
network is used.
"""

import os

LINE = (
    "You water me when you remember, which is never \u2014 "
    "then drown me in guilt and tap water. "
    "I've survived on spite and one good sunbeam since March."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the line, nothing more.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

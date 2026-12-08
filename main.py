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
    # Gate: the bounty requires /output/entry.txt to hold 1-199 chars.
    # Fail loudly instead of writing an out-of-range file.
    if not LINE or len(LINE) > 199:
        raise SystemExit(f"entry line is {len(LINE)} chars; must be 1-199")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the line, nothing more.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

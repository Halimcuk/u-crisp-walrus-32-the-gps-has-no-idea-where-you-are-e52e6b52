# main.py — writes one GPS-voice joke line to /output/entry.txt.
#
# The line is a single spoken sentence from a navigation unit that is
# cheerfully confident it has delivered the driver to exactly the right
# place, even though the "destination" is plainly a cornfield. The output
# is fixed, so every run writes the same line.

import os

JOKE = (
    "You have arrived at your destination: a cornfield. "
    "Please enjoy the cornfield. "
    "You chose this route, and I am very proud of us."
)

OUTPUT_DIR = os.environ.get("GPS_JOKE_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()

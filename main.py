"""One-Star Earth: An Alien's Verdict.

Writes a single one-star review of planet Earth, filed by a
disappointed alien tourist, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only. The text is fixed, so two runs produce
byte-identical output.
"""

import os

REVIEW = (
    "One star: the locals queue for hours in metal boxes that do not "
    "move, the weather changed four times before breakfast, and the "
    "Wi-Fi only works in one corner of the lobby. Would not orbit again."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()

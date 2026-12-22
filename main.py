"""One line: the Christmas tree's complaint on Christmas morning.

Second editing pass: draft verb "kept the leaning star" -> "propped
the leaning star" (physical tree labour, sharper); kept the
contraction "I've" for tired spoken voice. Final line is 165
characters (gate 1-200). Winner candidate 25, see CANDIDATES.md.
"""
import os

ENTRY = (
    "Since Dec 1 I've held Grandma's heavy angel, blinked through hot "
    "lights, and propped the leaning star; at 6 a.m. the kids thanked "
    "Santa, who never got past the roof."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

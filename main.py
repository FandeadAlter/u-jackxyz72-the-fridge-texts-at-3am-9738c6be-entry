"""The Fridge Texts at 3AM: write the one line the fridge texts its owner."""

import os

LINE = (
    "Saw you finish your roommate's ice cream straight from the tub. "
    "Defrost me and I never saw a thing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

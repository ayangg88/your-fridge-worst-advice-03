"""Your Fridge's Worst Advice — make.fun entry.

The fridge means well: it leaves the door open so the cheese can
breathe, because fresh air is the cheapest therapy there is.
"""

import os

LINE = (
    "I left the fridge door open on purpose because the cheese was "
    "feeling suffocated, and honestly fresh air is the cheapest "
    "therapy there is."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

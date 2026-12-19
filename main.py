"""Umbrella excuse entry.

In the umbrella's own voice, one line: retired to a taxi
after the third upside-down puddle, having seen things.
"""

import os

LINE = (
    "I didn't vanish — I retired to a taxi after you left me "
    "upside down in a puddle for the third time. I have seen "
    "things. Mostly rain, viewed from underneath."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

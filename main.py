"""One line about typing dots that vanish, for make.fun.

The joke: a full minute of typing that produces nothing, answered
by quietly un-setting a table for two. The second plate is the
small, lived-in detail; dinner itself turns out to have been
only a draft, just like the message that never arrived.
"""

import os

LINE = (
    "A full minute of typing dots, then nothing — so I put "
    "the second plate back; dinner for two was apparently "
    "just a draft too."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

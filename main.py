"""Write a game character's one-line Yelp review of its player.

At most 199 characters, star-rating energy, naming the concrete
habits: same death, hoarded potions, AFK abandonment, hitbox blame.
Revised after a first run to end on the hitbox accusation.
"""

import os

LINE = (
    "★☆☆☆☆ — Died to the same spike pit 14 times, looted 200 "
    "potions he'll never drink, left me AFK in a swamp through "
    "dinner, then blamed my hitbox."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def main() -> None:
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()

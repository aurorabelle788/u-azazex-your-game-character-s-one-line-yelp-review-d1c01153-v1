"""One-line Yelp review by a game character rating the player.

Writes a single line (at most 199 characters) to /output/entry.txt,
or to $OUTPUT_PATH when that environment variable is set.
"""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 Legendary hero, allegedly. He saves "
    "before every conversation, reloads until I'm charming, then calls "
    "ME indecisive. The innkeeper's met me nine times; she calls it fate."
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

"""Write the one-line recipe entry for the make.fun competition."""

import os

ENTRY = (
    "2 sweet potatoes, 2T white miso, 3T butter: roast halves cut-side "
    "down at 425F 40 min to jammy; spread miso butter, broil 2 min, "
    "blistered salty-sweet lacquer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

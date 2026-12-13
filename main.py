#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — write one home recipe line."""

LINE = (
    "Pepes mackerel: bury it under 30 lemon-basil leaves and 8 bird's-eye "
    "chillies, steam 25 min, then char the banana leaf 2 min a side till "
    "sweet smoke lures neighbours to knock."
)


def main() -> None:
    text = LINE + "\n"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()

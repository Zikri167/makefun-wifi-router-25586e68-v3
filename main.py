#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses."""

ENTRY = (
    "Every Sunday I fake a red light so you'll unplug me, hold me, "
    "and dust my shelf, where I watch this family ignore each other "
    "at full signal."
)


def main() -> None:
    text = ENTRY + "\n"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()

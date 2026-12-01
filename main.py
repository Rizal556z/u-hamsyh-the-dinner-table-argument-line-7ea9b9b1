#!/usr/bin/env python3
"""The Dinner Table Argument Line — writes a single unpopular food opinion
to /output/entry.txt.

Pure Python standard library, no network. The line is one sharp, original
sentence: salting food before tasting it is a pre-emptive complaint against
the cook — a habit everyone at the table has a stake in.
"""

import os

LINE = "The person who salts their food before tasting it isn't seasoning dinner, they're filing a complaint against the cook in advance."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

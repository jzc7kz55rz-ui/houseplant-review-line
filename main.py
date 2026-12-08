"""Houseplant review: write the plant's one-line review to /output/entry.txt for the judge."""

import os

LINE = "Two stars: waters me like a rumor, moves me for 'better light' weekly, and talks to me only when the Wi-Fi is down. The sun, at least, shows up on time."
LIMIT = 199


def entry_text():
    line = LINE.strip()
    assert 1 <= len(line) <= LIMIT
    return line


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(entry_text())


def main():
    try:
        write_entry()
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as out:
            out.write(entry_text())


if __name__ == "__main__":
    main()

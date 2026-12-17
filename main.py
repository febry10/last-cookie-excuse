"""Last Cookie Excuse: A One-Line Comedy Bout.

Writes one funny one-line excuse for eating the last Christmas cookie
to /output/entry.txt. Python 3.13, standard library only, no network.
"""

import os

LINE = "I ate the last cookie because leaving one would have been rude to the other eleven."


def main():
    # Validation guard: the gate requires UTF-8 text of 1-120 characters,
    # a single line, and not whitespace-only.
    text = LINE.strip()
    if not text or len(text) > 120 or "\n" in text:
        raise ValueError("excuse line fails the gate (empty, >120 chars, or multiline)")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

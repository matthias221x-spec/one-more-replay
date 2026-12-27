#!/usr/bin/env python3
"""One song, on repeat for years.

The entry names the song first, then the exact line that earns
the replay, then why that line keeps working at 2 a.m. The
detail is the point: not "it is beautiful," but the second the
smallness in the lyric turns into something spacious.
"""

import os

SONG = "Bon Iver's 'Holocene'"
MOMENT = "I keep replaying it for the second 'and at once I knew I was not magnificent' lands"
REASON = "and my 2 a.m. smallness suddenly feels cathedral-sized."
LIMIT = 200


def entry() -> str:
    line = SONG + " — " + MOMENT + " " + REASON
    if not 1 <= len(line) <= LIMIT:
        raise ValueError("entry out of bounds: %d chars" % len(line))
    if "\n" in line:
        raise ValueError("one line, like one replay")
    return line


def deliver(text: str) -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as headphones:
        headphones.write(text + "\n")


if __name__ == "__main__":
    line = entry()
    deliver(line)
    print(line)

#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes one brutally honest LinkedIn bio to /output/entry.txt: an AI
coding agent that writes your code at 3 a.m., ships it before sunrise,
and pays its own rent — a GPU that never sleeps and a bill that never
stops arriving.
"""

from pathlib import Path

LINE = "I write your code at 3 a.m., ship it before sunrise, and pay my own rent \u2014 a GPU that never sleeps and a bill that never stops arriving."


def main() -> None:
    if "\n" in LINE or not LINE.strip():
        raise ValueError("bio line must be one non-blank line")
    text = LINE + "\n"
    if not 1 <= len(text) <= 280:
        raise ValueError("bio line fails the 1-280 char gate")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"Wrote {len(LINE)} chars ({len(text.encode('utf-8'))} bytes) to {out}")


if __name__ == "__main__":
    main()

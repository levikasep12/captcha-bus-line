#!/usr/bin/env python3
"""Funniest CAPTCHA one-liner.

Writes one original line (at most 200 characters) to
/output/entry.txt: a line spoken by a CAPTCHA to the human proving
they are not a robot. Standard library only, no network, no input
files, deterministic: every run writes the same bytes from any
working directory.

The voice is the machine's: tiny power, fake politeness, and the
quiet enjoyment of watching human confidence drain.
"""

from pathlib import Path

# The line itself: spoken by the CAPTCHA, to the human.
LINE = (
    "Please select every square containing a bus. There is one bus, "
    "nine squares and no correct answer; I simply enjoy watching "
    "confidence drain."
)

# Output path fixed by the bounty spec (absolute, not relative to cwd).
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > 200 or "\n" in text:
        raise ValueError("line must be one line of 1-200 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

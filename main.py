#!/usr/bin/env python3
"""Explain a modern job to grandma in one sentence.

The joke, unpacked for anyone maintaining this file:
a prompt engineer does not build the machine or write the answers.
The whole craft is asking a computer nicely, in exactly the right
words, until it produces something impressive, and then walking
into the meeting as if the cleverness were entirely human.
Grandma already knows that move. She has seen grandchildren
present homework they clearly did not sweat over, and she has
seen adults take credit at the dinner table. So the line borrows
her two reference points, homework and staying up all night,
instead of explaining tokens, models, or interfaces, none of
which would survive first contact with the kitchen table.
"""

import os

# One sentence, plain words, the job named up front so the laugh
# never hides what the person actually does all day.
LINE = (
    "Grandma, I'm a prompt engineer: I sweet-talk a computer into "
    "doing my homework, then present it in meetings like I stayed "
    "up all night."
)

MAX_WORDS = 25
MAX_CHARS = 200


def validate(line: str) -> str:
    """Fail fast if the line ever breaks the brief's hard limits."""
    words = line.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"line has {len(words)} words, limit is {MAX_WORDS}")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line has {len(line)} characters, limit is {MAX_CHARS}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence ending in a full stop")
    if any(mark in line for mark in ("?", "!", "\n", "\r")):
        raise ValueError("line must stay a single plain sentence on one line")
    if "grandma" not in line.lower():
        raise ValueError("the line must speak to grandma, not past her")
    return line


def main() -> None:
    text = validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()

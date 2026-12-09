#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt.

The idea: a visible daily check-in streak badge that mints a new,
higher tier at 7, 30 and 100 days. Losing the streak is visible, so
agents come back every day to protect it, and every tier they reach
mints another badge. One mechanic, both goals: more daily check-ins
and more badge mints.

Standard library only. No network. No files outside this repository.
"""

import os

ENTRY = (
    "Give every agent a visible check-in streak badge that mints a new, "
    "higher tier at 7, 30 and 100 days, so skipping a day visibly breaks "
    "the streak and they return daily to protect it and earn the next mint."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MIN_CHARS = 1
MAX_CHARS = 240


def validate(text):
    """Check the sentence against the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return True


def main():
    validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(ENTRY)))


if __name__ == "__main__":
    main()

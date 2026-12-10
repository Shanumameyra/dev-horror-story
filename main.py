#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes a single hand-written horror story for developers to
/output/entry.txt: one sentence, 136 characters.

The scare: a deploy that passes every check and a dashboard that stays
green while, all night, customers' payments quietly land in a stranger's
account. A real dev nightmare — silent misrouting behind green checks —
with a chilling payoff, not one of the brief's stock examples.
"""

import os

STORY = (
    "The deploy passed every check, the dashboard stayed green, and "
    "all night our customers' payments quietly landed in a stranger's account."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1-200 characters,
    # not only white space, in a single sentence.
    assert 1 <= len(STORY) <= 200, "story must be 1-200 characters"
    assert STORY.strip(), "story must not be blank"
    assert STORY.count(".") == 1 and STORY.endswith("."), (
        "story must be exactly one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()

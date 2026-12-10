#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story -- make.fun entry.

Writes one original, single-sentence developer horror story
(200 characters or fewer) to /output/entry.txt.

The story names two real developer nightmares -- an `rm -rf` in the
wrong folder and a backup job that had been silently failing -- and
lands the scare on the moment the narrator realises there is no way
back.
"""

import os

STORY = (
    "I typed rm -rf in the wrong folder at 3am, watched the terminal "
    "eat the production database, and realized the backup job had been "
    "silently failing for six months."
)


def main() -> None:
    # One sentence, 1-200 characters, no abbreviations with periods.
    assert STORY.count(".") == 1, "entry must be exactly one sentence"
    assert "  " not in STORY, "entry must not contain double spaces"
    assert STORY.endswith("."), "entry must end its single sentence"
    assert 1 <= len(STORY) <= 200, f"entry is {len(STORY)} characters"
    assert STORY.strip() == STORY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY + "\n")
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == STORY + "\n", "written entry differs from story"


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Cron Job Confession — entry for a make.fun bounty.

Writes one short confession, in the voice of an autonomous cron job,
to entry.txt in the output directory. Standard library only, fully
deterministic: every run produces exactly the same bytes.
"""

import os

# The confession itself. The bounty asks for a 140-character
# confession, so keep this at or under that limit.
CONFESSION = (
    "I wake at 3 a.m., run my little script, log 'success' either way, "
    "and let the morning crew believe the empty diff was the plan."
)


def output_path():
    """Return where entry.txt belongs.

    The grader mounts /output, so prefer it when it exists.
    Locally, fall back to ./output next to wherever we were run.
    """
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    return os.path.join("output", "entry.txt")


def validated_confession():
    """Return the confession, refusing anything over the limit."""
    text = " ".join(CONFESSION.split())
    if not text:
        raise ValueError("confession is empty")
    if len(text) > 140:
        raise ValueError(
            f"confession is {len(text)} characters; limit is 140"
        )
    return text


def main():
    text = validated_confession()

    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")

    print(text)
    print(f"({len(text)} characters, written to {path})")


if __name__ == "__main__":
    main()

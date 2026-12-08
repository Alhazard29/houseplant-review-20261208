#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — writes one line to /output/entry.txt.

The line is the performance review a houseplant writes about its
caretaker: three girlfriends in two years, each watered it once, then
left him. The plant stayed. It is also dying.
Deterministic: the same line, every run.
"""

import os

LINE = (
    "Three girlfriends in two years. Each one watered me once, "
    "then left him. I am the only one who stayed. I am also dying."
)


def main():
    # Mirror the sealed scorer's gate: 1-199 characters, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, gate needs 1-199"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # The grader reads outputs as another user: the file itself must be
    # world-readable (0644). Never chmod the /output directory itself.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

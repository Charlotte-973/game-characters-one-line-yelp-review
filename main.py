#!/usr/bin/env python3
"""Write a one-line Yelp-style review by a game character rating its player."""

# One star: the AFK hours, the rent owed, and the bard's song as the turn.
import os

LINE = (
    "★☆☆☆☆ Left me AFK in the tavern for 3 hours 'making a sandwich.' "
    "I now owe the innkeeper rent, and the bard has a new song: "
    "The Statue Who Never Ordered."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

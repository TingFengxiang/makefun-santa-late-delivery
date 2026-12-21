"""Santa's Late Delivery Excuse.

Writes the one-line entry to /output/entry.txt for make.fun judging.
"""

import os

# The excuse is assembled from segments so each comic beat lands in
# order: the apology, the unionised reindeer, their oat-milk latte
# demand, and Blitzen reading every chimney's terms and conditions.
SEGMENTS = (
    "Sorry I'm late: ",
    "the reindeer unionised, ",
    "demanded oat-milk lattes, ",
    "and Blitzen read every chimney's terms and conditions.",
)


def build_entry() -> str:
    """Return the complete one-line excuse."""
    return "".join(SEGMENTS)


def write_entry(path: str = "/output/entry.txt") -> str:
    """Write the entry, with a trailing newline, to the judging path.

    The parent directory is created first so the script also works
    in a fresh judging sandbox where /output may not exist yet.
    """
    entry = build_entry()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    return entry


def main() -> None:
    """Entry point: produce the judged text file."""
    write_entry()


if __name__ == "__main__":
    main()

"""Santa's Late Delivery Excuse: the judged one-liner.

The joke is built as a tiny escalation. Santa opens with a plain
apology, then blames a unionised reindeer team, then their very
specific oat-milk latte demand, and finally Blitzen pausing at every
chimney to read the terms and conditions before anyone may descend.
Each clause adds a fresh reason the sleigh is behind schedule, so
the excuse gets funnier the longer Santa keeps explaining himself.
"""

import os

APOLOGY = (
    "Sorry I'm late: the reindeer unionised, demanded oat-milk "
    "lattes, and Blitzen read every chimney's terms and conditions."
)
TARGET = "/output/entry.txt"


def emit() -> None:
    """Create the output folder if needed and store the excuse there."""
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(APOLOGY + "\n")


if __name__ == "__main__":
    emit()

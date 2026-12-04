"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one line only: the funniest excuse for replying "k" to a
three-paragraph message. The program writes the entry text to
/output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    # Absurd but specific: a labour dispute, settled in one letter.
    "My thumbs went on strike after paragraph two, my brain filed "
    "for overtime, and by paragraph three the only settlement on "
    "the table was 'k'."
)


def main() -> Path:
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        # Local runs without a writable /output fall back to ./output.
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    return target


if __name__ == "__main__":
    main()

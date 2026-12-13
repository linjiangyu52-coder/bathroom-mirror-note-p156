"""Write the bathroom-mirror note to /output/entry.txt.

The competition gate accepts UTF-8 text of 1 to 140 characters, so the
note is checked against that limit (and kept to a single line) before
anything is written.
"""

import os
from pathlib import Path

NOTE = (
    "Whoever finished the toilet roll and left the cardboard tube as a "
    "souvenir: I know where you sleep — next to me. Tea's made, menace. x"
)

MAX_CHARACTERS = 140


def checked_note() -> str:
    note = NOTE.strip()
    if not 1 <= len(note) <= MAX_CHARACTERS:
        raise ValueError(f"note is {len(note)} characters, gate allows 1-140")
    if "\n" in note:
        raise ValueError("note must be a single line")
    return note


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(checked_note(), encoding="utf-8")


if __name__ == "__main__":
    main()

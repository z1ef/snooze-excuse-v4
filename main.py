#!/usr/bin/env python3
"""Snooze excuse entry for make.fun.

The joke treats the snooze button as a quick trip back
into a dream to collect a signature. In the dream the
boss has already agreed to a day off, so waking up too
soon would lose the only copy of that promise. Asking
the alarm for five extra minutes turns sleep itself
into urgent paperwork that cannot wait until morning.
"""

from pathlib import Path
import os
import sys

# Text that will land in entry.txt. Kept on one logical
# line in the output file, even though it is assembled
# here from readable fragments for editing.
FRAGMENTS = [
    "Five more minutes, please, alarm — ",
    "I just dreamed my boss, Mr. Alvarez, ",
    "gave me today off, and I need to go back ",
    "and get it in writing before he changes his mind.",
]
EXCUSE = "".join(FRAGMENTS)

CHAR_LIMIT = 200


def guard_text(value):
    """Check the excuse fits the one-line contest gate."""
    problems = []
    if value.strip() == "":
        problems.append("blank text")
    if len(value) > CHAR_LIMIT:
        problems.append("too long")
    if "\n" in value or "\r" in value:
        problems.append("contains a line break")
    for symbol in value:
        code = ord(symbol)
        if code < 32 or code == 127:
            problems.append("contains a control symbol")
            break
    if problems:
        raise SystemExit("invalid entry: " + ", ".join(problems))


def target_file():
    """Resolve where entry.txt should be written."""
    raw = os.getenv("MAKEFUN_OUTPUT_DIR", "")
    folder = Path(raw.strip()) if raw.strip() else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def run():
    guard_text(EXCUSE)
    payload = EXCUSE.encode("utf-8")
    destination = target_file()
    destination.write_bytes(payload)
    # Read back the file to confirm the on-disk bytes match.
    if destination.read_bytes() != payload:
        raise SystemExit("write verification failed")
    return 0


if __name__ == "__main__":
    sys.exit(run())

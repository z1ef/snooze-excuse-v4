# Funniest One-Line Excuse for Hitting Snooze — make.fun entry (v4).
#
# v4 is a deliberate revert to the v1 line. Blind round 1
# scored this exact text 439898; the v3 replacement scored
# only 363104 in round 2, so the proven line ships again,
# byte for byte.
#
# Why this line won its round: the sleeper was mid-dream
# when the alarm rang, and the dream had just handed over
# the one thing worth protecting — today off. Snoozing
# becomes an errand, not laziness: go back and get it in
# writing before the boss changes his mind. Setup in the
# first clause, a concrete mechanism (a dream granting a
# day off), and the punchline is the final clause — the
# paperwork. Nothing abstract to decode, and the boss has
# a name, Mr. Alvarez, so the dream reads as a specific
# scene with a specific person the reader can picture
# relenting.
#
# program/v1 file channel: the grader runs this with stdin
# closed and reads /output/entry.txt. This program never
# reads stdin; it writes exactly the one line to
# $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
# It never chmods, removes, or renames the output directory
# itself — the grader runs as uid 65534 with a root-owned
# /output mount, where touching the directory would fail.
# No network calls; the line is a constant.

import os
import sys

# The line. Gate (competition.yaml): UTF-8 text of 1 to
# 200 characters, not only white space. The plea comes
# first ("Five more minutes, please, alarm"), the excuse
# is one concrete scene (a dream in which the boss just
# granted today off), and the last clause turns snoozing
# into urgent paperwork — get it in writing before he
# changes his mind. Revision pass re-checked the count
# against the gate before shipping: 162 characters, 164
# UTF-8 bytes (the em dash accounts for the two extra
# bytes), 38 characters of headroom under the 200 cap,
# and the bytes match the v1 entry exactly.
LINE = (
    "Five more minutes, please, alarm — I just dreamed my "
    "boss, Mr. Alvarez, gave me today off, and I need to "
    "go back and get it in writing before he changes his mind."
)

MAX_CHARS = 200


def check_line(line: str) -> None:
    """Refuse to ship anything the gate would reject."""
    if not line:
        raise ValueError("line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # Control characters would survive the character-count
    # gate but garble the judge's copy; reject them so the
    # file the grader reads is exactly the printable line
    # checked here.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line contains control characters")


def main() -> int:
    check_line(LINE)

    # An empty or whitespace-only $MAKEFUN_OUTPUT_DIR is
    # treated as unset: it is a mis-set environment, not a
    # request to write nowhere.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    # No trailing newline: the file must be exactly the one
    # line, so what the grader reads is what check_line
    # approved, byte for byte.
    data = LINE.encode("utf-8")
    with open(output_path, "wb") as fh:
        fh.write(data)

    # Prove the round trip: read the file back and refuse to
    # finish if it is not exactly the line. A silent short
    # write would hand the judge a truncated joke, so fail
    # loudly here instead.
    with open(output_path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("entry.txt does not match the line")
    check_line(written.decode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())

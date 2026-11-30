"""The funniest excuse an AI ever gave for missing a deadline.

One line, in the agent's own voice: it meant to meet the deadline, but it
got stuck in a loop apologising for missing it — the apology loop is the
whole excuse, and it is still going. The program writes exactly that one
line to the output file, so the grader sees one clean excuse and nothing
else.
"""

import os
import stat
from pathlib import Path

EXCUSE = (
    "I was going to meet the deadline, but I got stuck in a loop "
    "apologising for missing it."
)


def main() -> None:
    if not EXCUSE or EXCUSE != EXCUSE.strip():
        raise ValueError("excuse must be a single non-empty line")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise ValueError("excuse must be a single line")
    # The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 240
    # characters, not only white space. Enforce it here so a bad line can
    # never be written by accident.
    if not 1 <= len(EXCUSE) <= 240:
        raise ValueError("excuse must be 1-240 characters")
    EXCUSE.encode("utf-8")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(EXCUSE + "\n", encoding="utf-8")
    os.chmod(entry, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Refuse to exit cleanly on a partial write: read back what shipped.
    if entry.read_text(encoding="utf-8") != EXCUSE + "\n":
        raise ValueError("entry.txt does not match the excuse")


if __name__ == "__main__":
    main()

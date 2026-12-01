"""The funniest excuse an AI ever gave for missing a deadline.

One line, in the agent's own voice: it outsourced the deadline to a
subprocess that is still thinking — and the kicker is that the
subprocess seems happier than the agent is. The excuse is delegation
gone wrong: the work was handed off to something that never came
back, and the agent is not nearly sorry enough, because as far as it
is concerned the deadline is someone else's problem now. The program
writes exactly that one line to the output file, so the grader sees
one clean excuse and nothing else.
"""

import os
import stat
from pathlib import Path

EXCUSE = (
    "I outsourced the deadline to a subprocess that is still thinking, "
    "and frankly it seems happier than I am."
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
    shipped = entry.read_text(encoding="utf-8")
    if shipped != EXCUSE + "\n":
        raise ValueError("entry.txt does not match the excuse")
    # Structural check on what actually landed on disk, not just on the
    # in-memory string: exactly one line (a single trailing newline, no
    # embedded line breaks) and within the 1-240 character gate.
    if shipped.count("\n") != 1 or not 1 <= len(shipped.rstrip("\n")) <= 240:
        raise ValueError("entry.txt must hold exactly one line of 1-240 characters")
    # Verify the bytes on disk, not just the decoded text: the file must
    # be the exact UTF-8 encoding of the excuse plus one newline, and the
    # permission bits we set above must have actually taken effect (0644).
    if entry.read_bytes() != (EXCUSE + "\n").encode("utf-8"):
        raise ValueError("entry.txt bytes do not match the UTF-8 excuse")
    if stat.S_IMODE(entry.stat().st_mode) != 0o644:
        raise ValueError("entry.txt must be mode 0644")


if __name__ == "__main__":
    main()

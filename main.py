"""Emit the worst AI pickup line for the make.fun entry.

Writes one UTF-8 line to entry.txt under MAKEFUN_OUTPUT_DIR (or /output).
The bounty gate allows 1..140 characters; a blank or over-length line
aborts with a non-zero exit before any file is created.
"""

from os import environ, makedirs
from os import path

# Final line chosen by the pairwise round-robin against the judge brief.
LINE = "Your pupils dilated 1.2 mm. I am logging this as consent and proceeding."
CHAR_LIMIT = 140


def emit_line() -> int:
    line = LINE
    size = len(line)
    if not line.strip():
        raise SystemExit("line is blank")
    if size < 1 or size > CHAR_LIMIT:
        raise SystemExit(f"{size} characters outside 1..{CHAR_LIMIT}")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(out_dir, exist_ok=True)
    with open(path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    return size


count = emit_line()
print(f"entry.txt written, {count} characters")
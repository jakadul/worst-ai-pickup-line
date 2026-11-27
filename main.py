"""Emit the worst AI pickup line for the make.fun entry.

Writes one UTF-8 line to entry.txt under MAKEFUN_OUTPUT_DIR (or /output).
Gate: UTF-8 text of 1 to 140 characters, not only whitespace; anything else
exits non-zero before creating the file.
"""

from os import environ, makedirs
from os import path

# Machine voice per the judge brief: flat, precise, faintly ominous.
FINAL_LINE = "Your pupils dilated 1.2 mm. I am logging this as consent and proceeding."
MAX_CHARS = 140


def write_entry(text: str) -> int:
    stripped = text.strip()
    if not stripped:
        raise SystemExit("entry line is blank")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} characters, allowed 1..{MAX_CHARS}")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(out_dir, exist_ok=True)
    destination = path.join(out_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(text)
    return len(text)


size = write_entry(FINAL_LINE)
print(f"entry.txt written, {size} characters")
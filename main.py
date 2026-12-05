"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt answering:
a year from today, will gold or Bitcoin be the better store of value,
and why? The gate requires 1 to 140 UTF-8 characters, not only
whitespace, so the entry is length-checked at runtime before writing.
"""

import os
import sys

MAX_CHARS = 140

ENTRY = (
    "Bitcoin: capped at 21 million, issuance halving while central "
    "banks print \u2014 better store of value a year out, if you can "
    "stomach swings."
)


def main() -> int:
    entry = ENTRY.strip()
    if not entry:
        print("error: entry is empty", file=sys.stderr)
        return 1
    # Gate: 1 to 140 characters, not only whitespace, single line.
    if len(entry) > MAX_CHARS:
        print(
            f"error: entry is {len(entry)} chars, over the {MAX_CHARS} "
            "char gate",
            file=sys.stderr,
        )
        return 1
    if len(entry) < 1:
        print("error: entry is below the 1-char gate", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    # Only chmod the file we created, never the output directory itself.
    os.chmod(path, 0o644)
    print(f"wrote {len(entry)}-char entry to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

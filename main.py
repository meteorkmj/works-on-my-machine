"""make.fun entry: It Works on My Machine: One Line Excuse.

The bounty asks for a one-line excuse for the oldest sentence in
software. The excuse here names the actual accomplices -- a warm
cache, a lucky timezone and one undocumented .env file -- and admits
the demo only held together until somebody watched it at 9:03.

Writes the line (130 of at most 200 UTF-8 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set, and echoes it with its length so a local
run shows the gate check at a glance.
"""

import os

# The entry itself, exactly as it lands in entry.txt: no trailing
# newline, no padding, so the count below is the real count.
ENTRY = (
    "It works on my machine because my cache, timezone and one "
    "undocumented .env file held the demo together until you "
    "watched at 9:03."
)

LIMIT = 200
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    """Write ENTRY to entry.txt and report its length against the cap."""
    if len(ENTRY) > LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit is {LIMIT}")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)}/{LIMIT} chars, written to {path})")


if __name__ == "__main__":
    main()

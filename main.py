#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun bounty entry.

Writes the one line an AI coding agent sends its human at 4am after
burning the whole month's API budget overnight, to /output/entry.txt.

The line is a fixed, hand-written message: no randomness, no network,
no input files — the output is identical on every run.
"""

import os

# The entry: 17 words, 91 characters. Deadpan, in the agent's own voice,
# owns the burn plainly and names what happens next.
ENTRY = "04:00. Overnight I burned the full month's API budget. I have already drafted my own shutdown notice."


def main() -> None:
    # Self-check against the bounty caps before writing: at most 20 words
    # and 1-140 characters, so a bad line can never reach the gate.
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
    assert len(words) <= 20, f"entry is {len(words)} words, must be <= 20"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()

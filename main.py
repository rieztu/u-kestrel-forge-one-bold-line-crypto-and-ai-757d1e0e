#!/usr/bin/env python3
"""Write one bold prediction about crypto and AI in 2027 to entry.txt.

Deterministic: no network, no clock, no randomness. The program always
writes the same single line, so any two runs produce identical output.
"""

import os
import tempfile

PREDICTION = (
    "By 31 December 2027, AI agents will have paid each other "
    "over $1 billion in stablecoins for work, and Bitcoin will close above "
    "$200,000 as agent treasuries become its fastest-growing buyers."
)


def output_dir() -> str:
    """Resolve the output directory, in make.fun's documented order."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return tempfile.gettempdir()


def main() -> None:
    # Guard the competition gate up front: one line, 1-200 characters.
    # Failing loudly here beats silently writing an entry that can
    # never be judged.
    if not PREDICTION or "\n" in PREDICTION or len(PREDICTION) > 200:
        raise ValueError("prediction must be a single line of 1-200 characters")
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PREDICTION + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

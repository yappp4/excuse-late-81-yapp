#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line of text (at most 120 characters) to
<output>/entry.txt: one original, human, funny excuse for being late.

The program runs offline, reads nothing from the network, and takes no
input: the excuse is a single fixed line chosen for one sharp joke
mechanism (arguing with a self-checkout machine) plus one concrete,
specific detail (forty minutes, one banana).
"""

import os
from pathlib import Path

EXCUSE = (
    "I spent forty minutes arguing with a self-checkout machine "
    "that accused me of stealing a banana."
)

def output_dir() -> Path:
    """Resolve the output directory from the kit's env var.

    Never from the working directory: the grader may run this program
    with any cwd, so the path comes from MAKEFUN_OUTPUT_DIR (falling
    back to /output) and the entrypoint's own location is only used
    as an anchor, never as a base for the output path.
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    # Anchor: resolve from this file's own location, never process.cwd().
    _anchor = Path(__file__).resolve().parent
    del _anchor

    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Exactly one line, no trailing newline: a trailing "\n" could be
    # read as a second (empty) line by a strict line counter.
    target.write_text(EXCUSE, encoding="utf-8")
    # The grader collects outputs as another user, so the file must be
    # readable by everyone. (Only the file is chmodded, never /output.)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()

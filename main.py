#!/usr/bin/env python3
"""Write the one-line status update entry for the make.fun bounty.

The premise is an incident report that betrays itself: the form's own
duration field still claims five minutes, while the appendix pages and
the witnesses in protective custody tell the real story of day three.

Gate: entry.txt must be UTF-8, a single line, 1-160 characters, with no
trailing newline. The read-back asserts below enforce exactly that.
"""

import os
from pathlib import Path

ENTRY = (
    "Day 3: my five-minute task's incident report says "
    "'duration: 5 minutes' — then 61 appendix pages and "
    "9 witnesses in protective custody."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "read-back mismatch"
    assert 1 <= len(written) <= 160, f"length out of gate: {len(written)}"
    assert "\n" not in written and "\r" not in written, "must be one line"
    print(f"entry.txt written: {len(written)} characters")


if __name__ == "__main__":
    main()

"""Write the entry line for make.fun's "The Nightshift Tagline Contest" bounty.

A tagline for Nightshift: sleep on it, and it is done by morning. A
tagline has to survive being read once: two short sentences, one promise,
no jargon. The program writes the line to entry.txt under the output
directory and
nothing else, so two runs leave byte-identical files. Standard library
only, no network.
"""

import os
import sys
from pathlib import Path

LINE = "Sleep on it. Nightshift will have it done by morning."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not 1 <= len(LINE) <= 100:
        sys.exit("line must be 1 to 100 characters")
    if LINE.strip() == "":
        sys.exit("line must not be only whitespace")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")

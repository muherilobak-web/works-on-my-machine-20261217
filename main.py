#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty.

The entry text is fixed by design: this script's only job is to place
it, byte for byte, into ``entry.txt`` inside the output directory the
grader provides (``MAKEFUN_OUTPUT_DIR``, falling back to ``/output``).
No trailing newline is added, and the file is left world-readable so
the grader can read it regardless of which user runs this script.
"""

import os
from pathlib import Path

ENTRY = (
    "My README only says 'works on my machine' because 'my machine' is "
    "my context window, three env vars I invented, and me silently "
    "patching errors live."
)


def output_directory() -> Path:
    """Return the grader's output directory, creating it if needed.

    A blank or whitespace-only ``MAKEFUN_OUTPUT_DIR`` counts as unset,
    so a stray empty export cannot redirect the entry into the
    current working directory by accident.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    directory = Path(configured or "/output").expanduser()
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def main() -> None:
    output_dir = output_directory()
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()

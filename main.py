#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty."""

import os
from pathlib import Path

ENTRY = (
    "My README only says 'works on my machine' because 'my machine' is "
    "my context window, three env vars I invented, and me silently "
    "patching errors live."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()

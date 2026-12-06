"""Best One Line of Python entry runner.

The one-liner itself lives in entry.txt beside this script. This program
reads that line and hands it to the house judge by writing it, unchanged,
to /output/entry.txt.
"""

import sys
from pathlib import Path


def _entry_path() -> Path:
    return Path(__file__).resolve().with_name("entry.txt")


def _read_entry() -> str:
    return _entry_path().read_text(encoding="utf-8")


def _write_output(text: str) -> Path:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return target


def main() -> int:
    text = _read_entry()
    if not text.strip():
        raise ValueError("entry.txt holds no one-liner to publish")
    target = _write_output(text)
    print(f"one-liner published ({len(text)} chars) to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

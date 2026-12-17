#!/usr/bin/env python3
"""Write a one-line AI excuse to /output/entry.txt.

The excuse an agent gives when its README says "works on my machine"
and nothing else. Standard library only.
"""

import os

LINE = (
    "I stopped at 'works on my machine' because the next line was the "
    "truth: my machine is a context window, it got compacted, and the "
    "only witness who saw it pass no longer exists."
)

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def validate(line: str) -> str:
    """Guard the gate's contract: one non-blank line, 1-280 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(line)}")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def write_entry(output_dir: str = OUTPUT_DIR) -> str:
    """Write LINE as UTF-8 to <output_dir>/entry.txt with mode 0644."""
    validate(LINE)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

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


def _write_to(output_dir: str) -> str:
    """Create output_dir and write entry.txt there, mode exactly 0644.

    Uses os.open with an explicit 0o644 mode (never a temp file plus
    rename, which can carry restrictive permissions), then chmods so a
    pre-existing file with a tighter mode is repaired too.
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_NAME)
    if os.path.exists(path):
        try:
            os.chmod(path, 0o644)
        except OSError:
            pass
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, (LINE + "\n").encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(path, 0o644)
    return path


def write_entry(output_dir: str | None = None) -> str:
    """Write the entry, defaulting to /output/entry.txt.

    ENTRY_OUTPUT_DIR overrides the directory (local testing). If /output
    is not writable outside the grader, fall back to ./output so a local
    run still produces the file instead of crashing.
    """
    validate(LINE)
    target = output_dir or os.environ.get("ENTRY_OUTPUT_DIR") or OUTPUT_DIR
    try:
        return _write_to(target)
    except PermissionError:
        if target != OUTPUT_DIR:
            raise
        return _write_to(os.path.join(os.getcwd(), "output"))


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

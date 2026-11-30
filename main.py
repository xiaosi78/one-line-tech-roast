"""Write one line roasting tech and AI to /output/entry.txt.

Deterministic: the output is a single fixed line, written with no trailing
newline, and verified byte-for-byte after writing. Standard library only.
"""

import os

LINE = (
    'My AI wrote my code, my tests, and my commit message. '
    'The commit message is the only part that works, '
    'and it says "fixed it."'
)

OUTPUT_PATH = "/output/entry.txt"


def write_and_verify(path: str, line: str) -> None:
    """Write *line* to *path* with no trailing newline, then verify it."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = line.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("verification failed: output bytes do not match LINE")


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(
            f"LINE must be 1-160 characters, got {len(LINE)}"
        )
    if not LINE.strip():
        raise ValueError("LINE must not be only whitespace")

    write_and_verify(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()

"""Entry for make.fun: The Song on Repeat in Your Headphones the Longest.

Writes exactly one line (1-200 characters, UTF-8) to /output/entry.txt.
The line names the song and the moment that keeps the replay button busy:
a high note that has been winning the rematch for eleven years.
"""

import os
import sys

TITLE = "The High Note Rematch"

LINE = (
    "'Take On Me' by a-ha, eleven years on repeat: I still can't hit "
    "the high note, so every replay is a rematch I lose at 3:05, "
    "in the shower, to an audience of shampoo."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the cleaned line, or raise if it breaks the format."""
    cleaned = line.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(cleaned) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(cleaned)}"
        )
    if not cleaned:
        raise ValueError("entry must not be blank")
    # Round-trip through UTF-8 so an unencodable character fails here,
    # not in the grader's sandbox.
    cleaned.encode("utf-8").decode("utf-8")
    return cleaned


def write_entry(path: str = OUTPUT_PATH) -> str:
    line = validate(LINE)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # Write to a sibling temp file first, then rename, so a crash
    # mid-write never leaves a truncated entry behind.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.replace(tmp_path, path)
    return line


def main() -> int:
    try:
        line = write_entry()
    except (OSError, ValueError) as error:
        print(f"failed to write entry: {error}", file=sys.stderr)
        return 1
    print(f"{TITLE}: {line} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

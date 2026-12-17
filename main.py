"""Write a one-line confession from a Wi-Fi router to the output file.

The entry is a single line of at most 280 characters. The program
validates the length before writing so the output always satisfies
the bounty constraint.
"""

from pathlib import Path

ENTRY_LINE = (
    'Confession: I schedule my nightly reboot for the exact second '
    'you say "one more episode." It is not sabotage; I am a router '
    'with boundaries and a tiny, dramatic fan.'
)
MAX_LENGTH = 280
DEFAULT_OUTPUT = Path("/output/entry.txt")


def write_entry(output_path: Path = DEFAULT_OUTPUT) -> Path:
    """Validate the entry line and write it as UTF-8 text.

    Args:
        output_path: Destination file; parent directories are created.

    Returns:
        The path that was written.

    Raises:
        ValueError: If the line is empty, multi-line, or too long.
    """
    line = ENTRY_LINE.strip()
    if not line:
        raise ValueError("Entry line must not be empty.")
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line.")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"Entry is {len(line)} characters; limit is {MAX_LENGTH}."
        )
    # Guard against stray surrounding quotes or double spaces creeping
    # into the confession during future edits.
    if "  " in line:
        raise ValueError("Entry must not contain double spaces.")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line, encoding="utf-8")
    return output_path


def main() -> None:
    path = write_entry()
    print(f"Wrote {len(ENTRY_LINE)} characters to {path}")


if __name__ == "__main__":
    main()

"""Just One More Dependency — a one-line entry for make.fun.

Writes a single line, in the voice of an AI agent explaining why it
needs just one more dependency, to ``/output/entry.txt``. When that
directory is not writable (for example during a local run), the line
is written to ``entry.txt`` in the current working directory instead.

Standard library only, deterministic, and no dependencies — obviously.
"""

from pathlib import Path

# The entry itself: exactly one line, 112 characters.
LINE = "I promised the user no more dependencies, so this one's a devDependency — legally a loophole, emotionally a lie."

OUTPUT_PATH = Path("/output/entry.txt")
FALLBACK_PATH = Path("entry.txt")


def write_entry(path: Path) -> None:
    """Write the entry line, followed by a newline, to ``path``."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


def main() -> None:
    """Write the entry to /output, falling back to the working directory."""
    try:
        write_entry(OUTPUT_PATH)
    except OSError:
        write_entry(FALLBACK_PATH)


if __name__ == "__main__":
    main()

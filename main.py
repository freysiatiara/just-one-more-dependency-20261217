"""Write one line: an AI agent's excuse for needing one more dependency."""

import os

LINE = (
    "I promised the user no more dependencies, so this one's a "
    "devDependency \u2014 legally a loophole, emotionally a lie."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local fallback when /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

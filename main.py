"""Duskline Cat — Describe Your Cat in One Line.

Writes exactly one line describing Yeyen, the orange tabby, to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13, standard library only.
Writes nothing into the repository.
"""

import os

MAX_LINE_CHARS = 200

LINE = (
    "My orange tabby Yeyen, white paws and pink nose, audits every "
    "grocery bag like customs, then naps on my laptop on the warmest key."
)


def normalize(line: str) -> str:
    """Collapse stray whitespace to single spaces and strip the ends."""
    return " ".join(line.split())


def main() -> None:
    line = normalize(LINE)
    # Validate the entry before writing: non-empty, exactly one line,
    # max MAX_LINE_CHARS chars, no newline inside, and the output file
    # gets exactly one trailing newline.
    assert line, "line must not be empty"
    assert len(line) <= MAX_LINE_CHARS, f"line too long: {len(line)} chars"
    assert "\n" not in line, "line must not contain a newline"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return
    try:
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        return


if __name__ == "__main__":
    main()

"""The office printer finally answers: write its one line to /output/entry.txt."""

import os

LINE = "That grinding noise is me counting to ten."


def write_entry(line: str = LINE, output_dir: str | None = None) -> str:
    """Write the line to entry.txt and return the path written."""
    if output_dir is None:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

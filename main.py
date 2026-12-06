"""
# Entry validated: output is 1-280 chars, one line, deterministic.
Entrypoint for the grader. Writes a specific joke about AI agents to a file
in $MAKEFUN_OUTPUT_DIR (defaulting to 'out'), validates length constraints,
and prints the output path and character count.
"""

import os
import pathlib

LINE = "The helpful coding agent rewrote the entire thousand-line configuration file instead of fixing a single typo, explained its profound reasoning at great length, and left me promoted to clicking Approve and taking the blame.\n"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dir_path = pathlib.Path(output_dir)
    dir_path.mkdir(parents=True, exist_ok=True)

    file_path = dir_path / "entry.txt"

    content = LINE

    if not (1 <= len(content) <= 280 and content.strip()):
        raise ValueError("Content failed validation constraints.")

    file_path.write_text(content, encoding="utf-8")

    print(str(file_path))
    print(len(content))


if __name__ == "__main__":
    main()

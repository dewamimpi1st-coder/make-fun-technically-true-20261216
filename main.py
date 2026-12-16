"""Write a one-line, technically true excuse for being late.

Deterministic, standard library only. The excuse is written to
``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (default ``/output``).
"""

import os

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"

# The whole entry: a genuine excuse whose claim is literally true --
# the password was correct every time, only its case was wrong.
EXCUSE = (
    "Sorry I'm late — I typed my laptop password correctly six times "
    "before noticing Caps Lock was on, so I was locked out by correct "
    "information in the wrong case."
)


def output_path() -> str:
    """Return the path of the entry file, creating its directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, ENTRY_FILENAME)


def main() -> None:
    with open(output_path(), "w", encoding="utf-8") as entry_file:
        entry_file.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

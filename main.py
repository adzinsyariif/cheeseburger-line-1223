"""Write a one-line McDonald's-style cheeseburger recipe to entry.txt.

The output directory comes from MAKEFUN_OUTPUT_DIR (default: /output),
so the script works from any current working directory.
"""

import os
from pathlib import Path

MAX_CHARS = 160
OUTPUT_FILENAME = "entry.txt"
# Ingredients that must survive any future edit of the recipe line.
REQUIRED_WORDS = (
    "bun", "beef", "patty", "american", "cheese",
    "pickles", "onion", "ketchup", "mustard",
)

# Classic build order: toast, sear, melt, dress, then wrap to steam-melt.
LINE = (
    "Toast soft bun; smash-sear 45g thin beef patty lacy-crisp, salt+pepper, flip, "
    "melt American cheese, 2 pickles, 1tsp diced onion, "
    "ketchup+mustard dots; wrap 60s."
)


def validate(line: str) -> None:
    """Raise ValueError if the recipe breaks the one-line contract.

    Explicit checks (not assert) so validation still runs under
    ``python -O``, where assert statements are stripped.
    """
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("line must be a single line without outer whitespace")
    lowered = line.lower()
    missing = [word for word in REQUIRED_WORDS if word not in lowered]
    if missing:
        raise ValueError(f"line is missing required words: {', '.join(missing)}")


def output_path() -> Path:
    """Resolve the entry.txt path, honouring MAKEFUN_OUTPUT_DIR."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw or "/output") / OUTPUT_FILENAME


def main() -> None:
    validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Exactly one trailing newline: one line of text, POSIX-friendly.
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()

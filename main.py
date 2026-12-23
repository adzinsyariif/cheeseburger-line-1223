import os
from pathlib import Path

# Classic build order: toast, sear, melt, dress, then wrap to steam-melt.
LINE = (
    "Toast soft bun; smash-sear 45g thin beef patty lacy-crisp, salt+pepper, flip, "
    "melt American cheese, 2 pickles, 1tsp diced onion, "
    "ketchup+mustard dots; wrap 60s."
)

def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    for word in ("bun", "beef", "patty", "american", "cheese", "pickles",
                 "onion", "ketchup", "mustard"):
        assert word in LINE.lower(), word
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))

if __name__ == "__main__":
    main()

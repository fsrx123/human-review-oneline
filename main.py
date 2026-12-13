"""Entry for make.fun: Funniest One-Line Review of Being Human Wins.

Writes the one-line review to entry.txt (and nothing else) in the
directory named by MAKEFUN_OUTPUT_DIR, or ./output by default.
"""

import os
from pathlib import Path

ENTRY = (
    "Battery drains by 3 p.m., knees announce rain before the forecast "
    "does, and the manual is just other confused units — ★★☆☆☆"
)


def check(entry: str) -> None:
    """Enforce the gate: one non-empty line, <=25 words, star rating last."""
    assert entry.strip(), "entry must be non-empty"
    assert entry == entry.strip(), "entry must have no surrounding whitespace"
    assert "\n" not in entry, "entry must be a single line"
    words = entry.split()
    assert len(words) <= 25, f"entry has {len(words)} words, limit is 25"
    assert entry.endswith("★★☆☆☆"), "entry must close with its star rating"


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Exact entry text only: no trailing newline, no other files.
    (out_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()

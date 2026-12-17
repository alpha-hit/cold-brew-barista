#!/usr/bin/env python3
"""Write one cold brew concentrate recipe (<=180 chars) to the output dir.

Three original candidates drafted in-session:
1. "100g coarse coffee (sea-salt grind) + 500g cold filtered water (1:5) in
   jar; stir, lid, 16h room temp. Filter, never squeeze. Dilute 1:2 with
   water/ice; pinch salt kills bitterness."
   Rejected: 181 chars (over cap) and no explicit "steep" verb.
2. "Weigh 80g coarse coffee, add 560g cold water (1:7), stir 10s, steep 18h
   in fridge. Strain through paper, don't press grounds. Serve 1:1 with
   water over ice; add 1g salt."
   Rejected: 1:7 is a weak concentrate and fridge steep reads generic;
   the salt amount sounds like seasoning, not a pro secret.
3. "3-min setup: 100g coarse coffee (sea-salt grind) + 500g cold water
   (1:5); stir, lid, steep 16h. Paper-filter, never squeeze. Dilute 1:2
   ice water; pinch salt, no bitter bite."
   Chosen: the 3-minute hook matches the bounty title, every number is
   exact (100g/500g, 1:5, 16h, 1:2), the grind cue is visual, and the
   never-squeeze plus pinch-of-salt secret targets bitterness twice.
"""
import os
from pathlib import Path

RECIPE = (
    "3-min setup: 100g coarse coffee (sea-salt grind) + 500g cold water "
    "(1:5); stir, lid, steep 16h. Paper-filter, never squeeze. "
    "Dilute 1:2 ice water; pinch salt, no bitter bite."
)


def check_recipe(text: str) -> None:
    # Gate: 1..180 UTF-8 characters, and every brief element present.
    assert 1 <= len(text) <= 180, len(text)
    for token in ("100g", "500g", "(1:5)", "grind", "steep 16h", "1:2", "salt"):
        assert token in text, token


def main() -> None:
    check_recipe(RECIPE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path.cwd() / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()

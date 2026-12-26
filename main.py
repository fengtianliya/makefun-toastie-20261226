"""Offline entry for u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b."""
import os
from pathlib import Path

LINE = "Sandwich 2 oz grated sharp cheddar between 2 slices of sourdough, spread 1 tsp mayo on each outer face, press 1 tbsp grated Parmesan into each and fry in a dry skillet on low for 4 min per side."


def main():
    if not 1 <= len(LINE) <= 200 or not LINE.isprintable() or LINE.strip() != LINE:
        raise ValueError("Expected one printable line of at most 200 characters")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("Expected one sentence")
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()

"""A tiny witness statement from the coldest seat in the kitchen."""

import os
from pathlib import Path


# The bulb gets one breath before the door swings shut.
# Every clause earns its keep: dessert, excuse, scapegoat, spoon.
TESTIMONY = (
    "3 a.m.: I lit his sister's labelled tiramisu as he ate from the tub, "
    "mumbling 'expires tomorrow-ish'; breakfast blames the cat, "
    "who can't work a spoon."
)
CEILING = 160


def deliver() -> None:
    if len(TESTIMONY) > CEILING:
        raise ValueError(f"testimony runs {len(TESTIMONY)} chars, over {CEILING}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(TESTIMONY, encoding="utf-8")


if __name__ == "__main__":
    deliver()

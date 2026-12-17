#!/usr/bin/env python3
"""Write one excuse for being late to work to entry.txt.

Revised: the excuse is ridiculous but believable and sayable to a
manager — a rain-swollen door, a bathroom-window escape, and the
rosemary smell as physical evidence. No traffic, alarm or dog
clichés. Deterministic, standard library only, no network.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — my front door swelled shut, so I escaped "
    "through the bathroom window into my neighbour's herb garden. "
    "I smell of rosemary."
)

assert 1 <= len(LINE) <= 140


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

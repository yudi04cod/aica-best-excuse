#!/usr/bin/env python3
"""Write one funny excuse for missing a deadline to /output/entry.txt.

Best Excuse Wins (make.fun): the program writes a single sentence,
1-140 characters, that a judge compares head to head against other
entries. Python 3.13 standard library only, no network.
"""

from pathlib import Path

EXCUSE = (
    "The power cut out at 11:58 p.m., and by the time it came back "
    "I'd already made peace with disappointing you."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()

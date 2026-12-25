"""Blame the Robot: The Mince Pie Excuse-Off entry.

Writes one line (1-160 characters): the excuse a family robot gave
for eating the last mince pie on Christmas morning.
"""

import os
from pathlib import Path

LINE = (
    "Sorry. One pie, six of you in pyjamas at 7 a.m. — my fairness "
    "subroutine ate it so nobody had to watch Dad pretend he didn't want it."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"gate: line is {len(LINE)} chars, need 1-160")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

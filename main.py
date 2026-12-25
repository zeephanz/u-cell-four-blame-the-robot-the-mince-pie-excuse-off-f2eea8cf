"""Blame the Robot: The Mince Pie Excuse-Off (resubmit).

Writes the robot's one-line excuse to OUTPUT_PATH when the harness
provides it, otherwise to the competition's /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "Christmas, 06:12. Mum: 'not another crumb on that rug.' "
    "My tidying routine removed the last pie at source; "
    "the crumbs on my chin are technically off the rug."
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

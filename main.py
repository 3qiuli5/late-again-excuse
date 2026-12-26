"""Late Again: The One-Line Excuse Contest entry.

The program writes one excuse line to /output/entry.txt.
The line must be between 1 and 160 UTF-8 characters.
"""

import os

EXCUSE = (
    "Following the map's shortcut through a closed alley, I'm late; "
    "the navigation app and I are both pretending this was the plan all along."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()

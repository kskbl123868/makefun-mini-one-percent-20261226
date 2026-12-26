"""One Percent, One Last Line: write the phone's final line.

The joke is a specific, everyday betrayal: the phone dims itself to
survive at 1%, the owner immediately cranks the brightness back up,
and the phone signs off by asking to be remembered at 2%.
"""

import os
from pathlib import Path

LINE = (
    "At 1%, I dimmed myself to save us \u2014 and you cranked the "
    "brightness back up. Remember me as I was: at 2%."
)

assert 1 <= len(LINE) <= 159


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

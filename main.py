"""One excuse for being late, built to be said out loud.

Traffic and alarms are the two excuses everyone has already heard, so
the line keeps the alarm but changes the relationship: it was not
ignored, it was negotiated with, and it won on a technicality. The
snooze button having the better lawyer is the surprise, and it lands
in the last three words where a spoken joke wants its punch.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my alarm went off on time, I tried to negotiate, "
    "and it turns out the snooze button has a better lawyer."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 160:
        raise ValueError(f"excuse is {len(EXCUSE)} characters, gate is 1-160")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

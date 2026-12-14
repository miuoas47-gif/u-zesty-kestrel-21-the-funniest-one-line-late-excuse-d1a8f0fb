#!/usr/bin/env python3
"""Write the funniest one-line late excuse to entry.txt.

Joke construction: the setup is a real, universal moment — sitting on the
bed just to put your shoes on, the exact point where a punctual morning
quietly dies. The twist reframes the bed as a negotiator making a
"counteroffer" to stay, so the speaker sounds less lazy than out-bargained.
The funny beat lands on the final word, and the whole line is something
you could actually say, deadpan, to a boss, a friend, or a date.
"""

import os
from pathlib import Path

EXCUSE = "Sorry I'm late — I sat on my bed to put my shoes on and it made a convincing counteroffer."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

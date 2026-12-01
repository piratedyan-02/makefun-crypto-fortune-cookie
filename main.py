#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Write a 1-Line Fortune Cookie for a Crypto Trader"
($2, https://make.fun/bounty/u-0xb3e689-write-a-1-line-fortune-cookie-for-a-crypto-323cb35b),
by @piratedyan-02.

The line is fixed, so the program writes identical bytes on every run.
The brief asks for one plain-text line of 1 to 160 characters. A fortune-cookie line for someone staring at 1-minute candles at 3 AM: ancient-wisdom cadence, razor-sharp modern crypto punchline.
"""

import os
from pathlib import Path

LINE = (
    "You will buy the top, sell the bottom, and call it a strategy \u2014 the candles were never the problem."
)


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

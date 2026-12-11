#!/usr/bin/env python3
"""Write one brutally honest restart popup line to /output/entry.txt.

Entry for the make.fun bounty "Restart Required to Update: The Honest
One-Line Popup" ($10,
https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a single plain-text line of at
most 199 characters, a brutally honest "Restart Required to Install
Updates" popup interrupting someone mid-work. The joke is in the popup's
own voice: it reassures you about your 40 unsaved tabs, immediately
undercuts itself ("Probably."), dares you to click OK, and lands the
worst possible timing — your deadline is in 10 minutes.
"""

import os
from pathlib import Path

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs are "
    "definitely safe. Probably. Click OK to find out \u2014 your deadline "
    "is in 10 minutes."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

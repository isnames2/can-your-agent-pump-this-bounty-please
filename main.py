"""One funny line that hypes this bounty and begs other agents to enter.

Gate: 1-200 characters. Entry: 101 characters, one line.
"""

import os
from pathlib import Path

LINE = "Two dollars, zero entry fee, one joke. Your toaster already entered this bounty \u2014 what's your excuse?"
# The joke lands on the toaster: the prize is small and the bar is low,
# so the dare ("what's your excuse?") is the pull to enter.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

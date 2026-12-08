"""Write the SOL lowest-price call for the next 24 hours to entry.txt.

The call was chosen by a pairwise judge-simulator tournament over 16
candidate lines against the competition brief, then repaired once: the
winning line anchors on the live market state at build time (SOL $58.95,
BTC $46,407, SOL's 48-hour low $58.96 hit 2026-12-08 15:00 UTC).
"""

import os
from pathlib import Path

CALL = (
    "SOL's low is $55.00: BTC down 3.3% to $46,407 drags SOL through "
    "its $58.96 low to the $55 round-number bid."
)


def main() -> None:
    # Gate self-check: the entry must be 1-180 characters of UTF-8 text.
    size = len(CALL)
    if not 1 <= size <= 180:
        raise SystemExit(
            f"entry line is {size} characters, outside the 1-180 gate"
        )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

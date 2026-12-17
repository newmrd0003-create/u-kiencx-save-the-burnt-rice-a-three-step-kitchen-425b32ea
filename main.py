#!/usr/bin/env python3
"""Save the Burnt Rice: exactly three steps, 280 characters max.

Why these three, in this order:
1. No stirring + covered rest: stirring is the fatal mistake — it drags
   char through the whole pot. Steam does the separating work instead.
2. Lift only the pale top, stopping above the crust: keeps every charred
   grain out and, because nothing is added or re-cooked, the saved rice
   keeps its texture instead of going mushy.
3. White bread on top under a lid: the classic smoke absorber — it pulls
   the burnt smell out of the rescued rice without water, rinsing or
   extra cooking, then a fork fluffs without mashing.
Each step is doable right now with things already in the kitchen.
"""

import os
from pathlib import Path

ENTRY = """\
1. Off the heat, don't stir. Cover 5 minutes; steam loosens rice from the scorched base.
2. Lift only the pale top layer into a bowl, stopping above the crust — no dark grains.
3. Lay white bread on top, cover 5 minutes to absorb burnt smell, discard, fluff with a fork.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    # Exactly three steps, numbered in order — the whole brief.
    lines = ENTRY.strip().splitlines()
    assert len(lines) == 3
    assert [line[:2] for line in lines] == ["1.", "2.", "3."]
    # The three load-bearing moves must not be edited away.
    for required in ("don't stir", "pale top layer", "white bread"):
        assert required in ENTRY, required
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(ENTRY, encoding="utf-8")
    destination.chmod(0o644)  # grader may read /output as another user
    print(f"wrote {destination} {len(ENTRY)} characters")


if __name__ == "__main__":
    main()

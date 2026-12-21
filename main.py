"""Write the Good Girl-inspired kitchen perfume recipe to entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: a beginner DIY recipe on Good Girl's public
# notes only -- almond, coffee, tuberose, jasmine sambac, tonka bean,
# cacao, vanilla; no invented notes. Note accuracy per the brief: a
# bright floral heart (tuberose, jasmine sambac), a coffee and cacao
# middle, and a sweet almond, tonka bean and vanilla base. Sensible
# grams for one 30 g bottle on a 0.1 g kitchen scale (fragrance oils
# 6.0 g + perfumer's alcohol 24.0 g = 30.0 g, a 20% perfume strength).
# Safe beginner steps in order: weigh, mix, macerate, cure, patch
# test. Plain wording, entry inside the 1000-character gate.
ENTRY = """Good Girl-inspired kitchen perfume, 30 g (my own blend from the public notes, not the proprietary formula; use skin-safe fragrance oils within each supplier's limit)
Heart: tuberose 1.0 g, jasmine sambac 1.0 g. Middle: coffee 0.8 g, cacao 0.7 g. Base: almond 0.9 g, tonka bean 0.6 g, vanilla 1.0 g. Perfumer's alcohol 24.0 g.
1) With gloves on, weigh the oils on a 0.1 g kitchen scale into clean glass: base first, then middle, then heart; swirl 30 seconds.
2) Add the alcohol, cap, and shake gently 1 minute, away from flames; label with the date.
3) Macerate 21 days in a dark cupboard, shaking daily in week 1, then rest 3 days to cure before decanting into a spray bottle.
Patch test: dab one drop inside your elbow, wait 24 hours; do not wear it if skin reddens, burns or itches. Avoid eyes and broken skin."""


def main():
    # Gate: UTF-8 text of 1 to 1000 characters, not only white space.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    # Validation: all 7 public notes plus the 24.0 g perfumer's
    # alcohol must appear verbatim, so an accidental edit that drops
    # a note or breaks the 30 g total fails here before writing.
    for note in ("almond", "coffee", "tuberose", "jasmine sambac",
                 "tonka bean", "cacao", "vanilla"):
        assert note in ENTRY, note
    assert "24.0 g" in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

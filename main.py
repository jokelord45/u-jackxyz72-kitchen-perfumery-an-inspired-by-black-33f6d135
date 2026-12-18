#!/usr/bin/env python3
"""Kitchen Perfumery entry: beginner DIY perfume inspired by Black Opium's
public notes, written to entry.txt (<= 1000 characters).

The formula is data first, text second: ingredient grams live in a table so
the program can check its own arithmetic before writing anything. The
concentrate sums to 5.4 g; with 24.6 g perfumer's alcohol the finished
batch is 30.0 g at about 18% fragrance strength, a normal eau de parfum.
"""

import os
import re

# (material, grams) -- every publicly known Black Opium note is present:
# black coffee and vanilla up front, jasmine and orange blossom as the
# white flowers, pear and pink pepper for the bright opening, patchouli
# and cedar as the woody base.
INGREDIENTS = [
    ("vanilla absolute", 1.5),
    ("black coffee CO2 extract", 1.0),
    ("jasmine absolute", 0.6),
    ("orange blossom absolute", 0.6),
    ("patchouli essential oil", 0.5),
    ("cedarwood Atlas essential oil", 0.5),
    ("pear accord (10% in alcohol)", 0.4),
    ("pink pepper essential oil", 0.3),
]
ALCOHOL_G = 24.6

ENTRY = """Midnight Coffee-Vanilla (inspired by Black Opium's public notes) — 30g batch, ~18% strength.

Weigh on a 0.1g kitchen scale into a clean glass bottle, alcohol last:
- vanilla absolute 1.5g
- black coffee CO2 extract 1.0g
- jasmine absolute 0.6g
- orange blossom absolute 0.6g
- patchouli essential oil 0.5g
- cedarwood Atlas essential oil 0.5g
- pear accord (10% in alcohol) 0.4g
- pink pepper essential oil 0.3g
Concentrate = 5.4g. Add 24.6g perfumer's alcohol (or 190-proof ethanol). Total 30.0g.

Mix: cap and shake 1 minute; thick absolutes blend as the bottle warms in your hands. Macerate in a cool dark cupboard 2 weeks, shaking daily the first week, then rest 1 more week to cure (3 weeks total); it smells harsh before then. Optional: pour through a coffee filter into a spray bottle. Label with name and date.

Safety: flammable — keep from flame and eyes. Patch-test first: dab a little inside the elbow, wait 24 hours; do not use if red, itchy or burning, and never on broken skin."""

REQUIRED_NOTES = [
    "black coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedar",
]


def validate(entry: str) -> None:
    """Fail loudly rather than write an entry the gate would refuse."""
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry is {len(entry)} chars, gate allows 1..1000")
    if not entry.strip():
        raise ValueError("entry is only white space")
    lowered = entry.lower()
    for note in REQUIRED_NOTES:
        if note not in lowered:
            raise ValueError(f"missing Black Opium note: {note}")
    concentrate = round(sum(grams for _, grams in INGREDIENTS), 1)
    if concentrate != 5.4:
        raise ValueError(f"concentrate sums to {concentrate}g, expected 5.4g")
    if round(concentrate + ALCOHOL_G, 1) != 30.0:
        raise ValueError("batch total is not 30.0g")
    # Parse the ingredient lines back out of the text a beginner reads and
    # compare them, in order, with the table. A mere "is 0.6g somewhere in
    # the text" check would miss a dropped or mistyped line, because two
    # ingredients share 0.6g and two more share 0.5g.
    stated = []
    for line in entry.splitlines():
        match = re.fullmatch(r"- (.+) (\d+\.\d)g", line)
        if match:
            stated.append((match.group(1), float(match.group(2))))
    if stated != INGREDIENTS:
        raise ValueError(f"entry lines {stated} do not match table {INGREDIENTS}")
    # The alcohol and totals quoted in prose must agree with the table too,
    # and 5.4g in 30.0g really is the ~18% strength the title claims.
    for quoted in (f"{ALCOHOL_G:.1f}g", "5.4g", "30.0g"):
        if quoted not in entry:
            raise ValueError(f"quoted total {quoted} missing from entry text")
    strength = concentrate / (concentrate + ALCOHOL_G)
    if not 0.15 <= strength <= 0.20:
        raise ValueError(f"strength {strength:.0%} is not a plausible ~18%")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

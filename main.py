#!/usr/bin/env python3
"""Kitchen Perfumery entry: a beginner DIY perfume recipe inspired by the
publicly known notes of Black Opium, written to entry.txt (<= 1000 chars).

Formula check: concentrate ingredients sum to 5.4 g; plus 24.6 g perfumer's
alcohol gives a 30.0 g finished batch at 18% fragrance strength.
"""

import os

ENTRY = """Midnight Coffee-Vanilla (inspired by Black Opium's public notes) — 30g batch, ~18% strength.

Weigh on a 0.1g kitchen scale into a clean glass bottle:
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


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — make.fun entry.

Writes one short DIY recipe that rebuilds the Dior Sauvage scent at home
from its public notes: Calabrian bergamot on top, Sichuan pepper, lavender
and star anise in the heart, ambroxan and vanilla at the base.
"""
import os
import sys

ENTRY = (
    "Blend the concentrate in a clean glass bottle, in this order: "
    "6 ml Calabrian bergamot oil (top), 3 ml Sichuan pepper oil, "
    "4 ml lavender oil and 2 ml star anise oil (heart), then 5 ml "
    "ambroxan (10% in dipropylene glycol) and 4 ml vanilla absolute "
    "(base) - 24 ml in all. "
    "Add 176 ml perfumer's alcohol (96%), seal and shake gently, then "
    "macerate 4 weeks in a cool dark cupboard, shaking once a week. "
    "That makes 200 ml at 12% fragrance: eau de toilette strength; "
    "decant into a spray bottle. Safety: patch-test one drop on your "
    "inner arm and wait 24 hours; alcohol is flammable, so no flames "
    "and blend in a ventilated room; store upright, away from heat "
    "and light, labelled with the blend date."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 1000:
        print(f"error: entry is {len(ENTRY)} chars, must be 1-1000",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    lowered = ENTRY.lower()
    for note in ("bergamot", "sichuan pepper", "lavender", "star anise",
                 "ambroxan", "vanilla"):
        if note not in lowered:
            print(f"error: entry is missing note {note}", file=sys.stderr)
            return 1
    for required in ("macerate", "weeks", "12%", "% fragrance",
                     "patch-test", "flammable", "ventilated", "store"):
        if required not in lowered:
            print(f"error: entry is missing {required}", file=sys.stderr)
            return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Baseline: today's generator on the C3 preset and the moved layout, nothing swapped (what each sketch is compared with)."""
from .common import sheet

if __name__ == "__main__":
    sheet("s0_baseline", (0, 4000, 0, 4000), {"crest", "steep", "edge"}, "Baseline: today's generator, nothing changed (crest red, cliff orange, floor edge blue)", {})

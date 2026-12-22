#!/usr/bin/env python3
"""People needed per version. Usage: plan_size.py <baseline rate> <relative lift>, e.g. 0.02 0.25"""
import math, sys

def needed(base, lift):
    """80% power, 5% two sided. Same rule as the A/B result check."""
    other = base * (1 + lift)
    if not (0 < base < 1 and 0 < other < 1 and lift):
        raise ValueError("rates must be between 0 and 1, and lift not 0")
    pool = (base + other) / 2
    return math.ceil(16 * pool * (1 - pool) / (other - base) ** 2)

if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        assert needed(0.02, 0.25) == 14076
        print("ok")
    elif len(sys.argv) == 3:
        print(f"{needed(float(sys.argv[1]), float(sys.argv[2])):,} per version")
    else:
        sys.exit(__doc__)

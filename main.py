#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire -- make.fun program/v1 entry.

Writes exactly one line to /output/entry.txt.
Deterministic: Python stdlib only, no network, no clock, no randomness.
"""

import os

LINE = (
    "One coat of SolarGuard SPF 5000 turns the sun from your enemy into "
    "your lighting -- brunch on a sunny patio, pale and perfect, no "
    "sparkle, no smell, no burn. Buy the bottle and take daylight back."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, "entry line must be 1-199 chars, got %d" % len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

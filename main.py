#!/usr/bin/env python3
"""Write the winning one-line bed excuse to /output/entry.txt.

Deterministic: no input, no network, no randomness.
"""
import os

ENTRY = "I didn't trap you \u2014 gravity filed the paperwork, and I just signed it in warm blankets."

# Self-check against the competition gate: 1-280 chars, one line, not blank.
assert 1 <= len(ENTRY) <= 280, "entry out of gate range"
assert "\n" not in ENTRY and ENTRY.strip(), "entry must be a single non-blank line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

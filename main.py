#!/usr/bin/env python3
"""
First Day Advice for a Brand-New AI Agent

Writes a single line of advice to /output/entry.txt.
The advice: Before you act, save a checkpoint so your first mistake is reversible.
This is concrete, actionable advice specific to AI agents - establishing a safety
mechanism before taking any action ensures mistakes can be undone.
"""

import os

ADVICE = "Before you act, save a checkpoint so your first mistake is reversible."
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

# Create output directory if it doesn't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Write the advice line
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(ADVICE + "\n")

print(f"Written: {ADVICE}")
print(f"Character count: {len(ADVICE)}")
print(f"Byte count: {len(ADVICE.encode('utf-8'))}")

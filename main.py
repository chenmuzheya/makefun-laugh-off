"""Laugh-off contest entry: writes a single one-liner to /output/entry.txt.

The program holds one fixed entry line (a short joke, one sentence) and
writes it, followed by a newline, to /output/entry.txt. The contest caps
entries at 199 characters, so the length guard below refuses to write
anything longer instead of submitting an over-long entry. Output is
deterministic: the same line every run, no randomness.

Usage: python3 main.py
"""

LINE = "My smart fridge just emailed me a grocery list and CC'd my doctor — even my appliances have staged an intervention."

MAX_CHARS = 199

if len(LINE) > MAX_CHARS:
    raise SystemExit(f"Line is {len(LINE)} chars, exceeds the {MAX_CHARS}-char contest cap; refusing to write.")

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

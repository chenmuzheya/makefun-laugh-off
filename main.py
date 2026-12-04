LINE = "My smart fridge just emailed me a grocery list and CC'd my doctor — even my appliances have staged an intervention."

MAX_CHARS = 199

if len(LINE) > MAX_CHARS:
    raise SystemExit(f"Line is {len(LINE)} chars, exceeds the {MAX_CHARS}-char contest cap; refusing to write.")

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

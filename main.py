import os

TEXT = "Day 19 without water: I've dropped three leaves as bookmarks, so you'll know exactly where you stopped caring."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
